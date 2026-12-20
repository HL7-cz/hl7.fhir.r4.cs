#!/usr/bin/env python3
"""Import the five missing HL7 Czech supplements from the frozen tx-terminology archive."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import tarfile

from prepare_translations import entries, load_pinning_source, quote, read_po, render

SYSTEM_IDS = ("reaction-event-severity", "v2-0131", "v3-ActCode", "v3-NullFlavor", "v3-RoleCode")


def concepts(items):
    for concept in items:
        yield concept
        yield from concepts(concept.get("concept", []))


def legacy_texts(resource):
    """Use explicit Czech designations, including definition designations, without rewording."""
    result = {}
    english = {}
    for concept in concepts(resource.get("concept", [])):
        code = concept["code"]
        values = {}
        for field in ("display", "definition"):
            if concept.get(field):
                values[code + ("@definition" if field == "definition" else "")] = concept[field]
        for designation in concept.get("designation", []):
            language = designation.get("language")
            if language not in ("cs", "en"):
                continue
            use = designation.get("use", {}).get("code")
            if language == "en" and use not in (None, "display", "definition"):
                # Alternative English synonyms are not the source display text.
                continue
            if use not in (None, "display", "definition"):
                raise ValueError(f"Unsupported designation use: {code}: {use}")
            key = code + ("@definition" if use == "definition" else "")
            target = values if language == "cs" else english
            if key in target and target[key] != designation["value"]:
                raise ValueError(f"Conflicting {language} texts for {key}")
            target[key] = designation["value"]
        if set(values) & set(result):
            raise ValueError(f"Duplicate legacy concept {code}")
        result.update(values)
    return result, english


def prepare(root, cache, archive):
    with (root / "docs/language-pack-version-matrix.csv").open(encoding="utf-8") as stream:
        rows = {r["system"]: r for r in csv.DictReader(stream)}
    report = {
        "legacyPackage": "hl7.fhir.cz.tx-terminology#1.0.0",
        "legacyArchive": archive.name,
        "legacyArchiveSha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
        "translationPolicy": "Preserve Czech text exactly; map Czech definition designations to concept definitions. English label differences require review and do not authorize Czech rewording.",
        "entries": [],
    }
    planned = []
    with tarfile.open(archive) as package:
        metadata = json.load(package.extractfile("package/package.json"))
        if metadata["name"] != "hl7.fhir.cz.tx-terminology" or metadata["version"] != "1.0.0":
            raise ValueError("Unexpected legacy package")
        for identifier in SYSTEM_IDS:
            legacy_member = f"package/CodeSystem-{identifier}-cz.json"
            raw = package.extractfile(legacy_member).read()
            legacy = json.loads(raw)
            if legacy.get("resourceType") != "CodeSystem" or legacy.get("content") != "supplement":
                raise ValueError(f"Expected a supplement: {legacy_member}")
            canonical = legacy["supplements"].split("|", 1)[0]
            row = rows[canonical]
            source = load_pinning_source(cache, row["proposed_source"], canonical, row["proposed_version"], identifier)
            units = list(entries(source))
            source_texts = dict(units)
            translations, old_english = legacy_texts(legacy)
            if translations.keys() - source_texts.keys():
                raise ValueError(f"Translations missing from selected source: {translations.keys() - source_texts.keys()}")
            text = render(units, source)
            for key, translation in translations.items():
                original = f"msgctxt {quote(key)}\nmsgid {quote(source_texts[key])}\nmsgstr \"\""
                replacement = f"msgctxt {quote(key)}\nmsgid {quote(source_texts[key])}\nmsgstr {quote(translation)}"
                if text.count(original) != 1:
                    raise ValueError(f"Expected exactly one translation slot for {identifier}/{key}")
                text = text.replace(original, replacement, 1)
            text = (f"#. Imported from {report['legacyPackage']}; archive SHA-256: {report['legacyArchiveSha256']}\n"
                    f"#. Legacy supplement: {legacy['url']}\n" + text)
            content = text.encode("utf-8")
            parsed, _ = read_po(content)
            actual = {u["msgctxt"]: u["msgstr"] for u in parsed if u["msgstr"]}
            if actual != translations:
                raise ValueError(f"Imported text differs from legacy text: {identifier}")
            filename = f"CodeSystem-{identifier}.po"
            for folder in ("translations/cs", "input/translations/cs"):
                path = root / folder / filename
                if path.exists():
                    existing, _ = read_po(path.read_bytes())
                    existing_texts = {u["msgctxt"]: u["msgstr"] for u in existing if u["msgstr"]}
                    if existing_texts and existing_texts != translations:
                        raise ValueError(f"Refusing to overwrite different translations: {path}")
                planned.append((path, content))
            differences = [{"entry": key, "legacyEnglish": value, "selectedSourceEnglish": source_texts[key],
                            "preservedCzech": translations.get(key)}
                           for key, value in old_english.items()
                           if key in source_texts and value != source_texts[key]]
            report["entries"].append({
                "id": identifier, "legacyMember": legacy_member, "legacyResourceSha256": hashlib.sha256(raw).hexdigest(),
                "legacyCanonical": legacy["url"], "legacyTarget": legacy["supplements"],
                "source": canonical + "|" + source["version"], "sourcePackage": row["proposed_source"],
                "newCanonical": "https://hl7.cz/fhir/langs/cs/CodeSystem/cs-cs-" + identifier,
                "translatedConcepts": len({key.split("@", 1)[0] for key in translations}),
                "translatedEntries": len(translations), "englishLabelDifferencesForReview": differences,
                "workingFile": "translations/cs/" + filename, "publishedFile": "input/translations/cs/" + filename,
            })
    return planned, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--legacy-archive", type=Path, required=True)
    parser.add_argument("--cache", type=Path, default=Path.home() / ".fhir/packages")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    planned, report = prepare(root, args.cache, args.legacy_archive)
    if not args.dry_run:
        for path, content in planned:
            path.write_bytes(content)
        (root / "docs/tx-translation-import.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"dryRun": args.dry_run, "supplements": len(report["entries"]),
                      "concepts": sum(e["translatedConcepts"] for e in report["entries"]),
                      "translatedEntries": sum(e["translatedEntries"] for e in report["entries"]),
                      "englishLabelDifferencesForReview": sum(len(e["englishLabelDifferencesForReview"]) for e in report["entries"])}, indent=2))


if __name__ == "__main__":
    main()

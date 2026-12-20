#!/usr/bin/env python3
"""Generate additional R4 language supplements from an explicit source-version manifest."""

import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

from prepare_translations import entries, load_pinning_source, read_po

FHIR = "{http://hl7.org/fhir}"
SUPPLEMENT_TYPE = "http://hl7.org/fhir/StructureDefinition/codesystem-supplement-type"
SUPPLEMENT_GLOBAL = "http://hl7.org/fhir/StructureDefinition/codesystem-supplement-global"
# Exact equality is deliberately conservative: equal codes alone do not prove compatibility.
SEMANTIC_FIELDS = ("content", "language", "description", "caseSensitive", "hierarchyMeaning", "compositional",
                   "versionNeeded", "property", "filter", "concept")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def local_file(root, name):
    path = (root / name).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f"Path leaves the repository: {name}")
    return path


def source_resource(cache, spec, expected_fhir_version):
    metadata_path = cache / spec["package"] / "package/package.json"
    package = json.loads(metadata_path.read_text())
    declared = package.get("fhirVersions") or package.get("fhir-version-list")
    if not declared and package.get("fhirVersion"):
        declared = [package["fhirVersion"]]
    if not declared or not any(version.split(".")[:2] == expected_fhir_version.split(".")[:2]
                               for version in declared):
        raise ValueError(f"Source package {spec['package']} is outside the IG FHIR context {expected_fhir_version}: {declared}")
    source = load_pinning_source(cache, spec["package"], spec["canonical"], spec["version"], spec["id"])
    base = cache / spec["package"] / "package"
    index = json.loads((base / ".index.json").read_text())
    selected = [f for f in index["files"] if f.get("resourceType") == "CodeSystem"
                and f.get("url") == spec["canonical"] and f.get("version") == spec["version"]]
    actual = digest((base / selected[0]["filename"]).read_bytes())
    if actual != spec["sha256"]:
        raise ValueError(f"Source digest changed: {spec['canonical']}|{spec['version']} in {spec['package']}")
    return source


def read_translation(root, filename, source):
    raw = local_file(root, filename).read_bytes()
    units, pins = read_po(raw)
    reference = source["url"] + "|" + source["version"]
    if pins != [reference]:
        raise ValueError(f"Expected exactly one source pin {reference} in {filename}")
    source_entries = list(entries(source))
    english = dict(source_entries)
    if len(english) != len(source_entries):
        raise ValueError(f"Ambiguous source translation identifiers in {reference}")
    result = {}
    for unit in units:
        key = unit["msgctxt"]
        if key in result:
            raise ValueError(f"Duplicate translation key {key} in {filename}")
        if unit["fuzzy"]:
            raise ValueError(f"Fuzzy translation requires review: {filename}: {key}")
        if key not in english or english[key] != unit["msgid"]:
            raise ValueError(f"Source text requires review: {filename}: {key}")
        if not unit["msgstr"]:
            raise ValueError(f"Untranslated entry requires review: {filename}: {key}")
        result[key] = unit["msgstr"]
    if result.keys() != english.keys():
        raise ValueError(f"Translation coverage requires review in {filename}: {sorted(english.keys() - result.keys())}")
    return result, digest(raw)


def semantic_projection(source):
    return {key: source.get(key) for key in SEMANTIC_FIELDS}


def translate_concepts(source, translations, language):
    """Produce R4 supplement concepts; no source display or source-language text is copied."""
    def walk(concepts):
        output = []
        for original in concepts:
            code = original["code"]
            target = {"code": code}
            if code in translations:
                target["designation"] = [{"language": language, "value": translations[code]}]
            if code + "@definition" in translations:
                target["definition"] = translations[code + "@definition"]
            for designation in original.get("designation", []):
                use = designation.get("use", {}).get("code")
                key = code + "@" + use if use else None
                if not designation.get("language") and key in translations:
                    target.setdefault("designation", []).append({"language": language,
                        "use": copy.deepcopy(designation["use"]), "value": translations[key]})
            for extension in original.get("extension", []):
                key = code + "@" + extension["url"].rsplit("/", 1)[-1]
                value_type = "valueMarkdown" if "valueMarkdown" in extension else "valueString"
                if key in translations and value_type in extension:
                    target.setdefault("extension", []).append({"url": extension["url"], value_type: translations[key]})
            if original.get("concept"):
                target["concept"] = walk(original["concept"])
            output.append(target)
        return output
    return walk(source.get("concept", []))


def ig_metadata(root):
    ig = ET.parse(root / "input/hl7.fhir.r4.cs.xml").getroot()
    def value(name):
        element = ig.find(FHIR + name)
        if element is None or not element.get("value"):
            raise ValueError(f"Missing IG {name}")
        return element.get("value")
    parameters = {p.find(FHIR + "code").get("value"): p.find(FHIR + "value").get("value")
                  for p in ig.findall(FHIR + "definition/" + FHIR + "parameter")}
    if parameters.get("lang-pack-global") != "true" and parameters.get("globalLanguagePack") != "true":
        raise ValueError("The pilot requires global language packs to be enabled in the IG")
    return {"fhirVersion": value("fhirVersion"), "packageId": value("packageId"), "canonical": value("url").split("/ImplementationGuide/")[0],
            "version": value("version"), "status": value("status"),
            "experimental": value("experimental") == "true", "publisher": value("publisher"),
            "resourceReferences": [ref.get("value") for ref in ig.findall(
                FHIR + "definition/" + FHIR + "resource/" + FHIR + "reference/" + FHIR + "reference")]}


def plan(root, cache, manifest_file):
    raw_manifest = manifest_file.read_bytes()
    manifest = json.loads(raw_manifest)
    if manifest.get("schemaVersion") != 1 or manifest.get("scope") != "pilot":
        raise ValueError("Expected schemaVersion 1 pilot manifest")
    metadata = ig_metadata(root)
    if manifest["packageId"] != metadata["packageId"]:
        raise ValueError("Manifest packageId differs from the IG")
    if manifest.get("fhirVersion") != metadata["fhirVersion"]:
        raise ValueError("Manifest fhirVersion differs from the IG")
    language = manifest["language"]
    identities, references, outputs = set(), set(), []
    report = {"scope": "pilot", "manifestSha256": digest(raw_manifest), "packageId": metadata["packageId"],
              "packageVersion": metadata["version"], "fhirVersion": metadata["fhirVersion"], "targets": [],
              "buildStatus": "Input verification only; the user runs the IG build separately."}
    for system in manifest["systems"]:
        base_spec = system["translationSource"]["source"]
        base = source_resource(cache, base_spec, metadata["fhirVersion"])
        if base["url"] != system["canonical"]:
            raise ValueError("Translation base belongs to a different CodeSystem")
        base_file = system["translationSource"]["file"]
        base_texts, base_hash = read_translation(root, base_file, base)
        for target in system["targets"]:
            spec, out = target["source"], target["output"]
            source = source_resource(cache, spec, metadata["fhirVersion"])
            if source["url"] != system["canonical"]:
                raise ValueError("Target belongs to a different CodeSystem")
            reference = source["url"] + "|" + source["version"]
            if reference in references:
                raise ValueError(f"Duplicate target source: {reference}")
            references.add(reference)
            identifier = out["id"]
            if not re.fullmatch(r"[A-Za-z0-9.-]{1,64}", identifier) or identifier in identities:
                raise ValueError(f"Invalid or duplicate output identity: {identifier}")
            identities.add(identifier)
            translation_file = target.get("translationFile", base_file)
            if translation_file == base_file:
                if semantic_projection(base) != semantic_projection(source):
                    raise ValueError(f"Semantic differences require a version-specific translation review: {reference}")
                texts, po_hash = base_texts, base_hash
                reuse = "identical-source-semantics"
            else:
                texts, po_hash = read_translation(root, translation_file, source)
                reuse = "version-specific-reviewed-po"
            canonical = metadata["canonical"] + "/CodeSystem/" + identifier
            resource = {"resourceType": "CodeSystem", "id": identifier, "language": language,
                        "extension": [{"url": SUPPLEMENT_TYPE, "valueCode": "lang-pack"},
                                      {"url": SUPPLEMENT_GLOBAL, "valueBoolean": True}],
                        "url": canonical, "version": metadata["version"], "name": out["name"],
                        "title": out["title"], "status": metadata["status"],
                        "experimental": metadata["experimental"], "publisher": metadata["publisher"],
                        "description": f"Český jazykový supplement pro {reference}.",
                        "content": "supplement", "supplements": reference,
                        "concept": translate_concepts(source, texts, language)}
            if source.get("copyright"):
                resource["copyright"] = source["copyright"]
            mode = out["mode"]
            if mode == "publisher-po":
                published, _ = read_translation(root, out["file"], source)
                if published != texts or identifier != "cs-" + language + "-" + source["id"]:
                    raise ValueError(f"Existing Publisher input/identity differs for {reference}")
                if Path(out["file"]).name != "CodeSystem-" + source["id"] + ".po":
                    raise ValueError("Publisher input filename must retain the source type and ID")
            elif mode == "resource":
                if metadata["resourceReferences"].count("CodeSystem/" + identifier) != 1:
                    raise ValueError(f"Generated resource must have exactly one IG resource reference: {identifier}")
                expected = f"input/resources/CodeSystem-{identifier}.json"
                if out["file"] != expected:
                    raise ValueError(f"Generated output must be {expected}")
                content = (json.dumps(resource, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
                outputs.append((local_file(root, out["file"]), content))
            else:
                raise ValueError(f"Unsupported output mode {mode}")
            report["targets"].append({"source": reference, "sourcePackage": spec["package"],
                "sourceSha256": spec["sha256"], "translationFile": translation_file, "translationSha256": po_hash,
                "translationReuse": reuse, "translatedEntries": len(texts),
                "outputCanonical": canonical, "outputId": identifier, "outputMode": mode, "outputFile": out["file"],
                "resource": resource})
    # A generated JSON must not collide with another resource or a PO-generated identity.
    generated = {path.resolve() for path, _ in outputs}
    for path in (root / "input/resources").glob("CodeSystem-*.json"):
        if path.resolve() in generated:
            continue
        existing = json.loads(path.read_text())
        if existing.get("id") in identities or existing.get("url") in {
                target["outputCanonical"] for target in report["targets"]}:
            raise ValueError(f"Output identity already exists in {path}")
    expected_po_ids = {"cs-" + language + "-" + path.stem[len("CodeSystem-"):]
                       for path in (root / "input/translations" / language).glob("CodeSystem-*.po")}
    for target in report["targets"]:
        if target["outputMode"] == "resource" and target["outputId"] in expected_po_ids:
            raise ValueError(f"Output identity collides with PO generation: {target['outputId']}")
    return outputs, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path("translation-manifest.json"))
    parser.add_argument("--cache", type=Path, default=Path.home() / ".fhir/packages")
    parser.add_argument("--check", action="store_true", help="Verify checked-in outputs without writing")
    parser.add_argument("--dry-run", action="store_true", help="Validate and describe outputs without writing")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    try:
        outputs, report = plan(root, args.cache, local_file(root, args.manifest))
        report_content = (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        if args.check:
            for path, expected in outputs:
                if not path.exists() or path.read_bytes() != expected:
                    raise ValueError(f"Generated input is stale or missing: {path.relative_to(root)}")
            report_path = root / "docs/versioned-supplement-pilot-report.json"
            if not report_path.exists() or report_path.read_bytes() != report_content:
                raise ValueError("Pilot report is stale or missing")
        elif not args.dry_run:
            # Every source, translation and identity is checked before any write.
            for path, content in outputs:
                path.write_bytes(content)
            (root / "docs/versioned-supplement-pilot-report.json").write_bytes(report_content)
        print(json.dumps({"targets": len(report["targets"]), "generatedResourceFiles": len(outputs),
                          "translatedEntriesPerTarget": [t["translatedEntries"] for t in report["targets"]],
                          "mode": "check" if args.check else "dry-run" if args.dry_run else "write"}, indent=2))
    except (ValueError, KeyError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

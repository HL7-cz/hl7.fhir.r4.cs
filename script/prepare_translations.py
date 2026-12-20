#!/usr/bin/env python3
"""Prepare Czech PO sources from cached FHIR R4 and THO packages, without an IG build."""

import argparse
import ast
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

PACKAGES = ("hl7.fhir.r4.core#4.0.1", "hl7.terminology.r4#7.5.0")
# Use the complete THO definition instead of the R4 core example for this source.
SOURCE_PACKAGES = {
    "http://terminology.hl7.org/CodeSystem/appointment-cancellation-reason": PACKAGES[1],
}
WG_URL = "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
SOURCE_COMMENT = "#. fhir:sourceCanonical:"
EXCLUDED_SYSTEMS = {
    "http://hl7.org/fhir/uv/ips/CodeSystem/absent-unknown-uv-ips",
    "http://dicom.nema.org/resources/ontology/DCM",
}


def entries(resource):
    """Use the concept identifiers understood by the Publisher's language supplements."""
    seen = set()

    def entry(identifier, text):
        key = (identifier, text)
        if text and key not in seen:
            seen.add(key)
            yield identifier, text

    def walk(concepts):
        for concept in concepts:
            code = concept["code"]
            yield from entry(code, concept.get("display"))
            yield from entry(code + "@definition", concept.get("definition"))
            for designation in concept.get("designation", []):
                if not designation.get("language") and designation.get("use", {}).get("code"):
                    yield from entry(code + "@" + designation["use"]["code"], designation.get("value"))
            for extension in concept.get("extension", []):
                text = extension.get("valueString") or extension.get("valueMarkdown")
                yield from entry(code + "@" + extension["url"].rsplit("/", 1)[-1], text)
            yield from walk(concept.get("concept", []))

    yield from walk(resource.get("concept", []))


def quote(text):
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\r', '\\r').replace('\t', '\\t') + '"'


def render(units, resource):
    lines = [
        'msgid ""', 'msgstr ""',
        '"Language: cs\\n"',
        '"MIME-Version: 1.0\\n"',
        '"Content-Type: text/plain; charset=UTF-8\\n"',
        '"Content-Transfer-Encoding: 8bit\\n"',
        '', '# en -> cs', '',
    ]
    for identifier, text in units:
        lines.extend(["#: " + identifier, "msgctxt " + quote(identifier),
                      "msgid " + quote(text), 'msgstr ""', ''])
    if resource.get("version"):
        lines.insert(0, "#. fhir:sourceCanonical: " + resource["url"] + "|" + resource["version"])
    return "\n".join(lines).rstrip("\n") + "\n"


def read_po(raw):
    """Read the singular PO entries used by CodeSystem translation inputs.

    Preserve the original bytes separately: parsing is only for verification.
    Unsupported constructs are reported instead of rewriting their contents.
    """
    if raw.startswith(b"\xef\xbb\xbf"):
        raise ValueError("UTF-8 BOM requires review before adding a source comment")
    text = raw.decode("utf-8")
    records, pins = [], []
    record, field, fuzzy, references = {}, None, False, []

    def finish():
        nonlocal record, field, fuzzy, references
        if record:
            if "msgid" not in record or "msgstr" not in record:
                raise ValueError("Incomplete PO entry")
            if record["msgid"] or record.get("msgctxt"):
                if not record.get("msgctxt"):
                    if len(references) != 1:
                        raise ValueError("Translation entry needs msgctxt or one unambiguous source reference")
                    record["msgctxt"] = references[0]
                records.append({**record, "fuzzy": fuzzy})
        record, field, fuzzy, references = {}, None, False, []

    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            finish()
            continue
        if line.startswith(SOURCE_COMMENT):
            pins.append(line[len(SOURCE_COMMENT):].strip())
            continue
        if line.startswith("#~"):
            continue
        if line.startswith("#"):
            # A comment can start the next entry without an intervening blank.
            if "msgstr" in record:
                finish()
            if line.startswith("#,") and "fuzzy" in line[2:].replace(" ", "").split(","):
                fuzzy = True
            if line.startswith("#:"):
                references.extend(line[2:].split())
            continue
        if line.startswith("msgid_plural") or line.startswith("msgstr["):
            raise ValueError(f"Plural entry at line {number} requires review")
        if line.startswith(("msgctxt ", "msgid ", "msgstr ")):
            key, literal = line.split(" ", 1)
            if (key == "msgctxt" and "msgid" in record) or (key == "msgid" and "msgstr" in record):
                finish()
            if key in record:
                raise ValueError(f"Duplicate {key} at line {number}")
            field = key
        elif line.startswith('"') and field:
            literal = line
        else:
            raise ValueError(f"Unsupported PO syntax at line {number}")
        try:
            value = ast.literal_eval(literal)
        except (ValueError, SyntaxError) as error:
            raise ValueError(f"Invalid PO string at line {number}") from error
        if not isinstance(value, str):
            raise ValueError(f"Invalid PO string at line {number}")
        record[field] = record.get(field, "") + value
    finish()
    if len(pins) > 1:
        raise ValueError("Duplicate source annotations")
    keys = [(r["msgctxt"], r["msgid"]) for r in records]
    if len(set(keys)) != len(keys):
        raise ValueError("Duplicate translation entries")
    return records, pins


def load_pinning_source(cache, package, canonical, version, identifier):
    """Resolve an exact source from a specified cached package, never by id alone."""
    if "#" not in package or "/" in package or "\\" in package:
        raise ValueError(f"Invalid or unresolved source package: {package}")
    name, package_version = package.split("#", 1)
    if not name or not package_version or not version:
        raise ValueError("Source package and CodeSystem version must be explicit")
    base = cache / package / "package"
    manifest = json.loads((base / "package.json").read_text(encoding="utf-8"))
    if manifest.get("name") != name or manifest.get("version") != package_version:
        raise ValueError(f"Cached package metadata does not match {package}")
    index = json.loads((base / ".index.json").read_text(encoding="utf-8"))
    matches = [f for f in index["files"] if f.get("resourceType") == "CodeSystem"
               and f.get("url") == canonical and f.get("version") == version]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one source for {canonical}|{version} in {package}")
    source_file = (base / matches[0]["filename"]).resolve()
    if not source_file.is_relative_to(base.resolve()):
        raise ValueError("Source file is outside its package")
    resource = json.loads(source_file.read_text(encoding="utf-8"))
    if resource.get("id") != identifier:
        raise ValueError(f"Selected source ID {resource.get('id')!r} differs from input ID {identifier!r}; review naming and canonical URLs")
    if (resource.get("resourceType") != "CodeSystem"
            or resource.get("url") != canonical or resource.get("version") != version
            or resource.get("content") == "supplement" or not resource.get("concept")):
        raise ValueError("Source identity or content does not match the translation input")
    return resource


def pin_existing(root, cache, source_matrix=None, dry_run=False):
    """Pin reviewed pairs of existing inputs without generating or publishing files."""
    with (root / "translations/sources.csv").open(encoding="utf-8") as stream:
        inventory = list(csv.DictReader(stream))
    by_file = {r["file"]: r for r in inventory}
    if len(by_file) != len(inventory):
        raise ValueError("Duplicate filenames in source inventory")
    matrix = None
    if source_matrix:
        with source_matrix.open(encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream))
        matrix = {r["system"]: r for r in rows}
        if len(matrix) != len(rows):
            raise ValueError("Duplicate systems in source matrix")
    working = root / "translations/cs"
    published = root / "input/translations/cs"
    names = sorted({p.name for folder in [working, published] for p in folder.glob("CodeSystem-*.po")})
    report = {"dryRun": dry_run, "sourceMatrix": str(source_matrix) if source_matrix else None,
              "sourceMatrixSha256": hashlib.sha256(source_matrix.read_bytes()).hexdigest() if source_matrix else None,
              "sourceInventorySha256": hashlib.sha256((root / "translations/sources.csv").read_bytes()).hexdigest(),
              "excludedSystems": sorted(EXCLUDED_SYSTEMS), "counts": {}, "files": []}
    counts = Counter()
    for name in names:
        paths = [p for p in [working / name, published / name] if p.is_file()]
        result = {"file": name, "paths": [str(p.relative_to(root)) for p in paths]}
        source = by_file.get(name)
        try:
            # Scope exclusions must not be changed even if a matrix supplies a source.
            if source and (source["canonical"] in EXCLUDED_SYSTEMS
                           or source["canonical"].startswith("http://hl7.org/fhir/uv/ips/")):
                result["status"] = "excluded-scope"
                counts[result["status"]] += 1
                report["files"].append(result)
                continue
            parsed = [(p, p.read_bytes()) for p in paths]
            records = [(p, raw, *read_po(raw)) for p, raw in parsed]
            if not any(r["msgstr"] for _, _, units, _ in records for r in units):
                counts["untranslated-skipped"] += 1
                continue
            if not (working / name).is_file():
                raise ValueError("Published input has no working translation copy")
            if not source:
                raise ValueError("Translated file is missing from source inventory")
            canonical, version, package = source["canonical"], source["version"], source["package"]
            if matrix is not None:
                if canonical not in matrix:
                    raise ValueError("Source system is missing from the selected matrix")
                version = matrix[canonical]["proposed_version"]
                package = matrix[canonical]["proposed_source"]
            host = urlparse(canonical).hostname or ""
            if host != "hl7.org" and not host.endswith(".hl7.org"):
                raise ValueError("Source is outside the HL7 language pack scope")
            reference = canonical + "|" + version
            result.update(source=reference, package=package)
            resource = load_pinning_source(cache, package, canonical, version, name[len("CodeSystem-"):-len(".po")])
            expected = set(entries(resource))
            texts = {}
            for context, text in expected:
                texts.setdefault(context, []).append(text)
            mismatches, changes = [], []
            for path, raw, units, pins in records:
                if pins and pins != [reference]:
                    raise ValueError(f"Conflicting source annotation in {path.relative_to(root)}; review before changing it")
                for unit in units:
                    if unit["fuzzy"] and unit["msgstr"]:
                        raise ValueError(f"Fuzzy translation requires review: {unit['msgctxt']}")
                    if (unit["msgctxt"], unit["msgid"]) not in expected:
                        mismatches.append({"path": str(path.relative_to(root)), "context": unit["msgctxt"],
                                           "input": unit["msgid"], "expected": sorted(texts.get(unit["msgctxt"], []))})
                if not pins:
                    newline = b"\r\n" if b"\r\n" in raw else b"\n"
                    changes.append((path, raw, (SOURCE_COMMENT + " " + reference).encode("utf-8") + newline + raw))
            if mismatches:
                result.update(status="review-required", reason="English source text or context differs", mismatches=mismatches)
            else:
                result["status"] = "would-pin" if dry_run and changes else "pinned" if changes else "already-pinned"
                result["changedPaths"] = [str(p.relative_to(root)) for p, _, _ in changes]
                result["inputSha256"] = {str(p.relative_to(root)): hashlib.sha256(raw).hexdigest() for p, raw in parsed}
                # Check both copies before writing either one. Never copy a working
                # translation to input or replace translation strings automatically.
                if not dry_run:
                    for path, raw, _ in changes:
                        if path.read_bytes() != raw:
                            raise ValueError(f"File changed during verification: {path}")
                    for path, _, updated in changes:
                        path.write_bytes(updated)
        except (ValueError, OSError, KeyError) as error:
            result.update(status="review-required", reason=str(error))
        counts[result["status"]] += 1
        report["files"].append(result)
    report["counts"] = dict(counts)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path.home() / ".fhir/packages")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--pin-existing", action="store_true", help="Verify and pin existing translated PO inputs; do not generate or publish files")
    parser.add_argument("--source-matrix", type=Path, help="Use proposed_source/proposed_version from a reviewed version matrix for pinning")
    parser.add_argument("--dry-run", action="store_true", help="Report pinning changes without modifying PO inputs")
    parser.add_argument("--report", type=Path, help="Write the pinning report as JSON, including during a dry run")
    args = parser.parse_args()
    if not args.pin_existing and (args.source_matrix or args.dry_run or args.report):
        parser.error("--source-matrix, --dry-run and --report require --pin-existing")
    if args.pin_existing:
        report = pin_existing(args.root, args.cache, args.source_matrix, args.dry_run)
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Pinning: " + json.dumps(report["counts"], ensure_ascii=False))
        for result in report["files"]:
            if result["status"] == "review-required":
                print(result["file"] + ": " + result["reason"])
        if report["counts"].get("review-required"):
            raise SystemExit(1)
        return
    roots = [args.cache / package / "package" for package in PACKAGES]
    for root in roots:
        if not (root / "package.json").is_file():
            raise SystemExit(f"Missing cached package: {root}")

    # R4 identifiers take precedence: supplement input names cannot distinguish
    # different canonicals sharing one resource id. Also avoid translating a
    # canonical twice when THO uses a different id for the same CodeSystem.
    resources = {}
    canonicals = set()
    for package, root in zip(PACKAGES, roots):
        for path in sorted(root.glob("CodeSystem-*.json")):
            resource = json.loads(path.read_text(encoding="utf-8"))
            host = urlparse(resource.get("url", "")).hostname or ""
            if host != "hl7.org" and not host.endswith(".hl7.org"):
                continue
            if resource["url"] in EXCLUDED_SYSTEMS or resource["url"].startswith("http://hl7.org/fhir/uv/ips/"):
                continue
            if not resource.get("concept") or resource.get("content") == "supplement":
                continue
            if SOURCE_PACKAGES.get(resource["url"], package) != package:
                continue
            if resource["id"] in resources or resource["url"] in canonicals:
                continue
            resources[resource["id"]] = (package, resource)
            canonicals.add(resource["url"])

    folder = args.root / "translations/cs"
    folder.mkdir(parents=True, exist_ok=True)
    rows = []
    counts = Counter()
    for identifier, (package, resource) in sorted(resources.items()):
        path = folder / f"CodeSystem-{identifier}.po"
        units = list(entries(resource))
        if not units:
            continue
        if path.exists() and path.stat().st_size:
            status = "preserved"
        else:
            status = "populated" if path.exists() else "created"
            path.write_text(render(units, resource), encoding="utf-8")
        counts[status] += 1
        workgroup = "|".join(dict.fromkeys(e["valueCode"] for e in resource.get("extension", [])
                                         if e["url"] == WG_URL and e.get("valueCode")))
        rows.append([path.name, resource["url"], resource.get("version", ""), package,
                     workgroup, resource.get("content", ""), len(units)])

    manifest = args.root / "translations/sources.csv"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    with manifest.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["file", "canonical", "version", "package", "wg", "content", "entries"])
        writer.writerows(rows)
    print(f"{len(rows)} CodeSystems: {dict(counts)}")
    print(f"{sum(row[-1] for row in rows)} source entries; inventory: {manifest}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Prepare Czech PO sources from cached FHIR R4 and THO packages, without an IG build."""

import argparse
import csv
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path.home() / ".fhir/packages")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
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

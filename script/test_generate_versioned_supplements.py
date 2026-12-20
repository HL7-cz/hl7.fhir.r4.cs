import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from generate_versioned_supplements import plan
from prepare_translations import quote


class VersionedSupplementTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.cache = self.root / "cache"
        for folder in ("input/resources", "input/translations/cs", "translations/cs"):
            (self.root / folder).mkdir(parents=True)
        (self.root / "input/hl7.fhir.r4.cs.xml").write_text('''
<ImplementationGuide xmlns="http://hl7.org/fhir">
<url value="http://example.org/cs/ImplementationGuide/test"/><packageId value="test.cs"/>
<fhirVersion value="4.0.1"/><version value="0.2.0"/><status value="active"/><experimental value="false"/><publisher value="Test"/>
<definition><resource><reference><reference value="CodeSystem/cs-cs-gender-v5"/></reference></resource><parameter><code value="lang-pack-global"/><value value="true"/></parameter></definition>
</ImplementationGuide>''')
        self.source = {"resourceType": "CodeSystem", "id": "gender", "url": "http://example.org/gender",
                       "version": "4.0.1", "status": "active", "caseSensitive": True, "content": "complete",
                       "concept": [{"code": "male", "display": "Male", "definition": "Male."}]}
        self.r4 = self.store_source("test.r4#1.0.0", self.source)
        second = {**self.source, "version": "5.0.0"}
        self.newer = self.store_source("test.newer.r4#1.0.0", second)
        self.write_po("translations/cs/CodeSystem-gender.po", "4.0.1")
        self.write_po("input/translations/cs/CodeSystem-gender.po", "4.0.1")
        self.manifest = {"schemaVersion": 1, "scope": "pilot", "fhirVersion": "4.0.1", "packageId": "test.cs", "language": "cs",
            "systems": [{"canonical": self.source["url"],
                "translationSource": {"file": "translations/cs/CodeSystem-gender.po", "source": self.r4},
                "targets": [{"source": self.r4, "output": {"mode": "publisher-po", "id": "cs-cs-gender",
                    "name": "GenderCs", "title": "Pohlaví", "file": "input/translations/cs/CodeSystem-gender.po"}},
                    {"source": self.newer, "output": {"mode": "resource", "id": "cs-cs-gender-v5",
                    "name": "GenderCsV5", "title": "Pohlaví 5", "file": "input/resources/CodeSystem-cs-cs-gender-v5.json"}}]}]}
        self.manifest_file = self.root / "translation-manifest.json"

    def store_source(self, package, source):
        base = self.cache / package / "package"
        base.mkdir(parents=True, exist_ok=True)
        name, version = package.split("#")
        (base / "package.json").write_text(json.dumps({"name": name, "version": version, "fhirVersions": ["4.0.1"]}))
        filename = "CodeSystem-gender.json"
        raw = json.dumps(source).encode()
        (base / filename).write_bytes(raw)
        (base / ".index.json").write_text(json.dumps({"files": [{"resourceType": "CodeSystem",
            "id": source["id"], "url": source["url"], "version": source["version"], "filename": filename}]}))
        return {"package": package, "canonical": source["url"], "id": source["id"], "version": source["version"],
                "sha256": hashlib.sha256(raw).hexdigest()}

    def write_po(self, filename, version, definition="Male.", target="Muž."):
        (self.root / filename).write_text(
            f'#. fhir:sourceCanonical: http://example.org/gender|{version}\n# en -> cs\n'
            '#: male\nmsgctxt "male"\nmsgid "Male"\nmsgstr "muž"\n\n'
            f'#: male@definition\nmsgctxt "male@definition"\nmsgid {quote(definition)}\nmsgstr {quote(target)}\n')

    def planned(self):
        self.manifest_file.write_text(json.dumps(self.manifest))
        return plan(self.root, self.cache, self.manifest_file)

    def test_two_versions_have_distinct_canonicals_and_exact_targets(self):
        baseline = (self.root / "input/translations/cs/CodeSystem-gender.po").read_bytes()
        outputs, report = self.planned()
        self.assertEqual(len(outputs), 1)
        generated = json.loads(outputs[0][1])
        self.assertEqual(generated["supplements"], "http://example.org/gender|5.0.0")
        self.assertEqual(generated["version"], "0.2.0")
        self.assertNotEqual(report["targets"][0]["outputCanonical"], generated["url"])
        self.assertEqual(generated["concept"][0]["designation"], [{"language": "cs", "value": "muž"}])
        self.assertEqual(generated["concept"][0]["definition"], "Muž.")
        self.assertNotIn("caseSensitive", generated)
        self.assertNotIn("display", generated["concept"][0])
        self.assertFalse(outputs[0][0].exists())
        self.assertEqual(baseline, (self.root / "input/translations/cs/CodeSystem-gender.po").read_bytes())

    def test_changed_meaning_requires_review_even_with_same_codes(self):
        changed = copy.deepcopy(self.source)
        changed["version"] = "5.0.0"
        changed["concept"][0]["definition"] = "A changed meaning."
        self.manifest["systems"][0]["targets"][1]["source"] = self.store_source("test.newer.r4#1.0.0", changed)
        with self.assertRaisesRegex(ValueError, "Semantic differences require"):
            self.planned()
        self.assertFalse((self.root / "input/resources/CodeSystem-cs-cs-gender-v5.json").exists())

    def test_version_specific_translation_can_resolve_a_review(self):
        changed = copy.deepcopy(self.source)
        changed["version"] = "5.0.0"
        changed["concept"][0]["definition"] = "A changed meaning."
        self.manifest["systems"][0]["targets"][1]["source"] = self.store_source("test.newer.r4#1.0.0", changed)
        filename = "translations/cs/CodeSystem-gender-v5.po"
        self.write_po(filename, "5.0.0", "A changed meaning.", "Změněný význam.")
        self.manifest["systems"][0]["targets"][1]["translationFile"] = filename
        outputs, report = self.planned()
        self.assertEqual(json.loads(outputs[0][1])["concept"][0]["definition"], "Změněný význam.")
        self.assertEqual(report["targets"][1]["translationReuse"], "version-specific-reviewed-po")

    def test_changed_source_hash_is_rejected(self):
        self.manifest["systems"][0]["targets"][1]["source"] = {**self.newer, "sha256": "0" * 64}
        with self.assertRaisesRegex(ValueError, "Source digest changed"):
            self.planned()

    def test_missing_source_version_does_not_fall_back(self):
        self.manifest["systems"][0]["targets"][1]["source"] = {**self.newer, "version": "6.0.0"}
        with self.assertRaisesRegex(ValueError, "Expected exactly one source"):
            self.planned()

    def test_duplicate_output_identity_is_rejected(self):
        self.manifest["systems"][0]["targets"][1]["output"]["id"] = "cs-cs-gender"
        with self.assertRaisesRegex(ValueError, "duplicate output identity"):
            self.planned()

    def test_existing_resource_canonical_collision_is_rejected(self):
        (self.root / "input/resources/CodeSystem-other.json").write_text(json.dumps({
            "resourceType": "CodeSystem", "id": "other", "url": "http://example.org/cs/CodeSystem/cs-cs-gender-v5"}))
        with self.assertRaisesRegex(ValueError, "Output identity already exists"):
            self.planned()

    def test_po_output_collision_is_rejected(self):
        self.write_po("input/translations/cs/CodeSystem-gender-v5.po", "5.0.0")
        with self.assertRaisesRegex(ValueError, "collides with PO"):
            self.planned()

    def test_stale_published_translation_is_rejected(self):
        self.write_po("input/translations/cs/CodeSystem-gender.po", "4.0.1", target="Jiný překlad.")
        with self.assertRaisesRegex(ValueError, "Existing Publisher input/identity differs"):
            self.planned()

    def test_fuzzy_translation_is_rejected(self):
        path = self.root / "translations/cs/CodeSystem-gender.po"
        path.write_text(path.read_text().replace('#: male\n', '#: male\n#, fuzzy\n'))
        with self.assertRaisesRegex(ValueError, "Fuzzy translation requires"):
            self.planned()

    def test_new_target_code_requires_review(self):
        changed = copy.deepcopy(self.source)
        changed["version"] = "5.0.0"
        changed["concept"].append({"code": "unknown", "display": "Unknown"})
        self.manifest["systems"][0]["targets"][1]["source"] = self.store_source("test.newer.r4#1.0.0", changed)
        with self.assertRaisesRegex(ValueError, "Semantic differences require"):
            self.planned()

    def test_missing_ig_resource_reference_is_rejected(self):
        path = self.root / "input/hl7.fhir.r4.cs.xml"
        path.write_text(path.read_text().replace('value="CodeSystem/cs-cs-gender-v5"', 'value="CodeSystem/other"'))
        with self.assertRaisesRegex(ValueError, "exactly one IG resource reference"):
            self.planned()

    def test_r5_core_source_is_rejected_in_an_r4_ig(self):
        metadata = self.cache / "test.newer.r4#1.0.0/package/package.json"
        data = json.loads(metadata.read_text());data["fhirVersions"] = ["5.0.0"]
        metadata.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "outside the IG FHIR context"):
            self.planned()

    def test_manifest_must_match_ig_fhir_release(self):
        self.manifest["fhirVersion"] = "5.0.0"
        with self.assertRaisesRegex(ValueError, "Manifest fhirVersion differs"):
            self.planned()

    def test_path_outside_repository_is_rejected(self):
        self.manifest["systems"][0]["translationSource"]["file"] = "../outside.po"
        with self.assertRaisesRegex(ValueError, "Path leaves the repository"):
            self.planned()


if __name__ == "__main__":
    unittest.main()

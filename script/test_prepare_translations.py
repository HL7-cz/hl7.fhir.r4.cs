"""Regression checks for source pinning; fixtures never use the real FHIR cache."""

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from prepare_translations import PACKAGES, SOURCE_COMMENT, pin_existing


class SourcePinningTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "ig"
        self.cache = Path(self.temp.name) / "cache"
        self.system = "http://hl7.org/fhir/administrative-gender"
        self.name = "CodeSystem-administrative-gender.po"
        self.working = self.root / "translations/cs" / self.name
        self.published = self.root / "input/translations/cs" / self.name
        self.working.parent.mkdir(parents=True)
        self.published.parent.mkdir(parents=True)
        self.source()
        self.inventory()

    def source(self, package=PACKAGES[0], version="4.0.1", display="Male"):
        base = self.cache / package / "package"
        base.mkdir(parents=True, exist_ok=True)
        name, package_version = package.split("#")
        (base / "package.json").write_text(json.dumps({"name": name, "version": package_version}))
        resource = {"resourceType": "CodeSystem", "id": "administrative-gender", "url": self.system,
                    "version": version, "content": "complete", "concept": [{"code": "male", "display": display}]}
        (base / self.name.replace(".po", ".json")).write_text(json.dumps(resource))
        (base / ".index.json").write_text(json.dumps({"files": [{"filename": self.name.replace(".po", ".json"),
            "resourceType": "CodeSystem", "url": self.system, "version": version}]}))

    def inventory(self):
        self.manifest = self.root / "translations/sources.csv"
        with self.manifest.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=["file", "canonical", "version", "package"])
            writer.writeheader()
            writer.writerow({"file": self.name, "canonical": self.system, "version": "4.0.1", "package": PACKAGES[0]})

    def po(self, display="Male", translation="muž", newline="\n", pin=None):
        lines = ['msgid ""', 'msgstr ""', '"Language: cs\\n"', '',
                 '#. Reviewer note', '#: male', 'msgctxt "male"',
                 'msgid ' + json.dumps(display), 'msgstr ' + json.dumps(translation, ensure_ascii=False), '']
        if pin is not None:
            lines.insert(0, SOURCE_COMMENT + " " + pin)
        return newline.join(lines).encode()

    def run_pin(self, **kwargs):
        return pin_existing(self.root, self.cache, **kwargs)

    def test_pins_both_copies_and_preserves_every_original_byte(self):
        for path, newline in [(self.working, "\r\n"), (self.published, "\n")]:
            path.write_bytes(self.po(newline=newline))
        before = {p: p.read_bytes() for p in [self.working, self.published]}
        report = self.run_pin()
        self.assertEqual(report["counts"], {"pinned": 1})
        for path, raw in before.items():
            self.assertTrue(path.read_bytes().endswith(raw))
            self.assertEqual(path.read_bytes().count(SOURCE_COMMENT.encode()), 1)
        self.assertEqual(self.run_pin()["counts"], {"already-pinned": 1})

    def test_published_text_mismatch_blocks_changes_to_both_copies(self):
        self.working.write_bytes(self.po())
        self.published.write_bytes(self.po(display="Male changed"))
        before = [p.read_bytes() for p in [self.working, self.published]]
        report = self.run_pin()
        self.assertEqual(report["counts"], {"review-required": 1})
        self.assertEqual([p.read_bytes() for p in [self.working, self.published]], before)
        self.assertEqual(report["files"][0]["mismatches"][0]["context"], "male")

    def test_conflicting_annotation_is_not_replaced(self):
        self.working.write_bytes(self.po(pin=self.system + "|5.0.0"))
        raw = self.working.read_bytes()
        report = self.run_pin()
        self.assertEqual(report["counts"], {"review-required": 1})
        self.assertEqual(self.working.read_bytes(), raw)

    def test_missing_source_does_not_fall_back_to_another_version(self):
        self.working.write_bytes(self.po())
        self.source(version="5.0.0")
        raw = self.working.read_bytes()
        self.assertEqual(self.run_pin()["counts"], {"review-required": 1})
        self.assertEqual(self.working.read_bytes(), raw)

    def test_reviewed_matrix_selects_exact_source_package(self):
        self.working.write_bytes(self.po())
        self.source(package=PACKAGES[1], version="2.0.0")
        matrix = self.root / "matrix.csv"
        matrix.write_text("system,proposed_source,proposed_version\n" + self.system + "," + PACKAGES[1] + ",2.0.0\n")
        report = self.run_pin(source_matrix=matrix)
        self.assertEqual(report["counts"], {"pinned": 1})
        self.assertTrue(self.working.read_bytes().startswith((SOURCE_COMMENT + " " + self.system + "|2.0.0\n").encode()))

    def test_dry_run_does_not_generate_publish_or_change_inventory(self):
        self.working.write_bytes(self.po())
        raw, inventory = self.working.read_bytes(), self.manifest.read_bytes()
        report = self.run_pin(dry_run=True)
        self.assertEqual(report["counts"], {"would-pin": 1})
        self.assertEqual(self.working.read_bytes(), raw)
        self.assertEqual(self.manifest.read_bytes(), inventory)
        self.assertFalse(self.published.exists())

    def test_untranslated_files_are_not_pinned_or_published(self):
        self.working.write_bytes(self.po(translation=""))
        raw = self.working.read_bytes()
        self.assertEqual(self.run_pin()["counts"], {"untranslated-skipped": 1})
        self.assertEqual(self.working.read_bytes(), raw)
        self.assertFalse(self.published.exists())

    def test_multiline_source_strings_are_compared_as_one_text(self):
        raw = self.po().replace(b'msgid "Male"', b'msgid ""\n"Ma"\n"le"')
        self.working.write_bytes(raw)
        self.assertEqual(self.run_pin()["counts"], {"pinned": 1})
        self.assertTrue(self.working.read_bytes().endswith(raw))

    def test_legacy_reference_can_supply_the_context_without_rewriting_entries(self):
        raw = self.po().replace(b'msgctxt "male"\n', b'')
        self.working.write_bytes(raw)
        self.assertEqual(self.run_pin()["counts"], {"pinned": 1})
        self.assertTrue(self.working.read_bytes().endswith(raw))

    def test_ambiguous_legacy_reference_requires_review(self):
        raw = self.po().replace(b'msgctxt "male"\n', b'').replace(b'#: male', b'#: male female')
        self.working.write_bytes(raw)
        self.assertEqual(self.run_pin()["counts"], {"review-required": 1})
        self.assertEqual(self.working.read_bytes(), raw)

    def test_tampered_source_identity_is_rejected(self):
        self.working.write_bytes(self.po())
        p = self.cache / PACKAGES[0] / 'package' / self.name.replace('.po', '.json')
        r = json.loads(p.read_text())
        r['url'] = 'http://hl7.org/fhir/something-else'
        p.write_text(json.dumps(r))
        raw = self.working.read_bytes()
        self.assertEqual(self.run_pin()["counts"], {"review-required": 1})
        self.assertEqual(self.working.read_bytes(), raw)

    def test_fuzzy_and_plural_entries_require_review(self):
        for raw in [self.po().replace(b'#: male', b'#, fuzzy\n#: male'),
                    self.po().replace(b'msgstr "', b'msgstr[0] "', 1)]:
            with self.subTest(raw=raw):
                self.working.write_bytes(raw)
                self.assertEqual(self.run_pin()["counts"], {"review-required": 1})
                self.assertEqual(self.working.read_bytes(), raw)

    def test_ips_and_dicom_are_excluded_even_when_listed_in_inventory(self):
        for system in ['http://hl7.org/fhir/uv/ips/CodeSystem/absent-unknown-uv-ips',
                       'http://dicom.nema.org/resources/ontology/DCM']:
            with self.subTest(system=system):
                self.system = system
                self.inventory()
                self.working.write_bytes(self.po())
                raw = self.working.read_bytes()
                self.assertEqual(self.run_pin()["counts"], {"excluded-scope": 1})
                self.assertEqual(self.working.read_bytes(), raw)

    def test_cli_returns_failure_and_writes_review_report_without_touching_input(self):
        self.working.write_bytes(self.po(display="Changed"))
        raw = self.working.read_bytes()
        report = self.root / "report.json"
        run = subprocess.run([sys.executable, str(Path(__file__).with_name('prepare_translations.py')),
                              '--root', str(self.root), '--cache', str(self.cache),
                              '--pin-existing', '--dry-run', '--report', str(report)],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 1, run.stderr)
        self.assertEqual(json.loads(report.read_text())["counts"], {"review-required": 1})
        self.assertEqual(self.working.read_bytes(), raw)


if __name__ == '__main__':
    unittest.main()

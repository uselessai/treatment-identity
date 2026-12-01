"""The readable report written next to every certificate and profile."""
from __future__ import annotations

import csv
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from treatment_identity import Certificate                     # noqa: E402
from treatment_identity.checks import CheckResult               # noqa: E402
from treatment_identity.report import markdown, write_profile   # noqa: E402

os.environ["DDC_REPORT_SELFTEST"] = "0"


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.cert = Certificate("toy.Loader", "two requirements")
        self.cert.add(CheckResult("requirement:window", "FAIL", "window: declared 'moves'; the same window in all 8 draws",
                                  {"declared": "moves", "observed": "fixed", "source": "contract.yml"}))
        self.cert.add(CheckResult("requirement:frames", "PASS", "frames: declared 5; 5 frame(s) per item",
                                  {"declared": 5, "observed": 5, "source": "options.yml: num_frame"}))

    def test_writing_a_certificate_writes_its_report_and_csv(self):
        path = self.cert.write(self.tmp / "certificate.json")
        md = (self.tmp / "certificate.md").read_text()
        rows = list(csv.DictReader(open(self.tmp / "certificate.checks.csv")))
        self.assertTrue(path.exists())
        self.assertIn("[certificate.json (the record)](certificate.json)", md)
        self.assertIn("(certificate.checks.csv)", md)
        self.assertIn("## Result: ❌ FAIL", md)
        self.assertEqual([r["status"] for r in rows], ["FAIL", "PASS"])
        self.assertEqual(rows[0]["source"], "contract.yml")

    def test_every_verdict_is_traced_to_its_source_and_rule(self):
        self.cert.write(self.tmp / "certificate.json")
        md = (self.tmp / "certificate.md").read_text()
        self.assertIn("1. **Requirement:** `moves` — from `contract.yml`", md)
        self.assertIn("8 draws", md)                       # the rule of the window check
        self.assertIn("`gates[0].evidence`", md)

    def test_the_record_names_the_ddc_that_wrote_it(self):
        self.cert.write(self.tmp / "certificate.json")
        doc = json.loads((self.tmp / "certificate.json").read_text())
        self.assertIn("treatment-identity", doc["environment"]["packages"])
        md = (self.tmp / "certificate.md").read_text()
        self.assertIn("**DDC that wrote this report:**", md)
        self.assertIn("[certificate.trace.md](certificate.trace.md)", md)   # the run, step by step
        self.assertNotIn("Self-test", md)                                   # about this run only

    def test_no_report_when_asked_not_to(self):
        self.cert.write(self.tmp / "c.json", report=False)
        self.assertFalse((self.tmp / "c.md").exists())

    def test_a_profile_has_a_report_without_verdicts(self):
        profile = {"loader": "toy.Loader", "window": {"frames": 5, "note": "5 frame(s) per item; 8 distinct windows"},
                   "streams": {"gt": {"shape": [8, 8, 3], "frames": 5, "range": [0, 1], "channels": 3,
                                      "identical_channels": False}}}
        files = write_profile(profile, self.tmp / "profile.json")
        md = (self.tmp / "profile.md").read_text()
        self.assertEqual([f.name for f in files][:2], ["profile.json", "profile.md"])
        self.assertNotIn("## Verdicts", md)
        self.assertIn("8 distinct windows", md)
        self.assertIn("| 8 × 8 × 3 |", markdown(profile, self.tmp / "profile.json", selftest=False))


if __name__ == "__main__":
    unittest.main()

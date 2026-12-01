"""The step-by-step record of what DDC did, written next to every report."""
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ["DDC_REPORT_SELFTEST"] = "0"

from treatment_identity import Certificate, trace                  # noqa: E402
from treatment_identity.adapter import LoaderSpec, Sample         # noqa: E402
from treatment_identity.checks import CheckResult                 # noqa: E402
from treatment_identity.fixtures import make_index_encoded        # noqa: E402


class Toy:
    name = "toy"

    def build(self, spec):
        return [1, 2, 3]

    def sample(self, loader, index):
        return Sample(lq=np.zeros((2, 8, 8, 3), np.float32), gt=np.ones((2, 8, 8, 3), np.float32),
                      frame_ids=[index, index + 1])


class TraceTests(unittest.TestCase):
    def test_calls_fixtures_and_verdicts_are_written_in_order(self):
        tmp = Path(tempfile.mkdtemp())
        cert = Certificate("toy", "a requirement")
        trace.write(tmp / "before.json", "certificate", "earlier work")   # start from here
        trace.section("Step A", "what happens in step A")
        make_index_encoded(tmp / "fx", n_frames=3, shape=(16, 16))
        adapter = trace.attach(Toy())
        loader = adapter.build(LoaderSpec(gt_root=tmp / "fx", num_frames=2))
        adapter.sample(loader, 0)
        cert.add(CheckResult("requirement:frames", "PASS", "frames: declared 2; 2 frame(s) per item",
                             {"declared": 2, "observed": 2, "source": "contract.yml"}))
        cert.write(tmp / "certificate.json")
        md = (tmp / "certificate.trace.md").read_text()
        events = [json.loads(l) for l in open(tmp / "certificate.trace.jsonl")]
        kinds = [e["kind"] for e in events]
        self.assertEqual(kinds[:5], ["section", "fixture", "build", "sample", "verdict"])
        self.assertIn("frame-index", events[1]["text"])
        self.assertIn("num_frames=2", events[2]["text"])
        self.assertIn("GT (2, 8, 8, 3) float32 in [1, 1]", events[3]["text"])
        self.assertEqual(events[3]["frame_ids"], [0, 1])
        self.assertTrue((tmp / events[3]["images"]["gt"]).exists())
        self.assertIn("## 1. Step A", md)
        self.assertIn("certificate.trace.md (what DDC did, step by step)", (tmp / "certificate.md").read_text())

    def test_the_adapter_still_returns_what_the_loader_returns(self):
        adapter = trace.attach(Toy())
        trace.attach(adapter)                                             # idempotent
        s = adapter.sample(adapter.build(LoaderSpec(gt_root=Path("."))), 4)
        self.assertEqual(s.frame_ids, [4, 5])
        self.assertEqual(float(np.asarray(s.gt).max()), 1.0)

    def test_nothing_is_recorded_while_paused(self):
        n = len(trace._T.events)
        with trace.paused():
            trace.note("hidden")
        self.assertEqual(len(trace._T.events), n)


if __name__ == "__main__":
    unittest.main()

"""The command line: python -m treatment_identity <command>."""
from __future__ import annotations

import contextlib
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ["DDC_REPORT_SELFTEST"] = "0"

from treatment_identity import cli                                  # noqa: E402

ADAPTER = '''
import cv2, numpy as np, random
from pathlib import Path
from treatment_identity.adapter import Sample

class Tiny:
    name = "tiny"
    def build(self, spec):
        clip = sorted(p for p in Path(spec.gt_root).iterdir() if p.is_dir())[0]
        lq_clip = sorted(p for p in Path(spec.lq_root or spec.gt_root).iterdir() if p.is_dir())[0]
        self.n = spec.num_frames
        return (sorted(clip.glob("*.png")), sorted(lq_clip.glob("*.png")))
    def sample(self, loader, index):
        gt, lq = loader
        s = random.randint(0, len(gt) - self.n)
        read = lambda fs: np.stack([cv2.imread(str(f))[:32, :32] for f in fs[s:s + self.n]]) / 255.0
        return Sample(lq=read(lq), gt=read(gt))
'''


class CliTests(unittest.TestCase):
    def setUp(self):
        self._images = os.environ.get("DDC_TRACE_IMAGES")
        os.environ["DDC_TRACE_IMAGES"] = "0"
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "tiny_adapter.py").write_text(ADAPTER)

    def tearDown(self):
        if self._images is None:
            os.environ.pop("DDC_TRACE_IMAGES", None)
        else:
            os.environ["DDC_TRACE_IMAGES"] = self._images

    def run_cli(self, *argv) -> int:
        with contextlib.redirect_stdout(io.StringIO()):
            return cli.main(list(argv))

    def test_help_of_every_command(self):
        for argv in (["--help"], ["profile", "--help"], ["check", "--help"], ["report", "--help"],
                     ["selftest", "--help"], ["wizard", "--help"]):
            out = io.StringIO()
            with contextlib.redirect_stdout(out), self.assertRaises(SystemExit) as e:
                cli.main(argv)
            self.assertEqual(e.exception.code, 0, argv)
            self.assertIn("example", out.getvalue(), argv)

    def test_check_exit_status_follows_the_verdicts(self):
        good, bad = self.tmp / "good.yml", self.tmp / "bad.yml"
        good.write_text("requirements:\n  frames: 5\n  window: moves\n  input: stored\n")
        bad.write_text("requirements:\n  frames: 5\n  window: fixed\n")
        adapter = str(self.tmp / "tiny_adapter.py")
        self.assertEqual(self.run_cli("check", "--adapter", adapter, "--contract", str(good),
                                      "--out", str(self.tmp / "g")), 0)
        self.assertEqual(self.run_cli("check", "--adapter", adapter + ":Tiny", "--contract", str(bad),
                                      "--out", str(self.tmp / "b")), 1)
        md = (self.tmp / "b" / "certificate.md").read_text()
        self.assertIn("## How to run this again", md)
        self.assertTrue((self.tmp / "b" / "certificate.trace.md").exists())

    def test_an_adapter_file_with_no_adapter_is_reported(self):
        (self.tmp / "empty.py").write_text("x = 1\n")
        with self.assertRaises(SystemExit) as e:
            cli.load_adapter(str(self.tmp / "empty.py"))
        self.assertIn("adapter classes found: none", str(e.exception))


if __name__ == "__main__":
    unittest.main()

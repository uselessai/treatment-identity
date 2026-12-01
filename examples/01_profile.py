"""Step 1: the profile. What does the loader deliver? No requirement, no verdict.

    python examples/01_profile.py

Writes examples/out/profile.json and its readable report, examples/out/profile.md.
"""
import argparse
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from toy_adapter import ToyAdapter                       # noqa: E402
from treatment_identity.profile import describe_loader   # noqa: E402
from treatment_identity.report import write_profile      # noqa: E402

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                             epilog="the same from the command line of DDC:\n"
                                    "  python -m treatment_identity profile --adapter examples/toy_adapter.py "
                                    "--out examples/out")
ap.add_argument("--out", type=Path, default=HERE / "out", help="folder for the results (default: examples/out)")
args = ap.parse_args()

start = time.monotonic()
profile = describe_loader(ToyAdapter())
files = write_profile(profile, args.out / "profile.json")
print(f"profile taken in {time.monotonic() - start:.1f} s")
for name in ("streams", "window", "input_source", "content"):
    part = profile[name]
    print(f"  {name:13s} {part.get('note') or part}")
print("wrote " + ", ".join(str(f) for f in files))

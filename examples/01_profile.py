"""Step 1: the profile. What does the loader deliver? No requirement, no verdict.

    python examples/01_profile.py

Writes examples/out/profile.json and its readable report, examples/out/profile.md.
"""
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from toy_adapter import ToyAdapter                       # noqa: E402
from treatment_identity.profile import describe_loader   # noqa: E402
from treatment_identity.report import write_profile      # noqa: E402

start = time.monotonic()
profile = describe_loader(ToyAdapter())
files = write_profile(profile, HERE / "out" / "profile.json")
print(f"profile taken in {time.monotonic() - start:.1f} s")
for name in ("streams", "window", "input_source", "content"):
    part = profile[name]
    print(f"  {name:13s} {part.get('note') or part}")
print("wrote " + ", ".join(str(f.relative_to(HERE)) for f in files))

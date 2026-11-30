"""Step 2: requirements and verdicts. Does the delivery meet what the experiment requires?

    python examples/02_check.py

The requirements are in examples/contract.yml. Writes the certificate
examples/out/certificate.json, its report certificate.md and a CSV with one
row per check, certificate.checks.csv.

Two kinds of checks are used, as in the article:
  * requirements judged on the profile (the vocabulary of contract.yml,
    the same one the wizard uses);
  * checks run through the adapter with their own fixtures, which keep more
    evidence (the frame indices of every draw, the value anchors, ...).
"""
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from toy_adapter import ToyAdapter                                       # noqa: E402
from treatment_identity import (Certificate, ContentContract,            # noqa: E402
                                StreamContract, check_channel_content,
                                check_temporal_window, check_value_range)
from treatment_identity.profile import describe_loader                   # noqa: E402
from treatment_identity.requirements import combine, judge, load_contract  # noqa: E402

adapter = ToyAdapter()
cert = Certificate(adapter.name, "the requirements of examples/contract.yml")

# 1. requirements of contract.yml, judged on the profile
profile = describe_loader(adapter)
requirements = combine({}, load_contract(HERE / "contract.yml"), "contract.yml")
for result in judge(profile, requirements):
    cert.add(result)

# 2. checks through the adapter, each on its own fixture
work = Path(tempfile.mkdtemp(prefix="ddc_example_"))
cert.add(check_temporal_window(adapter, work, num_frames=5))
rgb01 = ContentContract(lq=StreamContract(value_range=(0.0, 1.0), require_range_extrema=True,
                                          channels=3, require_distinct_channels=True),
                        gt=StreamContract(value_range=(0.0, 1.0), require_range_extrema=True,
                                          channels=3, require_distinct_channels=True))
cert.add(check_value_range(adapter, work, rgb01))
cert.add(check_channel_content(adapter, work, rgb01))

cert.profile = profile
cert.write(HERE / "out" / "certificate.json")    # also writes certificate.md and certificate.checks.csv
print(cert.summary())
print("wrote out/certificate.json, out/certificate.md, out/certificate.checks.csv")

"""Seed the generators an audited loader can draw from and record the boundary.

The protocol applies the seed before loader construction and again before
probes that consume randomness. The seed and reached generators are recorded in
the certificate; generators outside this mechanism's control are named rather
than assumed away.
"""

from __future__ import annotations

import random

import numpy as np

__all__ = ["seed_all", "UNCONTROLLED"]

#: Generators known to ignore the seeds below, and why. A gate that depends on
#: one of these cannot promise reproducibility, and says so in its evidence.
UNCONTROLLED = {
    "albumentations": (
        "maintains its own generator, not derived from the Python, NumPy or "
        "PyTorch seeds; observed to change an operator's output under matched "
        "seeds"
    ),
}


def seed_all(seed: int) -> dict[str, object]:
    """Seed every generator we can reach; report what was reached.

    Returns a record for the certificate: which generators were seeded, and
    which known generators were not. Callers must not treat a successful return
    as a guarantee of bit-reproducibility --- it is a guarantee about the RNGs
    named in the record and nothing else.
    """
    seeded: list[str] = []

    random.seed(seed)
    seeded.append("python.random")

    np.random.seed(seed)
    seeded.append("numpy.random")

    try:  # torch is optional: the protocol runs on CPU with or without it
        import torch
    except ImportError:
        pass
    else:
        torch.manual_seed(seed)
        seeded.append("torch")
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
            seeded.append("torch.cuda")

    record = {"seed": seed, "seeded": seeded, "uncontrolled": sorted(UNCONTROLLED)}
    from . import trace
    trace.seed(record)
    return record

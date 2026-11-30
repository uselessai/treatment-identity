"""Write a few random clips to data/gt and data/lq, so that train.py can run.

    python make_data.py

DDC never reads these images: it replaces them by its fixtures. They exist so
that the project works on its own, as a real project would.
"""
from pathlib import Path

import cv2
import numpy as np

rng = np.random.default_rng(0)
here = Path(__file__).resolve().parent
for c in range(2):
    clip = rng.integers(0, 256, (20, 160, 240, 3), dtype=np.uint8)
    for stream, frames in (("gt", clip), ("lq", np.clip(clip + rng.normal(0, 20, clip.shape), 0, 255))):
        d = here / "data" / stream / f"clip_{c:03d}"
        d.mkdir(parents=True, exist_ok=True)
        for i, f in enumerate(frames.astype(np.uint8)):
            cv2.imwrite(str(d / f"{i:08d}.png"), f)
print(f"wrote 2 clips of 20 frames to {here / 'data'}")

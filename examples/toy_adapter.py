"""The adapter of the toy project: everything you write to connect DDC to a loader.

It builds the project's own loader on the folders where DDC has written its
fixtures (``build``) and returns one item as a ``Sample`` (``sample``). DDC
calls these two methods; the fixtures, the repeated draws, the checks, the
profile and the report are DDC's.
"""
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))           # the DDC package of this clone
sys.path.insert(0, str(HERE / "toy_project"))  # the project being checked

from treatment_identity.adapter import LoaderSpec, Sample  # noqa: E402

# The value of the project's own configuration (toy_project/options.yml).
CONFIGURED_PATCH = 128


def fitted(configured: int, root: Path) -> int:
    """The configured patch, or the largest the fixture holds when it is smaller.

    Some fixtures are small (the frame-window clip is 64 x 64 pixels); a
    loader asked to crop more than the picture fails, so it is asked for less.
    """
    first = next(iter(sorted(Path(root).rglob("*.png"))))
    return min(configured, *cv2.imread(str(first)).shape[:2])


class ToyAdapter:
    #: How this loader is named in the profile, the certificate and the report.
    name = "toy_project.ClipDataset"

    def __init__(self, dataset_class=None):
        if dataset_class is None:
            # the project's ORIGINAL loader class, imported, not copied
            from data import ClipDataset
            dataset_class = ClipDataset
        self._cls = dataset_class

    def build(self, spec: LoaderSpec):
        """DDC calls this after writing a fixture: spec says where it is."""
        opt = {
            "dataroot_gt": str(spec.gt_root),                  # DDC's GT folder
            "dataroot_lq": str(spec.lq_root or spec.gt_root),  # DDC's input folder
            "num_frame": spec.num_frames,                      # frames DDC asks for
            "gt_size": fitted(CONFIGURED_PATCH, spec.gt_root),
            "use_hflip": True,
        }
        # the same call the project's train.py makes: ClipDataset(options)
        return self._cls(opt)

    def sample(self, loader, index: int) -> Sample:
        """DDC calls this for every item it wants to look at."""
        item = loader[index % len(loader)]                     # the project's __getitem__
        # The project returns tensors (T, C, H, W); DDC reads either layout.
        return Sample(lq=np.asarray(item["lq"]), gt=np.asarray(item["gt"]))

    def __len__(self):
        return 8

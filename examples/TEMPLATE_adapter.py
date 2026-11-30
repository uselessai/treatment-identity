"""Template: copy this file next to your project and fill in the four TODOs.

An adapter connects DDC to one training loader without changing the loader.
It needs a name and two methods. DDC writes a small fixture to disk, calls
``build`` with the folders where it is, and then calls ``sample`` as many times
as it needs; everything else (fixtures, draws, checks, profile, certificate,
report) is DDC's.

Then run, from the folder of this file:

    python -c "from my_adapter import MyAdapter; \
               from treatment_identity.report import write_profile; \
               from treatment_identity.profile import describe_loader; \
               write_profile(describe_loader(MyAdapter()), 'out/profile.json')"

and read out/profile.md. See examples/02_check.py to add requirements.
"""
import sys
from pathlib import Path

import numpy as np

from treatment_identity.adapter import LoaderSpec, Sample

# TODO 1: where your project is, so that its modules can be imported.
PROJECT_ROOT = Path("/path/to/your/project")
sys.path.insert(0, str(PROJECT_ROOT))


class MyAdapter:
    # TODO 2: a name for the loader, as it will appear in the reports.
    name = "my_project.MyTrainDataset"

    def __init__(self):
        # TODO 3: import your project's ORIGINAL training dataset class.
        from my_project.data import MyTrainDataset  # noqa: F401  (replace)
        self._cls = MyTrainDataset

    def build(self, spec: LoaderSpec):
        """Build your loader on DDC's fixture.

        DDC has written clips of numbered PNG frames:
            spec.gt_root/clip_000/00000000.png ...   ground truth (clean)
            spec.lq_root/clip_000/00000000.png ...   stored degraded input (same names)
        Other fields: spec.num_frames (frames per item DDC asks for), spec.seed,
        spec.train, spec.use_precomputed_lq, spec.options.

        TODO 4a: build the loader exactly as your training script does, with
        your configuration, pointing its data folders at spec.gt_root and
        spec.lq_root. If your loader expects another layout (two folders named
        'input' and 'target', a list of files, a ZIP per clip...), put links to
        the fixture files there first; never change the loader itself.
        """
        opt = {"dataroot_gt": str(spec.gt_root),
               "dataroot_lq": str(spec.lq_root or spec.gt_root),
               "num_frame": spec.num_frames}
        return self._cls(opt)

    def sample(self, loader, index: int) -> Sample:
        """Return one item, as the training loop would receive it.

        TODO 4b: say which entry of the item is the model input (lq) and which
        the ground truth (gt). Frames may be (H, W, C) or (C, H, W), one frame
        or a sequence; values as the loader delivers them (do not rescale).
        If your loader has no ground truth, return gt=None.
        """
        item = loader[index % len(loader)]
        return Sample(lq=np.asarray(item["lq"]), gt=np.asarray(item["gt"]))

    # Optional, for the operation counts and order: create a CallRecorder in
    # __init__ and wrap the functions your loader calls, for example
    #     from treatment_identity.adapter import CallRecorder
    #     self.recorder = CallRecorder()
    #     self.recorder.wrap(my_project.degradations, "add_blur", "blur")
    # Each wrapped function is recorded and then runs unchanged.

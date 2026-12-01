# How DDC works

DDC runs a training loader on **fixtures**, small synthetic inputs whose content
says what was done to them, and reads back what the loader delivered. This page
explains the fixtures, the adapter (which code is yours, DDC's and your
project's), how DDC collects the output, and what the wizard does instead of an
adapter. The figures are made by [`make_figures.py`](make_figures.py) with
DDC's own functions.

Two words used throughout: the **ground truth (GT)** is the clean image the
model should produce (`gt`, `H`, `target` in most code); the **input** is the
degraded image the model receives (`lq`, `L`, `input`).

## 1. The fixtures

The shape of a tensor says little about how it was made: a crop and a resize to
256 × 256 give the same shape and a different picture. Each fixture is drawn so
that one operation leaves a trace that can be read in the pixels.

### Fixture 1 · Does the loader use the stored input, or make its own?

Some projects store pairs (degraded input, GT) in two folders; others store
only the GT and make the degraded input on the fly. DDC puts a checkerboard in
the input folder and a flat grey in the GT folder:

![The stored-input fixture](img/1a_input_fixture.png)

No degradation of a flat grey (blur, noise, JPEG) produces a black-and-white
checkerboard, so if the checkerboard comes out, the loader read the stored
input:

![The two possible outcomes](img/1b_input_outcomes.png)

DDC measures the share of pure black (< 15) and pure white (> 240) pixels in the
delivered input: if both are at least 20 %, it is the checkerboard. Over 8
draws: in all → "reads a pre-rendered input"; in none → "manufactures its input".
With an adapter that offers `disable_generator`, the function that would make
the input is also replaced by one that raises if called.

### Fixture 2 · Which frames does each item hold, and does the window move?

Every pixel of frame *i* has value *i*. Small marks at 0 and 255 in every 16 ×
16 tile tell DDC how the values were converted (to [0, 1], to [−1, 1]), so the
number can be read back without ambiguity:

![The frame-window fixture](img/2a_window_fixture.png)

DDC asks for 8 items of 5 frames and reads the number of every delivered frame
(the median of its pixels). A loader that draws a random start delivers
different windows; a loader that draws one and ignores it delivers the same:

![A window that moves](img/2b_window_moves.png)
![A window that does not](img/2c_window_fixed.png)

### Fixture 3 · Value range and channels

Each channel has its own pattern, and one column in four is pure 0 and the
next pure 255 in all channels, so any crop holds both extremes:

![The channel fixture](img/3a_channels_fixture.png)

DDC reads the smallest and largest delivered value, and the mean difference
between every pair of channels. A silent division by 255 does not show in the
picture but does in the numbers; channels copied from a grey image become
identical:

![What the numbers show](img/3b_channels_outcomes.png)

### Fixture 4 · Crop, rescale, reshape or turn?

Bars that repeat every 24 pixels across and every 40 down (and at three other
sizes, so that a pattern stays measurable after a strong reduction):

![The content-scale fixture](img/4a_scale_fixture.png)

DDC measures the period of each axis in the delivery and divides it by the one
drawn, which gives a scale factor per axis. Both 1: a crop. Equal: a rescale.
Different: a reshape. The two kinds of bar have different shapes, so a turn is
recognised even after a colour conversion:

![Four things a loader may do](img/4b_scale_outcomes.png)

The fixture is drawn in five proportions,

![Five source shapes](img/4a2_five_shapes.png)

because one shape can hide a deformation: a loader that forces every image
into a square leaves a square source unchanged.

![Why five shapes](img/4c_why_five_shapes.png)

## 2. The adapter: whose code is which

An adapter does not contain the project's code: it **imports** the project's
loader and **calls** it, the way the project's training script does. This is
the shortest adapter of the article (MPRNet, 40 lines), with every line
marked: **[MPRNet]** the project's original code, **[DDC]** DDC's interface,
**[you]** what the person connecting DDC writes.

How MPRNet itself builds its loader (`Denoising/train.py`, lines 22, 45, 89;
`Denoising/data_RGB.py`, lines 2–6):

```python
from data_RGB import get_training_data                     # [MPRNet] train.py, line 22
train_dir = opt.TRAINING.TRAIN_DIR                         # [MPRNet] './Datasets/SIDD/train'
train_dataset = get_training_data(train_dir, {'patch_size': opt.TRAINING.TRAIN_PS})   # line 89: 128

# data_RGB.py:  def get_training_data(rgb_dir, img_options):
#                   assert os.path.exists(rgb_dir)
#                   return DataLoaderTrain(rgb_dir, img_options)   # class in dataset_RGB.py, line 13
```

The adapter (`studies/adapters/adapters_mprnet.py`):

```python
import sys
from pathlib import Path
import numpy as np
from treatment_identity.adapter import LoaderSpec, Sample      # [DDC] the common format
from _configured import fitted                                 # [you] studies' helper: configured patch, or what fits
MPRNET_ROOT = Path("/path/to/MPRNet")                          # [you] where the project is


class MprnetAdapter:                                           # [you] a plain class
    name = "mprnet.DataLoaderTrain"                            # [you] its name in the reports

    def __init__(self, root=MPRNET_ROOT):
        sys.path.insert(0, str(root / "Denoising"))            # [you] make the project importable
        from dataset_RGB import DataLoaderTrain                # [MPRNet] the ORIGINAL class, not a copy
        self._cls = DataLoaderTrain

    def build(self, spec):                                     # [DDC] called after DDC writes a fixture
        gt_root, lq_root = Path(spec.gt_root), Path(spec.lq_root or spec.gt_root)   # [DDC] its folders
        stage = gt_root.parent / "mprnet_stage"
        # [you] MPRNet looks for <folder>/input and <folder>/target: put links to
        # the fixture's PNG files there (a link, not a copy; no function is wrapped)
        for name, src in (("target", gt_root), ("input", lq_root)):
            d = stage / name
            d.mkdir(parents=True, exist_ok=True)
            for f in sorted(src.rglob("*.png")):
                link = d / f"{f.parent.name}_{f.name}"
                if not link.exists():
                    link.symlink_to(f.resolve())
        # [MPRNet] the same call as train.py: runs the original __init__
        return self._cls(str(stage), img_options={"patch_size": fitted(128, gt_root)})

    def sample(self, loader, index):                           # [DDC] called for every item DDC looks at
        clean, noisy, *_ = loader[index % len(loader)]         # [MPRNet] runs the original __getitem__:
                                                               #   reads, crops at random, flips or turns;
                                                               #   returns (GT, input, file name)
        return Sample(gt=np.asarray(clean), lq=np.asarray(noisy))   # [DDC] which is the GT, which the input
```

What MPRNet's `__getitem__` does is what DDC then reports: its profile in the
article says *values 0–1, reads the stored input, one frame per item, crops,
and turns some items*; each of these comes from a line of the original code
(`TF.to_tensor`, `Image.open(inp_path)`, the random crop, the `aug` branches).
DDC sees them without reading that code.

## 3. How DDC collects the output

DDC does not intercept the loader to catch what it returns: **DDC is the one
that calls**. It calls `build` and `sample`; `sample` calls the project's
loader and returns what it delivers. This is, shortened, how DDC measures the
frame window (`treatment_identity/profile.py`, `observe_window`):

```python
make_index_encoded(workdir / "GT", n_frames=128)       # 1. DDC writes the fixture
spec = LoaderSpec(gt_root=workdir / "GT", lq_root=workdir / "LQ", num_frames=5)
loader = adapter.build(spec)                           # 2. the adapter builds the project's loader
for i in range(8):
    sample = adapter.sample(loader, i)                 # 3. the adapter returns the project's item
    a = np.asarray(sample.gt)                          # 4. DDC has the delivered pixels
    windows.append(tuple(decode_index(a[f]) for f in range(a.shape[0])))   # 5. frame numbers
distinct = len(set(windows))                           # 6. how many windows in 8 draws
```

**Operations** (which functions ran, how often, in what order) are not visible
in the image. For them there is a wrapper, `CallRecorder.wrap`
(`treatment_identity/adapter.py`): it replaces a function of the project by
one that notes the call and runs the original with the same arguments,
returning its result untouched:

```python
def wrap(self, owner, attr, label):
    original = getattr(owner, attr)                    # e.g. the project's add_blur
    def wrapper(*args, **kwargs):
        recorder.record(label)                         # note: "blur was called"
        return original(*args, **kwargs)               # run the original, return its result
    setattr(owner, attr, wrapper)                      # the project now calls wrapper
```

DDC empties the list before each item and reads it after; 12 items give 12
orders, and one order in 12 draws means the order is fixed.

## 4. The wizard: the adapter, made from the training command

The wizard needs no adapter because it builds one from your running script:

1. **It catches the dataset.** It replaces `torch.utils.data.DataLoader.__init__`
   by a function that, when your script creates the training DataLoader,
   raises an exception carrying the dataset. The wizard catches it: it now has
   the dataset your code built from your configuration, and training never
   starts.
2. **It serves the fixtures.** It replaces `open`, `cv2.imread` and the video
   reader, so that every image the dataset reads under its data folders comes
   from the current fixture.
3. **It records every call** of your project's code, and every call that code
   makes into other libraries, with Python's `sys.setprofile`; nothing has to
   be named.
4. From there it does what an adapter does: `loader[i]`, takes the input and
   the GT of the item by their names, and returns a `Sample`. Items are drawn
   from your project's folder, as in training.

## 5. The trace: every step, recorded

While DDC works, `treatment_identity.trace` notes each step: the fixtures it
writes, the seeds, every call it makes to `build` and `sample` (it wraps the
adapter's two methods, which still run unchanged), what each item delivered,
what DDC read from it, every change it makes to the execution and every
verdict. Next to each report it writes `<name>.trace.md` (readable, with a
thumbnail of each item), `<name>.trace.jsonl` and the thumbnails. Set
`DDC_TRACE=0` to record nothing, `DDC_TRACE_IMAGES=0` to keep no thumbnails.

## 6. From observations to verdicts

The profile only describes. A **requirement** (from a contract, from your
configuration, or passed to a check) turns an observation into a verdict, with
one of five statuses: `PASS`, `FAIL`, `UNDECL` (nothing was declared), `N/A`
(the contract says it does not apply), `SKIP` (the observation could not be
obtained). [READING_THE_RESULTS.md](READING_THE_RESULTS.md) explains the
reports; [VALIDATING_DDC.md](VALIDATING_DDC.md) how the checks are validated.

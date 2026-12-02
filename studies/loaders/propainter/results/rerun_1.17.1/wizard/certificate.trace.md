# What DDC did, step by step: TrainDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zProPainter --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/propainter/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/propainter/results/rerun_1.17.1/wizard --follow-config -- python train.py -c configs/train_propainter.json`, from `/path/to/zProPainter`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 51.1 s: DDC wrote 32 fixture(s), called your loader's `build` 17 time(s) and `sample` 96 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

| Icon | Meaning |
|---|---|
| 🧪 | a fixture DDC wrote to disk |
| 🎲 | the seeds DDC set |
| ➡️ | DDC called `build`: your loader was made on the fixture |
| ⬅️ | DDC called `sample`: what your loader returned |
| 🔎 | what DDC read from what was returned |
| 🔧 | a change DDC made to the execution |
| 📝 | a note |
| ✅ ❌ ⚠️ ➖ ⏭️ | a verdict |
| 🛑 | an error raised by the loader |

## Steps

| # | Step | Fixtures | `build` | `sample` | Verdicts |
|---|---|---|---|---|---|
| 1 | [Wizard · running the training command](#step-1) | 0 | 0 | 0 |  |
| 2 | [Profile · streams: what the model receives](#step-2) | 2 | 1 | 1 |  |
| 3 | [Profile · operations](#step-3) | 2 | 1 | 12 |  |
| 4 | [Profile · content scale](#step-4) | 22 | 11 | 51 |  |
| 5 | [Profile · frame window](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 |  |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `train.py -c configs/.ddc_wizard_train_propainter.json` in /path/to/zProPainter and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.58 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.58 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zProPainter/datasets/youtube-vos/JPEGImages (gt)
- `1.57 s` 📝 the project created its training DataLoader: dataset TrainDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.65 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.00 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpy2vlgupq/s/GT/clip_000`
- `2.35 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpy2vlgupq/s/LQ/clip_000`
- `3.00 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.66 s)
- `3.17 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.16 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00077.jpg`, `JPEGImages/003234408d/00078.jpg`, `JPEGImages/003234408d/00079.jpg`, `JPEGImages/003234408d/00080.jpg`, `JPEGImages/003234408d/00081.jpg`, `JPEGImages/003234408d/00082.jpg` … (16 files)
- `3.17 s` 🔎 input: one frame [240, 432, 3], 16 frame(s), values from -1.0 to 1.0, 3 channel(s)
- `3.17 s` 🔎 GT: one frame [240, 432, 3], 16 frame(s), values from -1.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `3.18 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.18 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpy2vlgupq/o/GT/clip_000`
- `3.19 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpy2vlgupq/o/LQ/clip_000`
- `3.29 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.10 s)
- `3.39 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00077.jpg`, `JPEGImages/003234408d/00078.jpg`, `JPEGImages/003234408d/00079.jpg`, `JPEGImages/003234408d/00080.jpg`, `JPEGImages/003234408d/00081.jpg`, `JPEGImages/003234408d/00082.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `PIL.Image.size` ×540, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `numpy.random.mtrand.RandomState.normal` ×371, `numpy.clip` ×358 … (865 functions)
- `3.39 s` 🔎 draw 1: 15990 calls recorded, 865 different functions
- `3.49 s` ⬅️ DDC called sample(loader, 1) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00018.jpg`, `JPEGImages/0043f083b5/00019.jpg`, `JPEGImages/0043f083b5/00020.jpg`, `JPEGImages/0043f083b5/00021.jpg`, `JPEGImages/0043f083b5/00022.jpg`, `JPEGImages/0043f083b5/00023.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `PIL.Image.size` ×540, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `numpy.random.mtrand.RandomState.normal` ×367, `numpy.clip` ×358 … (865 functions)
- `3.50 s` 🔎 draw 2: 16064 calls recorded, 865 different functions
- `3.60 s` ⬅️ DDC called sample(loader, 2) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00140.jpg`, `JPEGImages/0044fa5fba/00141.jpg`, `JPEGImages/0044fa5fba/00142.jpg`, `JPEGImages/0044fa5fba/00143.jpg`, `JPEGImages/0044fa5fba/00144.jpg`, `JPEGImages/0044fa5fba/00145.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `PIL.Image.size` ×540, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `numpy.random.mtrand.RandomState.normal` ×372, `numpy.clip` ×358 … (865 functions)
- `3.60 s` 🔎 draw 3: 16036 calls recorded, 865 different functions
- `3.71 s` ⬅️ DDC called sample(loader, 3) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00036.jpg`, `JPEGImages/005a527edd/00037.jpg`, `JPEGImages/005a527edd/00038.jpg`, `JPEGImages/005a527edd/00039.jpg`, `JPEGImages/005a527edd/00040.jpg`, `JPEGImages/005a527edd/00041.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `PIL.Image.size` ×540, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `numpy.random.mtrand.RandomState.normal` ×368, `numpy.clip` ×358 … (866 functions)
- `3.71 s` 🔎 draw 4: 16084 calls recorded, 866 different functions
- `3.81 s` ⬅️ DDC called sample(loader, 4) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/0065b171f9/00138.jpg`, `JPEGImages/0065b171f9/00139.jpg`, `JPEGImages/0065b171f9/00140.jpg`, `JPEGImages/0065b171f9/00141.jpg`, `JPEGImages/0065b171f9/00142.jpg`, `JPEGImages/0065b171f9/00143.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `PIL.Image.size` ×540, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `numpy.random.mtrand.RandomState.normal` ×367, `numpy.clip` ×358 … (865 functions)
- `3.81 s` 🔎 draw 5: 16021 calls recorded, 865 different functions
- `3.91 s` ⬅️ DDC called sample(loader, 5) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/00917dcfc4/00168.jpg`, `JPEGImages/00917dcfc4/00169.jpg`, `JPEGImages/00917dcfc4/00170.jpg`, `JPEGImages/00917dcfc4/00171.jpg`, `JPEGImages/00917dcfc4/00172.jpg`, `JPEGImages/00917dcfc4/00173.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `PIL.Image.size` ×540, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `numpy.random.mtrand.RandomState.normal` ×360, `numpy.clip` ×358 … (865 functions)
- `3.92 s` 🔎 draw 6: 16000 calls recorded, 865 different functions
- `4.00 s` ⬅️ DDC called sample(loader, 6) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `JPEGImages/00a23ccf53/00055.jpg`, `JPEGImages/00a23ccf53/00056.jpg`, `JPEGImages/00a23ccf53/00057.jpg`, `JPEGImages/00a23ccf53/00058.jpg`, `JPEGImages/00a23ccf53/00059.jpg`, `JPEGImages/00a23ccf53/00060.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `4.00 s` 🔎 draw 7: 13531 calls recorded, 861 different functions
- `4.08 s` ⬅️ DDC called sample(loader, 7) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `JPEGImages/00ad5016a4/00085.jpg`, `JPEGImages/00ad5016a4/00086.jpg`, `JPEGImages/00ad5016a4/00087.jpg`, `JPEGImages/00ad5016a4/00088.jpg`, `JPEGImages/00ad5016a4/00089.jpg`, `JPEGImages/00ad5016a4/00090.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (862 functions)
- `4.08 s` 🔎 draw 8: 13505 calls recorded, 862 different functions
- `4.16 s` ⬅️ DDC called sample(loader, 8) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00162.jpg`, `JPEGImages/003234408d/00163.jpg`, `JPEGImages/003234408d/00164.jpg`, `JPEGImages/003234408d/00165.jpg`, `JPEGImages/003234408d/00166.jpg`, `JPEGImages/003234408d/00167.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `4.16 s` 🔎 draw 9: 13445 calls recorded, 861 different functions
- `4.24 s` ⬅️ DDC called sample(loader, 9) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00049.jpg`, `JPEGImages/0043f083b5/00050.jpg`, `JPEGImages/0043f083b5/00051.jpg`, `JPEGImages/0043f083b5/00052.jpg`, `JPEGImages/0043f083b5/00053.jpg`, `JPEGImages/0043f083b5/00054.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `4.24 s` 🔎 draw 10: 13445 calls recorded, 861 different functions
- `4.34 s` ⬅️ DDC called sample(loader, 10) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00015.jpg`, `JPEGImages/0044fa5fba/00016.jpg`, `JPEGImages/0044fa5fba/00017.jpg`, `JPEGImages/0044fa5fba/00018.jpg`, `JPEGImages/0044fa5fba/00019.jpg`, `JPEGImages/0044fa5fba/00020.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `PIL.Image.size` ×540, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `numpy.random.mtrand.RandomState.normal` ×369, `numpy.clip` ×358 … (866 functions)
- `4.34 s` 🔎 draw 11: 16001 calls recorded, 866 different functions
- `4.42 s` ⬅️ DDC called sample(loader, 11) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00040.jpg`, `JPEGImages/005a527edd/00041.jpg`, `JPEGImages/005a527edd/00042.jpg`, `JPEGImages/005a527edd/00043.jpg`, `JPEGImages/005a527edd/00044.jpg`, `JPEGImages/005a527edd/00045.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `4.42 s` 🔎 draw 12: 13531 calls recorded, 861 different functions
- `4.65 s` 📝 profile, operators: the calls made by 1 of 309 functions ran in different orders: matplotlib/transforms.py:CompositeGenericTransform.get_affine

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `4.65 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.04 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpy2vlgupq/c/w169_6/GT/clip_000`
- `5.43 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpy2vlgupq/c/w169_6/LQ/clip_000`
- `6.20 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.76 s)
- `6.37 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00077.jpg`, `JPEGImages/003234408d/00078.jpg`, `JPEGImages/003234408d/00079.jpg`, `JPEGImages/003234408d/00080.jpg`, `JPEGImages/003234408d/00081.jpg`, `JPEGImages/003234408d/00082.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `6.67 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpy2vlgupq/c/w169_12/GT/clip_000`
- `6.96 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpy2vlgupq/c/w169_12/LQ/clip_000`
- `7.52 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.56 s)
- `7.65 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00018.jpg`, `JPEGImages/003234408d/00019.jpg`, `JPEGImages/003234408d/00020.jpg`, `JPEGImages/003234408d/00021.jpg`, `JPEGImages/003234408d/00022.jpg`, `JPEGImages/003234408d/00023.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `7.65 s` 🔎 source 480×854, bars every 12/20 px: delivered 240×432, periods measured 6.1/10.0 px → scale across ×0.51, down ×0.50
- `7.78 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00140.jpg`, `JPEGImages/003234408d/00141.jpg`, `JPEGImages/003234408d/00142.jpg`, `JPEGImages/003234408d/00143.jpg`, `JPEGImages/003234408d/00144.jpg`, `JPEGImages/003234408d/00145.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `7.91 s` ⬅️ DDC called sample(loader, 1) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00036.jpg`, `JPEGImages/0043f083b5/00037.jpg`, `JPEGImages/0043f083b5/00038.jpg`, `JPEGImages/0043f083b5/00039.jpg`, `JPEGImages/0043f083b5/00040.jpg`, `JPEGImages/0043f083b5/00041.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `8.04 s` ⬅️ DDC called sample(loader, 2) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00138.jpg`, `JPEGImages/0044fa5fba/00139.jpg`, `JPEGImages/0044fa5fba/00140.jpg`, `JPEGImages/0044fa5fba/00141.jpg`, `JPEGImages/0044fa5fba/00142.jpg`, `JPEGImages/0044fa5fba/00143.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `8.18 s` ⬅️ DDC called sample(loader, 3) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00168.jpg`, `JPEGImages/005a527edd/00169.jpg`, `JPEGImages/005a527edd/00170.jpg`, `JPEGImages/005a527edd/00171.jpg`, `JPEGImages/005a527edd/00172.jpg`, `JPEGImages/005a527edd/00173.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `8.30 s` ⬅️ DDC called sample(loader, 4) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `JPEGImages/0065b171f9/00055.jpg`, `JPEGImages/0065b171f9/00056.jpg`, `JPEGImages/0065b171f9/00057.jpg`, `JPEGImages/0065b171f9/00058.jpg`, `JPEGImages/0065b171f9/00059.jpg`, `JPEGImages/0065b171f9/00060.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `8.43 s` ⬅️ DDC called sample(loader, 5) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `JPEGImages/00917dcfc4/00085.jpg`, `JPEGImages/00917dcfc4/00086.jpg`, `JPEGImages/00917dcfc4/00087.jpg`, `JPEGImages/00917dcfc4/00088.jpg`, `JPEGImages/00917dcfc4/00089.jpg`, `JPEGImages/00917dcfc4/00090.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `8.56 s` ⬅️ DDC called sample(loader, 6) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `JPEGImages/00a23ccf53/00162.jpg`, `JPEGImages/00a23ccf53/00163.jpg`, `JPEGImages/00a23ccf53/00164.jpg`, `JPEGImages/00a23ccf53/00165.jpg`, `JPEGImages/00a23ccf53/00166.jpg`, `JPEGImages/00a23ccf53/00167.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `8.68 s` ⬅️ DDC called sample(loader, 7) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `JPEGImages/00ad5016a4/00049.jpg`, `JPEGImages/00ad5016a4/00050.jpg`, `JPEGImages/00ad5016a4/00051.jpg`, `JPEGImages/00ad5016a4/00052.jpg`, `JPEGImages/00ad5016a4/00053.jpg`, `JPEGImages/00ad5016a4/00054.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `8.98 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpy2vlgupq/c/w43_6/GT/clip_000`
- `9.27 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpy2vlgupq/c/w43_6/LQ/clip_000`
- `9.86 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.58 s)
- `9.99 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.14 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00015.jpg`, `JPEGImages/003234408d/00016.jpg`, `JPEGImages/003234408d/00017.jpg`, `JPEGImages/003234408d/00018.jpg`, `JPEGImages/003234408d/00019.jpg`, `JPEGImages/003234408d/00020.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `10.20 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpy2vlgupq/c/w43_12/GT/clip_000`
- `10.39 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpy2vlgupq/c/w43_12/LQ/clip_000`
- `10.82 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.43 s)
- `10.92 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00040.jpg`, `JPEGImages/003234408d/00041.jpg`, `JPEGImages/003234408d/00042.jpg`, `JPEGImages/003234408d/00043.jpg`, `JPEGImages/003234408d/00044.jpg`, `JPEGImages/003234408d/00045.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `10.93 s` 🔎 source 480×640, bars every 12/20 px: delivered 240×432, periods measured 8.1/10.0 px → scale across ×0.68, down ×0.50
- `11.03 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00166.jpg`, `JPEGImages/003234408d/00167.jpg`, `JPEGImages/003234408d/00168.jpg`, `JPEGImages/003234408d/00169.jpg`, `JPEGImages/003234408d/00170.jpg`, `JPEGImages/003234408d/00171.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `11.14 s` ⬅️ DDC called sample(loader, 1) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00123.jpg`, `JPEGImages/0043f083b5/00124.jpg`, `JPEGImages/0043f083b5/00125.jpg`, `JPEGImages/0043f083b5/00126.jpg`, `JPEGImages/0043f083b5/00127.jpg`, `JPEGImages/0043f083b5/00128.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `11.24 s` ⬅️ DDC called sample(loader, 2) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00085.jpg`, `JPEGImages/0044fa5fba/00086.jpg`, `JPEGImages/0044fa5fba/00087.jpg`, `JPEGImages/0044fa5fba/00088.jpg`, `JPEGImages/0044fa5fba/00089.jpg`, `JPEGImages/0044fa5fba/00090.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `11.35 s` ⬅️ DDC called sample(loader, 3) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00011.jpg`, `JPEGImages/005a527edd/00012.jpg`, `JPEGImages/005a527edd/00013.jpg`, `JPEGImages/005a527edd/00014.jpg`, `JPEGImages/005a527edd/00015.jpg`, `JPEGImages/005a527edd/00016.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `11.46 s` ⬅️ DDC called sample(loader, 4) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/0065b171f9/00012.jpg`, `JPEGImages/0065b171f9/00013.jpg`, `JPEGImages/0065b171f9/00014.jpg`, `JPEGImages/0065b171f9/00015.jpg`, `JPEGImages/0065b171f9/00016.jpg`, `JPEGImages/0065b171f9/00017.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `11.57 s` ⬅️ DDC called sample(loader, 5) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/00917dcfc4/00135.jpg`, `JPEGImages/00917dcfc4/00136.jpg`, `JPEGImages/00917dcfc4/00137.jpg`, `JPEGImages/00917dcfc4/00138.jpg`, `JPEGImages/00917dcfc4/00139.jpg`, `JPEGImages/00917dcfc4/00140.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `11.69 s` ⬅️ DDC called sample(loader, 6) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `JPEGImages/00a23ccf53/00115.jpg`, `JPEGImages/00a23ccf53/00116.jpg`, `JPEGImages/00a23ccf53/00117.jpg`, `JPEGImages/00a23ccf53/00118.jpg`, `JPEGImages/00a23ccf53/00119.jpg`, `JPEGImages/00a23ccf53/00120.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `11.80 s` ⬅️ DDC called sample(loader, 7) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/00ad5016a4/00142.jpg`, `JPEGImages/00ad5016a4/00143.jpg`, `JPEGImages/00ad5016a4/00144.jpg`, `JPEGImages/00ad5016a4/00145.jpg`, `JPEGImages/00ad5016a4/00146.jpg`, `JPEGImages/00ad5016a4/00147.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `12.04 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpy2vlgupq/c/w11_6/GT/clip_000`
- `12.26 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpy2vlgupq/c/w11_6/LQ/clip_000`
- `12.72 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.45 s)
- `12.83 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00074.jpg`, `JPEGImages/003234408d/00075.jpg`, `JPEGImages/003234408d/00076.jpg`, `JPEGImages/003234408d/00077.jpg`, `JPEGImages/003234408d/00078.jpg`, `JPEGImages/003234408d/00079.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `12.99 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpy2vlgupq/c/w11_12/GT/clip_000`
- `13.14 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpy2vlgupq/c/w11_12/LQ/clip_000`
- `13.48 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.34 s)
- `13.57 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.09 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00074.jpg`, `JPEGImages/003234408d/00075.jpg`, `JPEGImages/003234408d/00076.jpg`, `JPEGImages/003234408d/00077.jpg`, `JPEGImages/003234408d/00078.jpg`, `JPEGImages/003234408d/00079.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `13.58 s` 🔎 source 480×480, bars every 12/20 px: delivered 240×432, periods measured 10.8/10.0 px → scale across ×0.90, down ×0.50
- `13.68 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00084.jpg`, `JPEGImages/003234408d/00085.jpg`, `JPEGImages/003234408d/00086.jpg`, `JPEGImages/003234408d/00087.jpg`, `JPEGImages/003234408d/00088.jpg`, `JPEGImages/003234408d/00089.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `13.77 s` ⬅️ DDC called sample(loader, 1) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.09 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00085.jpg`, `JPEGImages/0043f083b5/00086.jpg`, `JPEGImages/0043f083b5/00087.jpg`, `JPEGImages/0043f083b5/00088.jpg`, `JPEGImages/0043f083b5/00089.jpg`, `JPEGImages/0043f083b5/00090.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `13.88 s` ⬅️ DDC called sample(loader, 2) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00132.jpg`, `JPEGImages/0044fa5fba/00133.jpg`, `JPEGImages/0044fa5fba/00134.jpg`, `JPEGImages/0044fa5fba/00135.jpg`, `JPEGImages/0044fa5fba/00136.jpg`, `JPEGImages/0044fa5fba/00137.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `13.98 s` ⬅️ DDC called sample(loader, 3) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00007.jpg`, `JPEGImages/005a527edd/00008.jpg`, `JPEGImages/005a527edd/00009.jpg`, `JPEGImages/005a527edd/00010.jpg`, `JPEGImages/005a527edd/00011.jpg`, `JPEGImages/005a527edd/00012.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `14.08 s` ⬅️ DDC called sample(loader, 4) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/0065b171f9/00038.jpg`, `JPEGImages/0065b171f9/00039.jpg`, `JPEGImages/0065b171f9/00040.jpg`, `JPEGImages/0065b171f9/00041.jpg`, `JPEGImages/0065b171f9/00042.jpg`, `JPEGImages/0065b171f9/00043.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `14.17 s` ⬅️ DDC called sample(loader, 5) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.09 s)
  - your loader opened (served from the fixture): `JPEGImages/00917dcfc4/00051.jpg`, `JPEGImages/00917dcfc4/00052.jpg`, `JPEGImages/00917dcfc4/00053.jpg`, `JPEGImages/00917dcfc4/00054.jpg`, `JPEGImages/00917dcfc4/00055.jpg`, `JPEGImages/00917dcfc4/00056.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `14.27 s` ⬅️ DDC called sample(loader, 6) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/00a23ccf53/00120.jpg`, `JPEGImages/00a23ccf53/00121.jpg`, `JPEGImages/00a23ccf53/00122.jpg`, `JPEGImages/00a23ccf53/00123.jpg`, `JPEGImages/00a23ccf53/00124.jpg`, `JPEGImages/00a23ccf53/00125.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `14.35 s` ⬅️ DDC called sample(loader, 7) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.09 s)
  - your loader opened (served from the fixture): `JPEGImages/00ad5016a4/00129.jpg`, `JPEGImages/00ad5016a4/00130.jpg`, `JPEGImages/00ad5016a4/00131.jpg`, `JPEGImages/00ad5016a4/00132.jpg`, `JPEGImages/00ad5016a4/00133.jpg`, `JPEGImages/00ad5016a4/00134.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `14.66 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpy2vlgupq/c/w34_6/GT/clip_000`
- `14.97 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpy2vlgupq/c/w34_6/LQ/clip_000`
- `15.56 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.59 s)
- `15.69 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00153.jpg`, `JPEGImages/003234408d/00154.jpg`, `JPEGImages/003234408d/00155.jpg`, `JPEGImages/003234408d/00156.jpg`, `JPEGImages/003234408d/00157.jpg`, `JPEGImages/003234408d/00158.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `15.90 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpy2vlgupq/c/w34_12/GT/clip_000`
- `16.10 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpy2vlgupq/c/w34_12/LQ/clip_000`
- `16.53 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.43 s)
- `16.65 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00126.jpg`, `JPEGImages/003234408d/00127.jpg`, `JPEGImages/003234408d/00128.jpg`, `JPEGImages/003234408d/00129.jpg`, `JPEGImages/003234408d/00130.jpg`, `JPEGImages/003234408d/00131.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `16.65 s` 🔎 source 640×480, bars every 12/20 px: delivered 240×432, periods measured 10.8/7.5 px → scale across ×0.90, down ×0.38
- `16.76 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00154.jpg`, `JPEGImages/003234408d/00155.jpg`, `JPEGImages/003234408d/00156.jpg`, `JPEGImages/003234408d/00157.jpg`, `JPEGImages/003234408d/00158.jpg`, `JPEGImages/003234408d/00159.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `16.86 s` ⬅️ DDC called sample(loader, 1) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00161.jpg`, `JPEGImages/0043f083b5/00162.jpg`, `JPEGImages/0043f083b5/00163.jpg`, `JPEGImages/0043f083b5/00164.jpg`, `JPEGImages/0043f083b5/00165.jpg`, `JPEGImages/0043f083b5/00166.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `16.97 s` ⬅️ DDC called sample(loader, 2) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00159.jpg`, `JPEGImages/0044fa5fba/00160.jpg`, `JPEGImages/0044fa5fba/00161.jpg`, `JPEGImages/0044fa5fba/00162.jpg`, `JPEGImages/0044fa5fba/00163.jpg`, `JPEGImages/0044fa5fba/00164.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `17.08 s` ⬅️ DDC called sample(loader, 3) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00010.jpg`, `JPEGImages/005a527edd/00011.jpg`, `JPEGImages/005a527edd/00012.jpg`, `JPEGImages/005a527edd/00013.jpg`, `JPEGImages/005a527edd/00014.jpg`, `JPEGImages/005a527edd/00015.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `17.19 s` ⬅️ DDC called sample(loader, 4) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/0065b171f9/00144.jpg`, `JPEGImages/0065b171f9/00145.jpg`, `JPEGImages/0065b171f9/00146.jpg`, `JPEGImages/0065b171f9/00147.jpg`, `JPEGImages/0065b171f9/00148.jpg`, `JPEGImages/0065b171f9/00149.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `17.30 s` ⬅️ DDC called sample(loader, 5) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/00917dcfc4/00083.jpg`, `JPEGImages/00917dcfc4/00084.jpg`, `JPEGImages/00917dcfc4/00085.jpg`, `JPEGImages/00917dcfc4/00086.jpg`, `JPEGImages/00917dcfc4/00087.jpg`, `JPEGImages/00917dcfc4/00088.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `17.41 s` ⬅️ DDC called sample(loader, 6) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/00a23ccf53/00053.jpg`, `JPEGImages/00a23ccf53/00054.jpg`, `JPEGImages/00a23ccf53/00055.jpg`, `JPEGImages/00a23ccf53/00056.jpg`, `JPEGImages/00a23ccf53/00057.jpg`, `JPEGImages/00a23ccf53/00058.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `17.57 s` ⬅️ DDC called sample(loader, 7) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.15 s)
  - your loader opened (served from the fixture): `JPEGImages/00ad5016a4/00066.jpg`, `JPEGImages/00ad5016a4/00067.jpg`, `JPEGImages/00ad5016a4/00068.jpg`, `JPEGImages/00ad5016a4/00069.jpg`, `JPEGImages/00ad5016a4/00070.jpg`, `JPEGImages/00ad5016a4/00071.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `17.98 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpy2vlgupq/c/w916_6/GT/clip_000`
- `18.38 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpy2vlgupq/c/w916_6/LQ/clip_000`
- `19.12 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.74 s)
- `19.29 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00078.jpg`, `JPEGImages/003234408d/00079.jpg`, `JPEGImages/003234408d/00080.jpg`, `JPEGImages/003234408d/00081.jpg`, `JPEGImages/003234408d/00082.jpg`, `JPEGImages/003234408d/00083.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `19.56 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpy2vlgupq/c/w916_12/GT/clip_000`
- `19.83 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpy2vlgupq/c/w916_12/LQ/clip_000`
- `20.37 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.54 s)
- `20.49 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00153.jpg`, `JPEGImages/003234408d/00154.jpg`, `JPEGImages/003234408d/00155.jpg`, `JPEGImages/003234408d/00156.jpg`, `JPEGImages/003234408d/00157.jpg`, `JPEGImages/003234408d/00158.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `20.73 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpy2vlgupq/c/w916_24/GT/clip_000`
- `20.96 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpy2vlgupq/c/w916_24/LQ/clip_000`
- `21.40 s` ➡️ DDC called build(gt_root=…/w916_24/GT, lq_root=…/w916_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.44 s)
- `21.52 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00161.jpg`, `JPEGImages/003234408d/00162.jpg`, `JPEGImages/003234408d/00163.jpg`, `JPEGImages/003234408d/00164.jpg`, `JPEGImages/003234408d/00165.jpg`, `JPEGImages/003234408d/00166.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `21.52 s` 🔎 source 854×480, bars every 24/40 px: delivered 240×432, periods measured 21.6/11.4 px → scale across ×0.90, down ×0.28
- `21.64 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00047.jpg`, `JPEGImages/003234408d/00048.jpg`, `JPEGImages/003234408d/00049.jpg`, `JPEGImages/003234408d/00050.jpg`, `JPEGImages/003234408d/00051.jpg`, `JPEGImages/003234408d/00052.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `21.75 s` ⬅️ DDC called sample(loader, 1) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00087.jpg`, `JPEGImages/0043f083b5/00088.jpg`, `JPEGImages/0043f083b5/00089.jpg`, `JPEGImages/0043f083b5/00090.jpg`, `JPEGImages/0043f083b5/00091.jpg`, `JPEGImages/0043f083b5/00092.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `21.86 s` ⬅️ DDC called sample(loader, 2) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00076.jpg`, `JPEGImages/0044fa5fba/00077.jpg`, `JPEGImages/0044fa5fba/00078.jpg`, `JPEGImages/0044fa5fba/00079.jpg`, `JPEGImages/0044fa5fba/00080.jpg`, `JPEGImages/0044fa5fba/00081.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `21.96 s` ⬅️ DDC called sample(loader, 3) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00005.jpg`, `JPEGImages/005a527edd/00006.jpg`, `JPEGImages/005a527edd/00007.jpg`, `JPEGImages/005a527edd/00008.jpg`, `JPEGImages/005a527edd/00009.jpg`, `JPEGImages/005a527edd/00010.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `22.08 s` ⬅️ DDC called sample(loader, 4) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/0065b171f9/00050.jpg`, `JPEGImages/0065b171f9/00051.jpg`, `JPEGImages/0065b171f9/00052.jpg`, `JPEGImages/0065b171f9/00053.jpg`, `JPEGImages/0065b171f9/00054.jpg`, `JPEGImages/0065b171f9/00055.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `22.18 s` ⬅️ DDC called sample(loader, 5) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/00917dcfc4/00146.jpg`, `JPEGImages/00917dcfc4/00147.jpg`, `JPEGImages/00917dcfc4/00148.jpg`, `JPEGImages/00917dcfc4/00149.jpg`, `JPEGImages/00917dcfc4/00150.jpg`, `JPEGImages/00917dcfc4/00151.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `22.30 s` ⬅️ DDC called sample(loader, 6) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `JPEGImages/00a23ccf53/00030.jpg`, `JPEGImages/00a23ccf53/00031.jpg`, `JPEGImages/00a23ccf53/00032.jpg`, `JPEGImages/00a23ccf53/00033.jpg`, `JPEGImages/00a23ccf53/00034.jpg`, `JPEGImages/00a23ccf53/00035.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `22.40 s` ⬅️ DDC called sample(loader, 7) → input (16, 3, 240, 432) float32 in [-1, 1]; GT (16, 3, 240, 432) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `JPEGImages/00ad5016a4/00126.jpg`, `JPEGImages/00ad5016a4/00127.jpg`, `JPEGImages/00ad5016a4/00128.jpg`, `JPEGImages/00ad5016a4/00129.jpg`, `JPEGImages/00ad5016a4/00130.jpg`, `JPEGImages/00ad5016a4/00131.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `23.09 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `23.09 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `23.09 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpy2vlgupq/w/GT/clip_000`
- `23.09 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpy2vlgupq/w/LQ/clip_000`
- `23.18 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.09 s)
- `23.23 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 0.9294]; GT (16, 3, 240, 432) float32 in [-1, 0.9294] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00077.jpg`, `JPEGImages/003234408d/00078.jpg`, `JPEGImages/003234408d/00079.jpg`, `JPEGImages/003234408d/00080.jpg`, `JPEGImages/003234408d/00081.jpg`, `JPEGImages/003234408d/00082.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `23.30 s` 🔎 draw 1: DDC read the frame numbers [86, 85, 84, 83, 82, 81, 80, 79, 78, 77, 35, 55, 101, 4, 11, 31] in the delivered frames
- `23.35 s` ⬅️ DDC called sample(loader, 1) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00018.jpg`, `JPEGImages/0043f083b5/00019.jpg`, `JPEGImages/0043f083b5/00020.jpg`, `JPEGImages/0043f083b5/00021.jpg`, `JPEGImages/0043f083b5/00022.jpg`, `JPEGImages/0043f083b5/00023.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `23.41 s` 🔎 draw 2: DDC read the frame numbers [27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 35, 94, 100, 121, 2, 25] in the delivered frames
- `23.46 s` ⬅️ DDC called sample(loader, 2) → input (16, 3, 240, 432) float32 in [-1, 0.9294]; GT (16, 3, 240, 432) float32 in [-1, 0.9294] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00140.jpg`, `JPEGImages/0044fa5fba/00141.jpg`, `JPEGImages/0044fa5fba/00142.jpg`, `JPEGImages/0044fa5fba/00143.jpg`, `JPEGImages/0044fa5fba/00144.jpg`, `JPEGImages/0044fa5fba/00145.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `23.53 s` 🔎 draw 3: DDC read the frame numbers [21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 0, 3, 23, 102, 38, 42] in the delivered frames
- `23.58 s` ⬅️ DDC called sample(loader, 3) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00036.jpg`, `JPEGImages/005a527edd/00037.jpg`, `JPEGImages/005a527edd/00038.jpg`, `JPEGImages/005a527edd/00039.jpg`, `JPEGImages/005a527edd/00040.jpg`, `JPEGImages/005a527edd/00041.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `23.64 s` 🔎 draw 4: DDC read the frame numbers [36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 20, 23, 91, 124, 12, 21] in the delivered frames
- `23.69 s` ⬅️ DDC called sample(loader, 4) → input (16, 3, 240, 432) float32 in [-1, 0.9373]; GT (16, 3, 240, 432) float32 in [-1, 0.9373] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0065b171f9/00138.jpg`, `JPEGImages/0065b171f9/00139.jpg`, `JPEGImages/0065b171f9/00140.jpg`, `JPEGImages/0065b171f9/00141.jpg`, `JPEGImages/0065b171f9/00142.jpg`, `JPEGImages/0065b171f9/00143.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `23.76 s` 🔎 draw 5: DDC read the frame numbers [19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 52, 73, 113, 22, 32, 36] in the delivered frames
- `23.81 s` ⬅️ DDC called sample(loader, 5) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/00917dcfc4/00168.jpg`, `JPEGImages/00917dcfc4/00169.jpg`, `JPEGImages/00917dcfc4/00170.jpg`, `JPEGImages/00917dcfc4/00171.jpg`, `JPEGImages/00917dcfc4/00172.jpg`, `JPEGImages/00917dcfc4/00173.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `23.87 s` 🔎 draw 6: DDC read the frame numbers [40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 17, 22, 33, 38, 66, 121] in the delivered frames
- `23.91 s` ⬅️ DDC called sample(loader, 6) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.04 s)
  - your loader opened (served from the fixture): `JPEGImages/00a23ccf53/00055.jpg`, `JPEGImages/00a23ccf53/00056.jpg`, `JPEGImages/00a23ccf53/00057.jpg`, `JPEGImages/00a23ccf53/00058.jpg`, `JPEGImages/00a23ccf53/00059.jpg`, `JPEGImages/00a23ccf53/00060.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `23.98 s` 🔎 draw 7: DDC read the frame numbers [55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 80, 117, 125, 8, 30, 32] in the delivered frames
- `24.02 s` ⬅️ DDC called sample(loader, 7) → input (16, 3, 240, 432) float32 in [-1, 0.9294]; GT (16, 3, 240, 432) float32 in [-1, 0.9294] (0.04 s)
  - your loader opened (served from the fixture): `JPEGImages/00ad5016a4/00085.jpg`, `JPEGImages/00ad5016a4/00086.jpg`, `JPEGImages/00ad5016a4/00087.jpg`, `JPEGImages/00ad5016a4/00088.jpg`, `JPEGImages/00ad5016a4/00089.jpg`, `JPEGImages/00ad5016a4/00090.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.09 s` 🔎 draw 8: DDC read the frame numbers [94, 93, 92, 91, 90, 89, 88, 87, 86, 85, 4, 29, 48, 56, 62, 69] in the delivered frames
- `24.09 s` 📝 profile, window: 16 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `24.09 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `24.09 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpy2vlgupq/i/GT/clip_000`
- `24.11 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpy2vlgupq/i/LQ/clip_000`
- `24.21 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → TrainDataset with 8 item(s) (0.11 s)
- `24.26 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00077.jpg`, `JPEGImages/003234408d/00078.jpg`, `JPEGImages/003234408d/00079.jpg`, `JPEGImages/003234408d/00080.jpg`, `JPEGImages/003234408d/00081.jpg`, `JPEGImages/003234408d/00082.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.27 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `24.33 s` ⬅️ DDC called sample(loader, 1) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00018.jpg`, `JPEGImages/0043f083b5/00019.jpg`, `JPEGImages/0043f083b5/00020.jpg`, `JPEGImages/0043f083b5/00021.jpg`, `JPEGImages/0043f083b5/00022.jpg`, `JPEGImages/0043f083b5/00023.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.34 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `24.39 s` ⬅️ DDC called sample(loader, 2) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00140.jpg`, `JPEGImages/0044fa5fba/00141.jpg`, `JPEGImages/0044fa5fba/00142.jpg`, `JPEGImages/0044fa5fba/00143.jpg`, `JPEGImages/0044fa5fba/00144.jpg`, `JPEGImages/0044fa5fba/00145.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.41 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `24.46 s` ⬅️ DDC called sample(loader, 3) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00036.jpg`, `JPEGImages/005a527edd/00037.jpg`, `JPEGImages/005a527edd/00038.jpg`, `JPEGImages/005a527edd/00039.jpg`, `JPEGImages/005a527edd/00040.jpg`, `JPEGImages/005a527edd/00041.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.47 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `24.52 s` ⬅️ DDC called sample(loader, 4) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0065b171f9/00138.jpg`, `JPEGImages/0065b171f9/00139.jpg`, `JPEGImages/0065b171f9/00140.jpg`, `JPEGImages/0065b171f9/00141.jpg`, `JPEGImages/0065b171f9/00142.jpg`, `JPEGImages/0065b171f9/00143.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.54 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `24.59 s` ⬅️ DDC called sample(loader, 5) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/00917dcfc4/00168.jpg`, `JPEGImages/00917dcfc4/00169.jpg`, `JPEGImages/00917dcfc4/00170.jpg`, `JPEGImages/00917dcfc4/00171.jpg`, `JPEGImages/00917dcfc4/00172.jpg`, `JPEGImages/00917dcfc4/00173.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.60 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `24.64 s` ⬅️ DDC called sample(loader, 6) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.04 s)
  - your loader opened (served from the fixture): `JPEGImages/00a23ccf53/00055.jpg`, `JPEGImages/00a23ccf53/00056.jpg`, `JPEGImages/00a23ccf53/00057.jpg`, `JPEGImages/00a23ccf53/00058.jpg`, `JPEGImages/00a23ccf53/00059.jpg`, `JPEGImages/00a23ccf53/00060.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.65 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `24.70 s` ⬅️ DDC called sample(loader, 7) → input (16, 3, 240, 432) float32 in [0, 0.0039]; GT (16, 3, 240, 432) float32 in [0.0039, 0.0039] (0.04 s)
  - your loader opened (served from the fixture): `JPEGImages/00ad5016a4/00085.jpg`, `JPEGImages/00ad5016a4/00086.jpg`, `JPEGImages/00ad5016a4/00087.jpg`, `JPEGImages/00ad5016a4/00088.jpg`, `JPEGImages/00ad5016a4/00089.jpg`, `JPEGImages/00ad5016a4/00090.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.71 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `24.71 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `24.71 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpy2vlgupq/r/GT/clip_000`
- `24.72 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpy2vlgupq/r/LQ/clip_000`
- `24.72 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `24.80 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.09 s)
- `24.85 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 0.9294]; GT (16, 3, 240, 432) float32 in [-1, 0.9294] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00077.jpg`, `JPEGImages/003234408d/00078.jpg`, `JPEGImages/003234408d/00079.jpg`, `JPEGImages/003234408d/00080.jpg`, `JPEGImages/003234408d/00081.jpg`, `JPEGImages/003234408d/00082.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.92 s` ⬅️ DDC called sample(loader, 1) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00018.jpg`, `JPEGImages/0043f083b5/00019.jpg`, `JPEGImages/0043f083b5/00020.jpg`, `JPEGImages/0043f083b5/00021.jpg`, `JPEGImages/0043f083b5/00022.jpg`, `JPEGImages/0043f083b5/00023.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `24.99 s` ⬅️ DDC called sample(loader, 2) → input (16, 3, 240, 432) float32 in [-1, 0.9294]; GT (16, 3, 240, 432) float32 in [-1, 0.9294] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00140.jpg`, `JPEGImages/0044fa5fba/00141.jpg`, `JPEGImages/0044fa5fba/00142.jpg`, `JPEGImages/0044fa5fba/00143.jpg`, `JPEGImages/0044fa5fba/00144.jpg`, `JPEGImages/0044fa5fba/00145.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.06 s` ⬅️ DDC called sample(loader, 3) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00036.jpg`, `JPEGImages/005a527edd/00037.jpg`, `JPEGImages/005a527edd/00038.jpg`, `JPEGImages/005a527edd/00039.jpg`, `JPEGImages/005a527edd/00040.jpg`, `JPEGImages/005a527edd/00041.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.13 s` ⬅️ DDC called sample(loader, 4) → input (16, 3, 240, 432) float32 in [-1, 0.9373]; GT (16, 3, 240, 432) float32 in [-1, 0.9373] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0065b171f9/00138.jpg`, `JPEGImages/0065b171f9/00139.jpg`, `JPEGImages/0065b171f9/00140.jpg`, `JPEGImages/0065b171f9/00141.jpg`, `JPEGImages/0065b171f9/00142.jpg`, `JPEGImages/0065b171f9/00143.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.20 s` ⬅️ DDC called sample(loader, 5) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/00917dcfc4/00168.jpg`, `JPEGImages/00917dcfc4/00169.jpg`, `JPEGImages/00917dcfc4/00170.jpg`, `JPEGImages/00917dcfc4/00171.jpg`, `JPEGImages/00917dcfc4/00172.jpg`, `JPEGImages/00917dcfc4/00173.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.25 s` ⬅️ DDC called sample(loader, 6) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.04 s)
  - your loader opened (served from the fixture): `JPEGImages/00a23ccf53/00055.jpg`, `JPEGImages/00a23ccf53/00056.jpg`, `JPEGImages/00a23ccf53/00057.jpg`, `JPEGImages/00a23ccf53/00058.jpg`, `JPEGImages/00a23ccf53/00059.jpg`, `JPEGImages/00a23ccf53/00060.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.31 s` ⬅️ DDC called sample(loader, 7) → input (16, 3, 240, 432) float32 in [-1, 0.9294]; GT (16, 3, 240, 432) float32 in [-1, 0.9294] (0.04 s)
  - your loader opened (served from the fixture): `JPEGImages/00ad5016a4/00085.jpg`, `JPEGImages/00ad5016a4/00086.jpg`, `JPEGImages/00ad5016a4/00087.jpg`, `JPEGImages/00ad5016a4/00088.jpg`, `JPEGImages/00ad5016a4/00089.jpg`, `JPEGImages/00ad5016a4/00090.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.33 s` 🔎 run 1: fingerprint of the 8 items delivered: 37211cbf21a34f0f
- `25.33 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `25.42 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 8 item(s) (0.09 s)
- `25.47 s` ⬅️ DDC called sample(loader, 0) → input (16, 3, 240, 432) float32 in [-1, 0.9294]; GT (16, 3, 240, 432) float32 in [-1, 0.9294] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/003234408d/00077.jpg`, `JPEGImages/003234408d/00078.jpg`, `JPEGImages/003234408d/00079.jpg`, `JPEGImages/003234408d/00080.jpg`, `JPEGImages/003234408d/00081.jpg`, `JPEGImages/003234408d/00082.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.54 s` ⬅️ DDC called sample(loader, 1) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0043f083b5/00018.jpg`, `JPEGImages/0043f083b5/00019.jpg`, `JPEGImages/0043f083b5/00020.jpg`, `JPEGImages/0043f083b5/00021.jpg`, `JPEGImages/0043f083b5/00022.jpg`, `JPEGImages/0043f083b5/00023.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.61 s` ⬅️ DDC called sample(loader, 2) → input (16, 3, 240, 432) float32 in [-1, 0.9294]; GT (16, 3, 240, 432) float32 in [-1, 0.9294] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0044fa5fba/00140.jpg`, `JPEGImages/0044fa5fba/00141.jpg`, `JPEGImages/0044fa5fba/00142.jpg`, `JPEGImages/0044fa5fba/00143.jpg`, `JPEGImages/0044fa5fba/00144.jpg`, `JPEGImages/0044fa5fba/00145.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.68 s` ⬅️ DDC called sample(loader, 3) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/005a527edd/00036.jpg`, `JPEGImages/005a527edd/00037.jpg`, `JPEGImages/005a527edd/00038.jpg`, `JPEGImages/005a527edd/00039.jpg`, `JPEGImages/005a527edd/00040.jpg`, `JPEGImages/005a527edd/00041.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.74 s` ⬅️ DDC called sample(loader, 4) → input (16, 3, 240, 432) float32 in [-1, 0.9373]; GT (16, 3, 240, 432) float32 in [-1, 0.9373] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/0065b171f9/00138.jpg`, `JPEGImages/0065b171f9/00139.jpg`, `JPEGImages/0065b171f9/00140.jpg`, `JPEGImages/0065b171f9/00141.jpg`, `JPEGImages/0065b171f9/00142.jpg`, `JPEGImages/0065b171f9/00143.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.81 s` ⬅️ DDC called sample(loader, 5) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.05 s)
  - your loader opened (served from the fixture): `JPEGImages/00917dcfc4/00168.jpg`, `JPEGImages/00917dcfc4/00169.jpg`, `JPEGImages/00917dcfc4/00170.jpg`, `JPEGImages/00917dcfc4/00171.jpg`, `JPEGImages/00917dcfc4/00172.jpg`, `JPEGImages/00917dcfc4/00173.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.87 s` ⬅️ DDC called sample(loader, 6) → input (16, 3, 240, 432) float32 in [-1, 0.9451]; GT (16, 3, 240, 432) float32 in [-1, 0.9451] (0.04 s)
  - your loader opened (served from the fixture): `JPEGImages/00a23ccf53/00055.jpg`, `JPEGImages/00a23ccf53/00056.jpg`, `JPEGImages/00a23ccf53/00057.jpg`, `JPEGImages/00a23ccf53/00058.jpg`, `JPEGImages/00a23ccf53/00059.jpg`, `JPEGImages/00a23ccf53/00060.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.93 s` ⬅️ DDC called sample(loader, 7) → input (16, 3, 240, 432) float32 in [-1, 0.9294]; GT (16, 3, 240, 432) float32 in [-1, 0.9294] (0.04 s)
  - your loader opened (served from the fixture): `JPEGImages/00ad5016a4/00085.jpg`, `JPEGImages/00ad5016a4/00086.jpg`, `JPEGImages/00ad5016a4/00087.jpg`, `JPEGImages/00ad5016a4/00088.jpg`, `JPEGImages/00ad5016a4/00089.jpg`, `JPEGImages/00ad5016a4/00090.jpg` … (16 files)
  - operations recorded: `matplotlib/__init__.py:RcParams.__getitem__` ×903, `matplotlib/__init__.py:RcParams._get` ×903, `matplotlib/_api/__init__.py:check_in_list` ×505, `matplotlib/artist.py:Line2D.stale` ×476, `matplotlib/artist.py:Text.stale` ×443, `matplotlib/cbook.py:_setattr_cm` ×304, `matplotlib/cbook.py:CallbackRegistry.process` ×240, `contextlib.helper` ×152 … (861 functions)
- `25.95 s` 🔎 run 2: fingerprint of the 8 items delivered: 37211cbf21a34f0f
- `25.95 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. .


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `51.60 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.


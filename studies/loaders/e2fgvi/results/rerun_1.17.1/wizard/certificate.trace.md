# What DDC did, step by step: TrainDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zE2FGVI --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/e2fgvi/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/e2fgvi/results/rerun_1.17.1/wizard --follow-config -- python train.py -c configs/train_e2fgvi.json`, from `/path/to/zE2FGVI`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 47.4 s: DDC wrote 32 fixture(s), called your loader's `build` 17 time(s) and `sample` 96 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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

DDC runs `train.py -c configs/train_e2fgvi.json` in /path/to/zE2FGVI and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.36 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.36 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zE2FGVI/datasets/youtube-vos/JPEGImages (gt)
- `1.13 s` 📝 the project created its training DataLoader: dataset TrainDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.31 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.66 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpchxbb0q6/s/GT/clip_000`
- `2.02 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpchxbb0q6/s/LQ/clip_000`
- `2.64 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.62 s)
- `3.08 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.44 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
- `3.08 s` 🔎 input: one frame [240, 432, 3], 8 frame(s), values from -1.0 to 1.0, 3 channel(s)
- `3.08 s` 🔎 GT: one frame [240, 432, 3], 8 frame(s), values from -1.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `3.09 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.09 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpchxbb0q6/o/GT/clip_000`
- `3.10 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpchxbb0q6/o/LQ/clip_000`
- `3.16 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.06 s)
- `3.23 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.07 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (58 functions)
- `3.23 s` 🔎 draw 1: 692 calls recorded, 58 different functions
- `3.29 s` ⬅️ DDC called sample(loader, 1) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.06 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid1.zip`
  - operations recorded: `PIL.Image.convert` ×9, `posixpath.join` ×8, `core/utils.py:imread` ×8, `core/utils.py:build_file_dict` ×8, `zipfile.namelist` ×8, `zipfile.read` ×8, `PIL.Image.open` ×8, `PIL.Image.resize` ×8 … (54 functions)
- `3.29 s` 🔎 draw 2: 146 calls recorded, 54 different functions
- `3.35 s` ⬅️ DDC called sample(loader, 2) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×81, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `3.35 s` 🔎 draw 3: 710 calls recorded, 59 different functions
- `3.40 s` ⬅️ DDC called sample(loader, 3) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `PIL.Image.convert` ×9, `posixpath.join` ×8, `core/utils.py:imread` ×8, `core/utils.py:build_file_dict` ×8, `zipfile.namelist` ×8, `zipfile.read` ×8, `PIL.Image.open` ×8, `PIL.Image.resize` ×8 … (54 functions)
- `3.40 s` 🔎 draw 4: 146 calls recorded, 54 different functions
- `3.46 s` ⬅️ DDC called sample(loader, 4) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `PIL.Image.convert` ×9, `posixpath.join` ×8, `core/utils.py:imread` ×8, `core/utils.py:build_file_dict` ×8, `zipfile.namelist` ×8, `zipfile.read` ×8, `PIL.Image.open` ×8, `PIL.Image.resize` ×8 … (54 functions)
- `3.46 s` 🔎 draw 5: 146 calls recorded, 54 different functions
- `3.51 s` ⬅️ DDC called sample(loader, 5) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `PIL.Image.convert` ×9, `posixpath.join` ×8, `core/utils.py:imread` ×8, `core/utils.py:build_file_dict` ×8, `zipfile.namelist` ×8, `zipfile.read` ×8, `PIL.Image.open` ×8, `PIL.Image.resize` ×8 … (55 functions)
- `3.51 s` 🔎 draw 6: 155 calls recorded, 55 different functions
- `3.56 s` ⬅️ DDC called sample(loader, 6) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×79, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `3.56 s` 🔎 draw 7: 704 calls recorded, 59 different functions
- `3.62 s` ⬅️ DDC called sample(loader, 7) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `PIL.Image.convert` ×9, `posixpath.join` ×8, `core/utils.py:imread` ×8, `core/utils.py:build_file_dict` ×8, `zipfile.namelist` ×8, `zipfile.read` ×8, `PIL.Image.open` ×8, `PIL.Image.resize` ×8 … (54 functions)
- `3.62 s` 🔎 draw 8: 146 calls recorded, 54 different functions
- `3.67 s` ⬅️ DDC called sample(loader, 8) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `PIL.Image.convert` ×9, `posixpath.join` ×8, `core/utils.py:imread` ×8, `core/utils.py:build_file_dict` ×8, `zipfile.namelist` ×8, `zipfile.read` ×8, `PIL.Image.open` ×8, `PIL.Image.resize` ×8 … (55 functions)
- `3.67 s` 🔎 draw 9: 155 calls recorded, 55 different functions
- `3.72 s` ⬅️ DDC called sample(loader, 9) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `PIL.Image.convert` ×9, `posixpath.join` ×8, `core/utils.py:imread` ×8, `core/utils.py:build_file_dict` ×8, `zipfile.namelist` ×8, `zipfile.read` ×8, `PIL.Image.open` ×8, `PIL.Image.resize` ×8 … (54 functions)
- `3.72 s` 🔎 draw 10: 146 calls recorded, 54 different functions
- `3.77 s` ⬅️ DDC called sample(loader, 10) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `PIL.Image.convert` ×9, `posixpath.join` ×8, `core/utils.py:imread` ×8, `core/utils.py:build_file_dict` ×8, `zipfile.namelist` ×8, `zipfile.read` ×8, `PIL.Image.open` ×8, `PIL.Image.resize` ×8 … (54 functions)
- `3.77 s` 🔎 draw 11: 146 calls recorded, 54 different functions
- `3.83 s` ⬅️ DDC called sample(loader, 11) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `3.83 s` 🔎 draw 12: 701 calls recorded, 59 different functions
- `3.83 s` 📝 profile, operators: each of 10 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `3.83 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.23 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpchxbb0q6/c/w169_6/GT/clip_000`
- `4.62 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpchxbb0q6/c/w169_6/LQ/clip_000`
- `5.33 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.72 s)
- `5.80 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.47 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `6.09 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpchxbb0q6/c/w169_12/GT/clip_000`
- `6.39 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpchxbb0q6/c/w169_12/LQ/clip_000`
- `6.91 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.52 s)
- `7.23 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.32 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `7.23 s` 🔎 source 480×854, bars every 12/20 px: delivered 240×432, periods measured 6.1/10.0 px → scale across ×0.51, down ×0.50
- `7.29 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `7.62 s` ⬅️ DDC called sample(loader, 1) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.32 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid1.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `7.67 s` ⬅️ DDC called sample(loader, 2) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `7.73 s` ⬅️ DDC called sample(loader, 3) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `7.79 s` ⬅️ DDC called sample(loader, 4) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `7.85 s` ⬅️ DDC called sample(loader, 5) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `7.90 s` ⬅️ DDC called sample(loader, 6) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `7.96 s` ⬅️ DDC called sample(loader, 7) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `8.26 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpchxbb0q6/c/w43_6/GT/clip_000`
- `8.56 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpchxbb0q6/c/w43_6/LQ/clip_000`
- `9.10 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.54 s)
- `9.46 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.35 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `9.66 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpchxbb0q6/c/w43_12/GT/clip_000`
- `9.86 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpchxbb0q6/c/w43_12/LQ/clip_000`
- `10.25 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.39 s)
- `10.50 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `10.50 s` 🔎 source 480×640, bars every 12/20 px: delivered 240×432, periods measured 8.1/10.0 px → scale across ×0.68, down ×0.50
- `10.55 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `10.80 s` ⬅️ DDC called sample(loader, 1) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid1.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `10.86 s` ⬅️ DDC called sample(loader, 2) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `10.91 s` ⬅️ DDC called sample(loader, 3) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `10.96 s` ⬅️ DDC called sample(loader, 4) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `11.01 s` ⬅️ DDC called sample(loader, 5) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `11.06 s` ⬅️ DDC called sample(loader, 6) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `11.12 s` ⬅️ DDC called sample(loader, 7) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `11.35 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpchxbb0q6/c/w11_6/GT/clip_000`
- `11.58 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpchxbb0q6/c/w11_6/LQ/clip_000`
- `11.99 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.41 s)
- `12.28 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.28 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `12.43 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpchxbb0q6/c/w11_12/GT/clip_000`
- `12.58 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpchxbb0q6/c/w11_12/LQ/clip_000`
- `12.88 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.30 s)
- `13.08 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.20 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `13.08 s` 🔎 source 480×480, bars every 12/20 px: delivered 240×432, periods measured 10.8/10.0 px → scale across ×0.90, down ×0.50
- `13.12 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `13.32 s` ⬅️ DDC called sample(loader, 1) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.20 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid1.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `13.36 s` ⬅️ DDC called sample(loader, 2) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.04 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `13.41 s` ⬅️ DDC called sample(loader, 3) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `13.46 s` ⬅️ DDC called sample(loader, 4) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.04 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `13.50 s` ⬅️ DDC called sample(loader, 5) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.04 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `13.55 s` ⬅️ DDC called sample(loader, 6) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `13.59 s` ⬅️ DDC called sample(loader, 7) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `13.91 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpchxbb0q6/c/w34_6/GT/clip_000`
- `14.21 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpchxbb0q6/c/w34_6/LQ/clip_000`
- `14.75 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.54 s)
- `15.12 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.37 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `15.33 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpchxbb0q6/c/w34_12/GT/clip_000`
- `15.52 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpchxbb0q6/c/w34_12/LQ/clip_000`
- `15.91 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.39 s)
- `16.17 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.26 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `16.17 s` 🔎 source 640×480, bars every 12/20 px: delivered 240×432, periods measured 10.8/7.5 px → scale across ×0.90, down ×0.37
- `16.22 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `16.48 s` ⬅️ DDC called sample(loader, 1) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.26 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid1.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `16.53 s` ⬅️ DDC called sample(loader, 2) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `16.58 s` ⬅️ DDC called sample(loader, 3) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `16.64 s` ⬅️ DDC called sample(loader, 4) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `16.69 s` ⬅️ DDC called sample(loader, 5) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `16.74 s` ⬅️ DDC called sample(loader, 6) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `16.79 s` ⬅️ DDC called sample(loader, 7) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.05 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `17.21 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpchxbb0q6/c/w916_6/GT/clip_000`
- `17.62 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpchxbb0q6/c/w916_6/LQ/clip_000`
- `18.34 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.72 s)
- `18.82 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.48 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `19.09 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpchxbb0q6/c/w916_12/GT/clip_000`
- `19.36 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpchxbb0q6/c/w916_12/LQ/clip_000`
- `19.86 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.50 s)
- `20.19 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.33 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `20.40 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpchxbb0q6/c/w916_24/GT/clip_000`
- `20.61 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpchxbb0q6/c/w916_24/LQ/clip_000`
- `21.02 s` ➡️ DDC called build(gt_root=…/w916_24/GT, lq_root=…/w916_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.41 s)
- `21.27 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `21.28 s` 🔎 source 854×480, bars every 24/40 px: delivered 240×432, periods measured 21.6/11.4 px → scale across ×0.90, down ×0.28
- `21.33 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `21.59 s` ⬅️ DDC called sample(loader, 1) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.26 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid1.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `21.65 s` ⬅️ DDC called sample(loader, 2) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `21.70 s` ⬅️ DDC called sample(loader, 3) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `21.76 s` ⬅️ DDC called sample(loader, 4) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `21.82 s` ⬅️ DDC called sample(loader, 5) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `21.88 s` ⬅️ DDC called sample(loader, 6) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `21.94 s` ⬅️ DDC called sample(loader, 7) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.28 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `22.28 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `22.29 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpchxbb0q6/w/GT/clip_000`
- `22.29 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpchxbb0q6/w/LQ/clip_000`
- `22.34 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.05 s)
- `22.37 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.41 s` 🔎 draw 1: DDC read the frame numbers [19, 20, 21, 22, 23, 13, 27, 35] in the delivered frames
- `22.44 s` ⬅️ DDC called sample(loader, 1) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid1.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.47 s` 🔎 draw 2: DDC read the frame numbers [9, 10, 11, 12, 13, 4, 6, 24] in the delivered frames
- `22.50 s` ⬅️ DDC called sample(loader, 2) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.53 s` 🔎 draw 3: DDC read the frame numbers [13, 14, 15, 16, 17, 33, 35, 38] in the delivered frames
- `22.56 s` ⬅️ DDC called sample(loader, 3) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.02 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.59 s` 🔎 draw 4: DDC read the frame numbers [31, 32, 33, 34, 35, 15, 20, 21] in the delivered frames
- `22.61 s` ⬅️ DDC called sample(loader, 4) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.02 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.65 s` 🔎 draw 5: DDC read the frame numbers [28, 29, 30, 31, 32, 5, 20, 37] in the delivered frames
- `22.67 s` ⬅️ DDC called sample(loader, 5) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.71 s` 🔎 draw 6: DDC read the frame numbers [34, 35, 36, 37, 38, 13, 18, 28] in the delivered frames
- `22.73 s` ⬅️ DDC called sample(loader, 6) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.77 s` 🔎 draw 7: DDC read the frame numbers [11, 12, 13, 14, 15, 2, 21, 35] in the delivered frames
- `22.79 s` ⬅️ DDC called sample(loader, 7) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.02 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.83 s` 🔎 draw 8: DDC read the frame numbers [33, 34, 35, 36, 37, 15, 17, 38] in the delivered frames
- `22.83 s` 📝 profile, window: 8 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `22.83 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `22.83 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpchxbb0q6/i/GT/clip_000`
- `22.85 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpchxbb0q6/i/LQ/clip_000`
- `22.91 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → TrainDataset with 2 item(s) (0.07 s)
- `22.95 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.04 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.95 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `22.98 s` ⬅️ DDC called sample(loader, 1) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.03 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid1.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `22.99 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `23.02 s` ⬅️ DDC called sample(loader, 2) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.02 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `23.05 s` ⬅️ DDC called sample(loader, 3) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.05 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `23.08 s` ⬅️ DDC called sample(loader, 4) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.09 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `23.11 s` ⬅️ DDC called sample(loader, 5) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.12 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `23.15 s` ⬅️ DDC called sample(loader, 6) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.15 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `23.18 s` ⬅️ DDC called sample(loader, 7) → input (8, 3, 240, 432) float32 in [0, 0.0039]; GT (8, 3, 240, 432) float32 in [0.0039, 0.0039] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.18 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `23.18 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `23.19 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpchxbb0q6/r/GT/clip_000`
- `23.19 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpchxbb0q6/r/LQ/clip_000`
- `23.19 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `23.24 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.05 s)
- `23.27 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.31 s` ⬅️ DDC called sample(loader, 1) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid1.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.34 s` ⬅️ DDC called sample(loader, 2) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.38 s` ⬅️ DDC called sample(loader, 3) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.02 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.41 s` ⬅️ DDC called sample(loader, 4) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.02 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.45 s` ⬅️ DDC called sample(loader, 5) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.48 s` ⬅️ DDC called sample(loader, 6) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.52 s` ⬅️ DDC called sample(loader, 7) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.02 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.52 s` 🔎 run 1: fingerprint of the 8 items delivered: d322b1123273e9ba
- `23.53 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `23.58 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 2 item(s) (0.05 s)
- `23.61 s` ⬅️ DDC called sample(loader, 0) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid0.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.64 s` ⬅️ DDC called sample(loader, 1) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `youtube-vos/JPEGImages/vid1.zip`
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.68 s` ⬅️ DDC called sample(loader, 2) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.75 s` ⬅️ DDC called sample(loader, 3) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.06 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.78 s` ⬅️ DDC called sample(loader, 4) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.02 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.82 s` ⬅️ DDC called sample(loader, 5) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.85 s` ⬅️ DDC called sample(loader, 6) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.03 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.89 s` ⬅️ DDC called sample(loader, 7) → input (8, 3, 240, 432) float32 in [-1, 1]; GT (8, 3, 240, 432) float32 in [-1, 1] (0.02 s)
  - operations recorded: `PIL.Image.size` ×120, `numpy.random.mtrand.RandomState.normal` ×78, `numpy.core.overrides.clip` ×78, `PIL.Image.convert` ×48, `numpy.ndarray.astype` ×41, `PIL.Image.fromarray` ×41, `numpy.zeros` ×40, `PIL.Image.paste` ×40 … (59 functions)
- `23.90 s` 🔎 run 2: fingerprint of the 8 items delivered: d322b1123273e9ba
- `23.90 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. .


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `47.74 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.


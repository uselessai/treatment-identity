# What DDC did, step by step: BasicFramesDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zmmagic --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/mmagic/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/mmagic/results/rerun_1.17.1/wizard --follow-config -- python tools/train.py configs/basicvsr/basicvsr_2xb4_reds4.py`, from `/path/to/zmmagic`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 96.5 s: DDC wrote 30 fixture(s), called your loader's `build` 17 time(s) and `sample` 95 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 3 | [Profile · operations](#step-3) | 2 | 2 | 12 |  |
| 4 | [Profile · content scale](#step-4) | 20 | 10 | 50 |  |
| 5 | [Profile · frame window](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:scale`, ✅ PASS `requirement:patch`, ✅ PASS `follows:scale`, ✅ PASS `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `tools/train.py configs/basicvsr/basicvsr_2xb4_reds4.py` in /path/to/zmmagic and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.57 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.57 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zmmagic/data/REDS/train_sharp_bicubic/X4 (lq), /path/to/zmmagic/data/REDS/train_sharp (gt)
- `10.11 s` 📝 the project created its training DataLoader: dataset BasicFramesDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `10.12 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.47 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpgid8uf93/s/GT/clip_000`
- `10.82 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpgid8uf93/s/LQ/clip_000`
- `11.56 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.74 s)
- `11.66 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [151, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.10 s)
  - your loader opened (served from the fixture): `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png`, `X4/000/00000047.png`, `X4/000/00000048.png`, `X4/000/00000049.png` … (30 files)
- `11.66 s` 🔎 input: one frame [64, 64, 3], 15 frame(s), values from 151.0 to 255.0, 3 channel(s)
- `11.66 s` 🔎 GT: one frame [256, 256, 3], 15 frame(s), values from 0.0 to 255.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `11.66 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `11.67 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpgid8uf93/o/GT/clip_000`
- `11.68 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpgid8uf93/o/LQ/clip_000`
- `11.85 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.17 s)
- `12.04 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.18 s)
- `12.06 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.22 s)
  - your loader opened (served from the fixture): `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png`, `X4/000/00000047.png`, `X4/000/00000048.png`, `X4/000/00000049.png` … (60 files)
  - operations recorded: `posixpath.join` ×60, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×60, `mmengine.fileio.backends.local_backend.get` ×60, `mmcv.imfrombytes` ×60, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×60, `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `mmagic/utils/img_utils.py:image_to_tensor` ×30, `numpy.ascontiguousarray` ×30 … (36 functions)
- `12.06 s` 🔎 draw 1: 540 calls recorded, 36 different functions
- `12.09 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.03 s)
  - your loader opened (served from the fixture): `X4/001/00000009.png`, `X4/001/00000010.png`, `X4/001/00000011.png`, `X4/001/00000012.png`, `X4/001/00000013.png`, `X4/001/00000014.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `numpy.ndarray.transpose` ×30 … (39 functions)
- `12.09 s` 🔎 draw 2: 438 calls recorded, 39 different functions
- `12.12 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.02 s)
  - your loader opened (served from the fixture): `X4/000/00000012.png`, `X4/000/00000013.png`, `X4/000/00000014.png`, `X4/000/00000015.png`, `X4/000/00000016.png`, `X4/000/00000017.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `12.12 s` 🔎 draw 3: 406 calls recorded, 37 different functions
- `12.14 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.03 s)
  - your loader opened (served from the fixture): `X4/001/00000081.png`, `X4/001/00000082.png`, `X4/001/00000083.png`, `X4/001/00000084.png`, `X4/001/00000085.png`, `X4/001/00000086.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `numpy.ndarray.transpose` ×30 … (39 functions)
- `12.14 s` 🔎 draw 4: 438 calls recorded, 39 different functions
- `12.17 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.02 s)
  - your loader opened (served from the fixture): `X4/000/00000080.png`, `X4/000/00000081.png`, `X4/000/00000082.png`, `X4/000/00000083.png`, `X4/000/00000084.png`, `X4/000/00000085.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30, `numpy.ascontiguousarray` ×30 … (36 functions)
- `12.17 s` 🔎 draw 5: 376 calls recorded, 36 different functions
- `12.19 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000082.png`, `X4/001/00000083.png`, `X4/001/00000084.png`, `X4/001/00000085.png`, `X4/001/00000086.png`, `X4/001/00000087.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `12.19 s` 🔎 draw 6: 406 calls recorded, 37 different functions
- `12.22 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.03 s)
  - your loader opened (served from the fixture): `X4/000/00000019.png`, `X4/000/00000020.png`, `X4/000/00000021.png`, `X4/000/00000022.png`, `X4/000/00000023.png`, `X4/000/00000024.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `numpy.ndarray.transpose` ×30 … (39 functions)
- `12.22 s` 🔎 draw 7: 438 calls recorded, 39 different functions
- `12.24 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.03 s)
  - your loader opened (served from the fixture): `X4/001/00000032.png`, `X4/001/00000033.png`, `X4/001/00000034.png`, `X4/001/00000035.png`, `X4/001/00000036.png`, `X4/001/00000037.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `numpy.ndarray.transpose` ×30 … (39 functions)
- `12.24 s` 🔎 draw 8: 438 calls recorded, 39 different functions
- `12.27 s` ⬅️ DDC called sample(loader, 8) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.03 s)
  - your loader opened (served from the fixture): `X4/000/00000075.png`, `X4/000/00000076.png`, `X4/000/00000077.png`, `X4/000/00000078.png`, `X4/000/00000079.png`, `X4/000/00000080.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `numpy.ndarray.transpose` ×30 … (39 functions)
- `12.27 s` 🔎 draw 9: 438 calls recorded, 39 different functions
- `12.30 s` ⬅️ DDC called sample(loader, 9) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000036.png`, `X4/001/00000037.png`, `X4/001/00000038.png`, `X4/001/00000039.png`, `X4/001/00000040.png`, `X4/001/00000041.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30, `numpy.ascontiguousarray` ×30 … (36 functions)
- `12.30 s` 🔎 draw 10: 376 calls recorded, 36 different functions
- `12.32 s` ⬅️ DDC called sample(loader, 10) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.02 s)
  - your loader opened (served from the fixture): `X4/000/00000079.png`, `X4/000/00000080.png`, `X4/000/00000081.png`, `X4/000/00000082.png`, `X4/000/00000083.png`, `X4/000/00000084.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `12.32 s` 🔎 draw 11: 406 calls recorded, 37 different functions
- `12.34 s` ⬅️ DDC called sample(loader, 11) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `X4/001/00000002.png`, `X4/001/00000003.png`, `X4/001/00000004.png`, `X4/001/00000005.png`, `X4/001/00000006.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `12.34 s` 🔎 draw 12: 406 calls recorded, 37 different functions
- `12.35 s` 📝 profile, operators: each of 8 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `12.35 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `12.75 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpgid8uf93/c/w169_6/GT/clip_000`
- `13.16 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpgid8uf93/c/w169_6/LQ/clip_000`
- `14.02 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.85 s)
- `14.14 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.12 s)
  - your loader opened (served from the fixture): `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png`, `X4/000/00000047.png`, `X4/000/00000048.png`, `X4/000/00000049.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `14.42 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpgid8uf93/c/w169_12/GT/clip_000`
- `14.69 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpgid8uf93/c/w169_12/LQ/clip_000`
- `15.31 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.62 s)
- `15.40 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000083.png`, `X4/000/00000084.png`, `X4/000/00000085.png`, `X4/000/00000086.png`, `X4/000/00000087.png`, `X4/000/00000088.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `15.40 s` 🔎 source 480×854, bars every 12/20 px: delivered 256×256, periods measured 19.8/12.1 px → scale across ×1.65, down ×0.61
- `15.49 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000065.png`, `X4/000/00000066.png`, `X4/000/00000067.png`, `X4/000/00000068.png`, `X4/000/00000069.png`, `X4/000/00000070.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `15.58 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/001/00000077.png`, `X4/001/00000078.png`, `X4/001/00000079.png`, `X4/001/00000080.png`, `X4/001/00000081.png`, `X4/001/00000082.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `15.67 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000079.png`, `X4/000/00000080.png`, `X4/000/00000081.png`, `X4/000/00000082.png`, `X4/000/00000083.png`, `X4/000/00000084.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `15.76 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/001/00000019.png`, `X4/001/00000020.png`, `X4/001/00000021.png`, `X4/001/00000022.png`, `X4/001/00000023.png`, `X4/001/00000024.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `15.85 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000074.png`, `X4/000/00000075.png`, `X4/000/00000076.png`, `X4/000/00000077.png`, `X4/000/00000078.png`, `X4/000/00000079.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `15.94 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/001/00000053.png`, `X4/001/00000054.png`, `X4/001/00000055.png`, `X4/001/00000056.png`, `X4/001/00000057.png`, `X4/001/00000058.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `16.03 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000042.png`, `X4/000/00000043.png`, `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png`, `X4/000/00000047.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `16.12 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/001/00000011.png`, `X4/001/00000012.png`, `X4/001/00000013.png`, `X4/001/00000014.png`, `X4/001/00000015.png`, `X4/001/00000016.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `16.42 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpgid8uf93/c/w43_6/GT/clip_000`
- `16.71 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpgid8uf93/c/w43_6/LQ/clip_000`
- `17.36 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.65 s)
- `17.46 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.10 s)
  - your loader opened (served from the fixture): `X4/000/00000042.png`, `X4/000/00000043.png`, `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png`, `X4/000/00000047.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `17.66 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpgid8uf93/c/w43_12/GT/clip_000`
- `17.86 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpgid8uf93/c/w43_12/LQ/clip_000`
- `18.36 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.51 s)
- `18.44 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000003.png`, `X4/000/00000004.png`, `X4/000/00000005.png`, `X4/000/00000006.png`, `X4/000/00000007.png`, `X4/000/00000008.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `18.44 s` 🔎 source 480×640, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `18.50 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000023.png`, `X4/000/00000024.png`, `X4/000/00000025.png`, `X4/000/00000026.png`, `X4/000/00000027.png`, `X4/000/00000028.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `18.57 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000035.png`, `X4/001/00000036.png`, `X4/001/00000037.png`, `X4/001/00000038.png`, `X4/001/00000039.png`, `X4/001/00000040.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `18.64 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000034.png`, `X4/000/00000035.png`, `X4/000/00000036.png`, `X4/000/00000037.png`, `X4/000/00000038.png`, `X4/000/00000039.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `18.71 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000021.png`, `X4/001/00000022.png`, `X4/001/00000023.png`, `X4/001/00000024.png`, `X4/001/00000025.png`, `X4/001/00000026.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `18.78 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000059.png`, `X4/000/00000060.png`, `X4/000/00000061.png`, `X4/000/00000062.png`, `X4/000/00000063.png`, `X4/000/00000064.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `18.85 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000020.png`, `X4/001/00000021.png`, `X4/001/00000022.png`, `X4/001/00000023.png`, `X4/001/00000024.png`, `X4/001/00000025.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `18.92 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000010.png`, `X4/000/00000011.png`, `X4/000/00000012.png`, `X4/000/00000013.png`, `X4/000/00000014.png`, `X4/000/00000015.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `18.99 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000054.png`, `X4/001/00000055.png`, `X4/001/00000056.png`, `X4/001/00000057.png`, `X4/001/00000058.png`, `X4/001/00000059.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `19.22 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpgid8uf93/c/w11_6/GT/clip_000`
- `19.45 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpgid8uf93/c/w11_6/LQ/clip_000`
- `19.98 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.53 s)
- `20.06 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000077.png`, `X4/000/00000078.png`, `X4/000/00000079.png`, `X4/000/00000080.png`, `X4/000/00000081.png`, `X4/000/00000082.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `20.21 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpgid8uf93/c/w11_12/GT/clip_000`
- `20.36 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpgid8uf93/c/w11_12/LQ/clip_000`
- `20.77 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.42 s)
- `20.82 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.05 s)
  - your loader opened (served from the fixture): `X4/000/00000013.png`, `X4/000/00000014.png`, `X4/000/00000015.png`, `X4/000/00000016.png`, `X4/000/00000017.png`, `X4/000/00000018.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `20.82 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `20.88 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.05 s)
  - your loader opened (served from the fixture): `X4/000/00000052.png`, `X4/000/00000053.png`, `X4/000/00000054.png`, `X4/000/00000055.png`, `X4/000/00000056.png`, `X4/000/00000057.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `20.93 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000011.png`, `X4/001/00000012.png`, `X4/001/00000013.png`, `X4/001/00000014.png`, `X4/001/00000015.png`, `X4/001/00000016.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `20.99 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.05 s)
  - your loader opened (served from the fixture): `X4/000/00000029.png`, `X4/000/00000030.png`, `X4/000/00000031.png`, `X4/000/00000032.png`, `X4/000/00000033.png`, `X4/000/00000034.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `21.04 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000061.png`, `X4/001/00000062.png`, `X4/001/00000063.png`, `X4/001/00000064.png`, `X4/001/00000065.png`, `X4/001/00000066.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `21.09 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.05 s)
  - your loader opened (served from the fixture): `X4/000/00000070.png`, `X4/000/00000071.png`, `X4/000/00000072.png`, `X4/000/00000073.png`, `X4/000/00000074.png`, `X4/000/00000075.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `21.15 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000018.png`, `X4/001/00000019.png`, `X4/001/00000020.png`, `X4/001/00000021.png`, `X4/001/00000022.png`, `X4/001/00000023.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `21.20 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.06 s)
  - your loader opened (served from the fixture): `X4/000/00000001.png`, `X4/000/00000002.png`, `X4/000/00000003.png`, `X4/000/00000004.png`, `X4/000/00000005.png`, `X4/000/00000006.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `21.26 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.05 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `X4/001/00000004.png`, `X4/001/00000005.png`, `X4/001/00000006.png`, `X4/001/00000007.png`, `X4/001/00000008.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `21.58 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpgid8uf93/c/w34_6/GT/clip_000`
- `21.90 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpgid8uf93/c/w34_6/LQ/clip_000`
- `22.56 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.67 s)
- `22.66 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000043.png`, `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png`, `X4/000/00000047.png`, `X4/000/00000048.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `22.86 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpgid8uf93/c/w34_12/GT/clip_000`
- `23.06 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpgid8uf93/c/w34_12/LQ/clip_000`
- `23.56 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.51 s)
- `23.63 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000028.png`, `X4/000/00000029.png`, `X4/000/00000030.png`, `X4/000/00000031.png`, `X4/000/00000032.png`, `X4/000/00000033.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `23.63 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `23.70 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000020.png`, `X4/000/00000021.png`, `X4/000/00000022.png`, `X4/000/00000023.png`, `X4/000/00000024.png`, `X4/000/00000025.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `23.77 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000023.png`, `X4/001/00000024.png`, `X4/001/00000025.png`, `X4/001/00000026.png`, `X4/001/00000027.png`, `X4/001/00000028.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `23.84 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000010.png`, `X4/000/00000011.png`, `X4/000/00000012.png`, `X4/000/00000013.png`, `X4/000/00000014.png`, `X4/000/00000015.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `23.91 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000034.png`, `X4/001/00000035.png`, `X4/001/00000036.png`, `X4/001/00000037.png`, `X4/001/00000038.png`, `X4/001/00000039.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `23.98 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000075.png`, `X4/000/00000076.png`, `X4/000/00000077.png`, `X4/000/00000078.png`, `X4/000/00000079.png`, `X4/000/00000080.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `24.05 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000061.png`, `X4/001/00000062.png`, `X4/001/00000063.png`, `X4/001/00000064.png`, `X4/001/00000065.png`, `X4/001/00000066.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `24.11 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/000/00000036.png`, `X4/000/00000037.png`, `X4/000/00000038.png`, `X4/000/00000039.png`, `X4/000/00000040.png`, `X4/000/00000041.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `24.19 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000029.png`, `X4/001/00000030.png`, `X4/001/00000031.png`, `X4/001/00000032.png`, `X4/001/00000033.png`, `X4/001/00000034.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `24.61 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpgid8uf93/c/w916_6/GT/clip_000`
- `25.02 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpgid8uf93/c/w916_6/LQ/clip_000`
- `25.86 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.83 s)
- `25.98 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.13 s)
  - your loader opened (served from the fixture): `X4/000/00000012.png`, `X4/000/00000013.png`, `X4/000/00000014.png`, `X4/000/00000015.png`, `X4/000/00000016.png`, `X4/000/00000017.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `26.25 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpgid8uf93/c/w916_12/GT/clip_000`
- `26.53 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpgid8uf93/c/w916_12/LQ/clip_000`
- `27.16 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.63 s)
- `27.25 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000039.png`, `X4/000/00000040.png`, `X4/000/00000041.png`, `X4/000/00000042.png`, `X4/000/00000043.png`, `X4/000/00000044.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `27.25 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `27.34 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000041.png`, `X4/000/00000042.png`, `X4/000/00000043.png`, `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `27.43 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/001/00000073.png`, `X4/001/00000074.png`, `X4/001/00000075.png`, `X4/001/00000076.png`, `X4/001/00000077.png`, `X4/001/00000078.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `27.52 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000016.png`, `X4/000/00000017.png`, `X4/000/00000018.png`, `X4/000/00000019.png`, `X4/000/00000020.png`, `X4/000/00000021.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `27.61 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/001/00000008.png`, `X4/001/00000009.png`, `X4/001/00000010.png`, `X4/001/00000011.png`, `X4/001/00000012.png`, `X4/001/00000013.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `27.70 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000071.png`, `X4/000/00000072.png`, `X4/000/00000073.png`, `X4/000/00000074.png`, `X4/000/00000075.png`, `X4/000/00000076.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `27.80 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/001/00000075.png`, `X4/001/00000076.png`, `X4/001/00000077.png`, `X4/001/00000078.png`, `X4/001/00000079.png`, `X4/001/00000080.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `27.88 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/000/00000068.png`, `X4/000/00000069.png`, `X4/000/00000070.png`, `X4/000/00000071.png`, `X4/000/00000072.png`, `X4/000/00000073.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `27.97 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.09 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `X4/001/00000006.png`, `X4/001/00000007.png`, `X4/001/00000008.png`, `X4/001/00000009.png`, `X4/001/00000010.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.19 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 2 of 5 probes arrive rotated (by 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `28.19 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `28.20 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpgid8uf93/w/GT/clip_000`
- `28.20 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpgid8uf93/w/LQ/clip_000`
- `28.37 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.17 s)
- `28.38 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [32, 58]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png`, `X4/000/00000047.png`, `X4/000/00000048.png`, `X4/000/00000049.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.41 s` 🔎 draw 1: DDC read the frame numbers [44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58] in the delivered frames
- `28.43 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) uint8 in [0, 23]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000009.png`, `X4/001/00000010.png`, `X4/001/00000011.png`, `X4/001/00000012.png`, `X4/001/00000013.png`, `X4/001/00000014.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.46 s` 🔎 draw 2: DDC read the frame numbers [9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23] in the delivered frames
- `28.47 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) uint8 in [0, 26]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000012.png`, `X4/000/00000013.png`, `X4/000/00000014.png`, `X4/000/00000015.png`, `X4/000/00000016.png`, `X4/000/00000017.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.50 s` 🔎 draw 3: DDC read the frame numbers [12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26] in the delivered frames
- `28.52 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) uint8 in [71, 95]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000081.png`, `X4/001/00000082.png`, `X4/001/00000083.png`, `X4/001/00000084.png`, `X4/001/00000085.png`, `X4/001/00000086.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.55 s` 🔎 draw 4: DDC read the frame numbers [81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95] in the delivered frames
- `28.56 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) uint8 in [70, 94]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000080.png`, `X4/000/00000081.png`, `X4/000/00000082.png`, `X4/000/00000083.png`, `X4/000/00000084.png`, `X4/000/00000085.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.59 s` 🔎 draw 5: DDC read the frame numbers [80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94] in the delivered frames
- `28.60 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) uint8 in [72, 96]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/001/00000082.png`, `X4/001/00000083.png`, `X4/001/00000084.png`, `X4/001/00000085.png`, `X4/001/00000086.png`, `X4/001/00000087.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.63 s` 🔎 draw 6: DDC read the frame numbers [82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96] in the delivered frames
- `28.65 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) uint8 in [6, 33]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/000/00000019.png`, `X4/000/00000020.png`, `X4/000/00000021.png`, `X4/000/00000022.png`, `X4/000/00000023.png`, `X4/000/00000024.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.68 s` 🔎 draw 7: DDC read the frame numbers [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33] in the delivered frames
- `28.70 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) uint8 in [19, 46]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000032.png`, `X4/001/00000033.png`, `X4/001/00000034.png`, `X4/001/00000035.png`, `X4/001/00000036.png`, `X4/001/00000037.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.72 s` 🔎 draw 8: DDC read the frame numbers [32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46] in the delivered frames
- `28.72 s` 📝 profile, window: 15 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `28.72 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `28.73 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpgid8uf93/i/GT/clip_000`
- `28.74 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpgid8uf93/i/LQ/clip_000`
- `28.92 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → BasicFramesDataset with 2 item(s) (0.18 s)
- `28.94 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png`, `X4/000/00000047.png`, `X4/000/00000048.png`, `X4/000/00000049.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.94 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `28.95 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000009.png`, `X4/001/00000010.png`, `X4/001/00000011.png`, `X4/001/00000012.png`, `X4/001/00000013.png`, `X4/001/00000014.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.95 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `28.97 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000012.png`, `X4/000/00000013.png`, `X4/000/00000014.png`, `X4/000/00000015.png`, `X4/000/00000016.png`, `X4/000/00000017.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.97 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `28.99 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000081.png`, `X4/001/00000082.png`, `X4/001/00000083.png`, `X4/001/00000084.png`, `X4/001/00000085.png`, `X4/001/00000086.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `28.99 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `29.00 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000080.png`, `X4/000/00000081.png`, `X4/000/00000082.png`, `X4/000/00000083.png`, `X4/000/00000084.png`, `X4/000/00000085.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.00 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `29.02 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.01 s)
  - your loader opened (served from the fixture): `X4/001/00000082.png`, `X4/001/00000083.png`, `X4/001/00000084.png`, `X4/001/00000085.png`, `X4/001/00000086.png`, `X4/001/00000087.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.02 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `29.03 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.02 s)
  - your loader opened (served from the fixture): `X4/000/00000019.png`, `X4/000/00000020.png`, `X4/000/00000021.png`, `X4/000/00000022.png`, `X4/000/00000023.png`, `X4/000/00000024.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.03 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `29.05 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) uint8 in [0, 255]; GT (15, 3, 256, 256) uint8 in [128, 128] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000032.png`, `X4/001/00000033.png`, `X4/001/00000034.png`, `X4/001/00000035.png`, `X4/001/00000036.png`, `X4/001/00000037.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.05 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `29.05 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `29.05 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpgid8uf93/r/GT/clip_000`
- `29.06 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpgid8uf93/r/LQ/clip_000`
- `29.06 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `29.22 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.17 s)
- `29.24 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [32, 58]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png`, `X4/000/00000047.png`, `X4/000/00000048.png`, `X4/000/00000049.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.26 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) uint8 in [0, 23]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000009.png`, `X4/001/00000010.png`, `X4/001/00000011.png`, `X4/001/00000012.png`, `X4/001/00000013.png`, `X4/001/00000014.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.28 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) uint8 in [0, 26]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000012.png`, `X4/000/00000013.png`, `X4/000/00000014.png`, `X4/000/00000015.png`, `X4/000/00000016.png`, `X4/000/00000017.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.31 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) uint8 in [71, 95]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000081.png`, `X4/001/00000082.png`, `X4/001/00000083.png`, `X4/001/00000084.png`, `X4/001/00000085.png`, `X4/001/00000086.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.33 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) uint8 in [70, 94]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000080.png`, `X4/000/00000081.png`, `X4/000/00000082.png`, `X4/000/00000083.png`, `X4/000/00000084.png`, `X4/000/00000085.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.35 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) uint8 in [72, 96]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/001/00000082.png`, `X4/001/00000083.png`, `X4/001/00000084.png`, `X4/001/00000085.png`, `X4/001/00000086.png`, `X4/001/00000087.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.37 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) uint8 in [6, 33]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/000/00000019.png`, `X4/000/00000020.png`, `X4/000/00000021.png`, `X4/000/00000022.png`, `X4/000/00000023.png`, `X4/000/00000024.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.39 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) uint8 in [19, 46]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000032.png`, `X4/001/00000033.png`, `X4/001/00000034.png`, `X4/001/00000035.png`, `X4/001/00000036.png`, `X4/001/00000037.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.40 s` 🔎 run 1: fingerprint of the 8 items delivered: e55bbb3a9a2bcd1e
- `29.40 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `29.57 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 2 item(s) (0.17 s)
- `29.58 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) uint8 in [32, 58]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000044.png`, `X4/000/00000045.png`, `X4/000/00000046.png`, `X4/000/00000047.png`, `X4/000/00000048.png`, `X4/000/00000049.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.60 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) uint8 in [0, 23]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000009.png`, `X4/001/00000010.png`, `X4/001/00000011.png`, `X4/001/00000012.png`, `X4/001/00000013.png`, `X4/001/00000014.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.62 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) uint8 in [0, 26]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000012.png`, `X4/000/00000013.png`, `X4/000/00000014.png`, `X4/000/00000015.png`, `X4/000/00000016.png`, `X4/000/00000017.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.65 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) uint8 in [71, 95]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000081.png`, `X4/001/00000082.png`, `X4/001/00000083.png`, `X4/001/00000084.png`, `X4/001/00000085.png`, `X4/001/00000086.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.66 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) uint8 in [70, 94]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/000/00000080.png`, `X4/000/00000081.png`, `X4/000/00000082.png`, `X4/000/00000083.png`, `X4/000/00000084.png`, `X4/000/00000085.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.68 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) uint8 in [72, 96]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `X4/001/00000082.png`, `X4/001/00000083.png`, `X4/001/00000084.png`, `X4/001/00000085.png`, `X4/001/00000086.png`, `X4/001/00000087.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.71 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) uint8 in [6, 33]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/000/00000019.png`, `X4/000/00000020.png`, `X4/000/00000021.png`, `X4/000/00000022.png`, `X4/000/00000023.png`, `X4/000/00000024.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.73 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) uint8 in [19, 46]; GT (15, 3, 256, 256) uint8 in [0, 255] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000032.png`, `X4/001/00000033.png`, `X4/001/00000034.png`, `X4/001/00000035.png`, `X4/001/00000036.png`, `X4/001/00000037.png` … (30 files)
  - operations recorded: `mmagic/utils/img_utils.py:can_convert_to_image` ×32, `posixpath.join` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` ×30, `mmengine.fileio.backends.local_backend.get` ×30, `mmcv.imfrombytes` ×30, `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` ×30, `mmcv.imflip_` ×30, `mmagic/utils/img_utils.py:image_to_tensor` ×30 … (37 functions)
- `29.74 s` 🔎 run 2: fingerprint of the 8 items delivered: e55bbb3a9a2bcd1e
- `29.74 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 4 (from configs/basicvsr/basicvsr_2xb4_reds4.py: scale); patch = 256 (from configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `52.92 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `78.15 s` 📝 DDC ran the wizard again, in a separate process, with configs/basicvsr/basicvsr_2xb4_reds4.py:scale = 2: finished
- `97.08 s` 📝 DDC ran the wizard again, in a separate process, with configs/basicvsr/basicvsr_2xb4_reds4.py:gt_patch_size = 128: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `97.11 s` ✅ PASS · requirement:scale: scale: declared 4 (configs/basicvsr/basicvsr_2xb4_reds4.py: scale); target [256, 256], input [64, 64]
- `97.11 s` ✅ PASS · requirement:patch: patch: declared 256 (configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size); all 6 stored sizes delivered as [256, 256]
- `97.11 s` ✅ PASS · follows:scale: configs/basicvsr/basicvsr_2xb4_reds4.py: scale changed to 2: the delivery follows
- `97.11 s` ✅ PASS · follows:patch: configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size changed to 128: the delivery follows

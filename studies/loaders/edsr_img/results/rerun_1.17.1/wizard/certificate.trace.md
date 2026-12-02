# What DDC did, step by step: MyConcatDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/EDSR-PyTorch/src --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/edsr_img/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/edsr_img/results/rerun_1.17.1/wizard --follow-config -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 --reset --dir_data ../dataset --ext img`, from `/path/to/EDSR-PyTorch/src`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 30.1 s: DDC wrote 20 fixture(s), called your loader's `build` 12 time(s) and `sample` 90 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 4 | [Profile · content scale](#step-4) | 10 | 5 | 45 |  |
| 5 | [Profile · frame window](#step-5) | 2 | 2 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:scale`, ✅ PASS `requirement:patch`, ⏭️ SKIP `follows:scale`, ✅ PASS `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 --reset --dir_data ../dataset --ext img` in /path/to/EDSR-PyTorch/src and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.76 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.76 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic (lq), /path/to/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR (gt)
- `0.94 s` 📝 the project created its training DataLoader: dataset MyConcatDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `0.97 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.32 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpi0s8wfou/s/GT/clip_000`
- `1.68 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpi0s8wfou/s/LQ/clip_000`
- `2.35 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.66 s)
- `2.35 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
- `2.36 s` 🔎 input: one frame [48, 48, 3], 1 frame(s), values from 0.0 to 255.0, 3 channel(s)
- `2.36 s` 🔎 GT: one frame [96, 96, 3], 1 frame(s), values from 0.0 to 255.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.36 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.36 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpi0s8wfou/o/GT/clip_000`
- `2.37 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpi0s8wfou/o/LQ/clip_000`
- `2.44 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.07 s)
- `2.45 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `numpy.ndarray.transpose` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2 … (22 functions)
- `2.45 s` 🔎 draw 1: 39 calls recorded, 22 different functions
- `2.45 s` ⬅️ DDC called sample(loader, 1) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000001.png`, `DIV2K_train_LR_bicubic/X2/00000001x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `numpy.ndarray.transpose` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2 … (22 functions)
- `2.45 s` 🔎 draw 2: 39 calls recorded, 22 different functions
- `2.45 s` ⬅️ DDC called sample(loader, 2) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000002.png`, `DIV2K_train_LR_bicubic/X2/00000002x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `2.45 s` 🔎 draw 3: 37 calls recorded, 22 different functions
- `2.46 s` ⬅️ DDC called sample(loader, 3) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000003.png`, `DIV2K_train_LR_bicubic/X2/00000003x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `2.46 s` 🔎 draw 4: 37 calls recorded, 22 different functions
- `2.46 s` ⬅️ DDC called sample(loader, 4) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000004.png`, `DIV2K_train_LR_bicubic/X2/00000004x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `numpy.ndarray.transpose` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2 … (22 functions)
- `2.46 s` 🔎 draw 5: 39 calls recorded, 22 different functions
- `2.46 s` ⬅️ DDC called sample(loader, 5) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000005.png`, `DIV2K_train_LR_bicubic/X2/00000005x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `numpy.ndarray.transpose` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2 … (22 functions)
- `2.46 s` 🔎 draw 6: 39 calls recorded, 22 different functions
- `2.46 s` ⬅️ DDC called sample(loader, 6) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000006.png`, `DIV2K_train_LR_bicubic/X2/00000006x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `2.46 s` 🔎 draw 7: 37 calls recorded, 22 different functions
- `2.47 s` ⬅️ DDC called sample(loader, 7) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000007.png`, `DIV2K_train_LR_bicubic/X2/00000007x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `2.47 s` 🔎 draw 8: 37 calls recorded, 22 different functions
- `2.47 s` ⬅️ DDC called sample(loader, 8) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000008.png`, `DIV2K_train_LR_bicubic/X2/00000008x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `2.47 s` 🔎 draw 9: 37 calls recorded, 22 different functions
- `2.48 s` ⬅️ DDC called sample(loader, 9) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000009.png`, `DIV2K_train_LR_bicubic/X2/00000009x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `2.48 s` 🔎 draw 10: 37 calls recorded, 22 different functions
- `2.48 s` ⬅️ DDC called sample(loader, 10) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000010.png`, `DIV2K_train_LR_bicubic/X2/00000010x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `numpy.ndarray.transpose` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2 … (22 functions)
- `2.48 s` 🔎 draw 11: 39 calls recorded, 22 different functions
- `2.48 s` ⬅️ DDC called sample(loader, 11) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000011.png`, `DIV2K_train_LR_bicubic/X2/00000011x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `2.48 s` 🔎 draw 12: 37 calls recorded, 22 different functions
- `2.48 s` 📝 profile, operators: each of 4 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.48 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.88 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpi0s8wfou/c/w169_6/GT/clip_000`
- `3.29 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpi0s8wfou/c/w169_6/LQ/clip_000`
- `4.06 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.78 s)
- `4.08 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `4.08 s` 🔎 source 480×854, bars every 6/10 px: delivered 96×96, periods measured 9.8/6.0 px → scale across ×1.64, down ×0.60
- `4.08 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `4.10 s` ⬅️ DDC called sample(loader, 1) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000001.png`, `DIV2K_train_LR_bicubic/X2/00000001x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `4.11 s` ⬅️ DDC called sample(loader, 2) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000002.png`, `DIV2K_train_LR_bicubic/X2/00000002x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `4.12 s` ⬅️ DDC called sample(loader, 3) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000003.png`, `DIV2K_train_LR_bicubic/X2/00000003x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `4.13 s` ⬅️ DDC called sample(loader, 4) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000004.png`, `DIV2K_train_LR_bicubic/X2/00000004x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `4.14 s` ⬅️ DDC called sample(loader, 5) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000005.png`, `DIV2K_train_LR_bicubic/X2/00000005x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `4.15 s` ⬅️ DDC called sample(loader, 6) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000006.png`, `DIV2K_train_LR_bicubic/X2/00000006x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `4.16 s` ⬅️ DDC called sample(loader, 7) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000007.png`, `DIV2K_train_LR_bicubic/X2/00000007x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `4.45 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpi0s8wfou/c/w43_6/GT/clip_000`
- `4.74 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpi0s8wfou/c/w43_6/LQ/clip_000`
- `5.30 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.57 s)
- `5.31 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `5.31 s` 🔎 source 480×640, bars every 6/10 px: delivered 96×96, periods measured 9.8/6.0 px → scale across ×1.63, down ×0.60
- `5.32 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `5.33 s` ⬅️ DDC called sample(loader, 1) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000001.png`, `DIV2K_train_LR_bicubic/X2/00000001x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `5.34 s` ⬅️ DDC called sample(loader, 2) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000002.png`, `DIV2K_train_LR_bicubic/X2/00000002x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `5.35 s` ⬅️ DDC called sample(loader, 3) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000003.png`, `DIV2K_train_LR_bicubic/X2/00000003x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `5.35 s` ⬅️ DDC called sample(loader, 4) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000004.png`, `DIV2K_train_LR_bicubic/X2/00000004x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `5.36 s` ⬅️ DDC called sample(loader, 5) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000005.png`, `DIV2K_train_LR_bicubic/X2/00000005x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `5.37 s` ⬅️ DDC called sample(loader, 6) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000006.png`, `DIV2K_train_LR_bicubic/X2/00000006x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `5.38 s` ⬅️ DDC called sample(loader, 7) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000007.png`, `DIV2K_train_LR_bicubic/X2/00000007x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `5.61 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpi0s8wfou/c/w11_6/GT/clip_000`
- `5.84 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpi0s8wfou/c/w11_6/LQ/clip_000`
- `6.29 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.45 s)
- `6.30 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `6.30 s` 🔎 source 480×480, bars every 6/10 px: delivered 96×96, periods measured 9.8/6.0 px → scale across ×1.63, down ×0.60
- `6.30 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `6.31 s` ⬅️ DDC called sample(loader, 1) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000001.png`, `DIV2K_train_LR_bicubic/X2/00000001x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `6.32 s` ⬅️ DDC called sample(loader, 2) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000002.png`, `DIV2K_train_LR_bicubic/X2/00000002x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `6.32 s` ⬅️ DDC called sample(loader, 3) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000003.png`, `DIV2K_train_LR_bicubic/X2/00000003x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `6.33 s` ⬅️ DDC called sample(loader, 4) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000004.png`, `DIV2K_train_LR_bicubic/X2/00000004x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `6.33 s` ⬅️ DDC called sample(loader, 5) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000005.png`, `DIV2K_train_LR_bicubic/X2/00000005x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `6.34 s` ⬅️ DDC called sample(loader, 6) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000006.png`, `DIV2K_train_LR_bicubic/X2/00000006x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `6.35 s` ⬅️ DDC called sample(loader, 7) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000007.png`, `DIV2K_train_LR_bicubic/X2/00000007x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `6.66 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpi0s8wfou/c/w34_6/GT/clip_000`
- `6.96 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpi0s8wfou/c/w34_6/LQ/clip_000`
- `7.54 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.57 s)
- `7.55 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `7.55 s` 🔎 source 640×480, bars every 6/10 px: delivered 96×96, periods measured 6.0/9.8 px → scale across ×1.00, down ×0.98
- `7.55 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `7.56 s` ⬅️ DDC called sample(loader, 1) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000001.png`, `DIV2K_train_LR_bicubic/X2/00000001x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `7.57 s` ⬅️ DDC called sample(loader, 2) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000002.png`, `DIV2K_train_LR_bicubic/X2/00000002x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `7.58 s` ⬅️ DDC called sample(loader, 3) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000003.png`, `DIV2K_train_LR_bicubic/X2/00000003x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `7.59 s` ⬅️ DDC called sample(loader, 4) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000004.png`, `DIV2K_train_LR_bicubic/X2/00000004x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `7.60 s` ⬅️ DDC called sample(loader, 5) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000005.png`, `DIV2K_train_LR_bicubic/X2/00000005x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `7.61 s` ⬅️ DDC called sample(loader, 6) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000006.png`, `DIV2K_train_LR_bicubic/X2/00000006x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `7.61 s` ⬅️ DDC called sample(loader, 7) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000007.png`, `DIV2K_train_LR_bicubic/X2/00000007x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `8.03 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpi0s8wfou/c/w916_6/GT/clip_000`
- `8.44 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpi0s8wfou/c/w916_6/LQ/clip_000`
- `9.19 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.75 s)
- `9.21 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.21 s` 🔎 source 854×480, bars every 6/10 px: delivered 96×96, periods measured 9.8/6.0 px → scale across ×1.63, down ×0.60
- `9.21 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.23 s` ⬅️ DDC called sample(loader, 1) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000001.png`, `DIV2K_train_LR_bicubic/X2/00000001x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.24 s` ⬅️ DDC called sample(loader, 2) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000002.png`, `DIV2K_train_LR_bicubic/X2/00000002x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.25 s` ⬅️ DDC called sample(loader, 3) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000003.png`, `DIV2K_train_LR_bicubic/X2/00000003x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.26 s` ⬅️ DDC called sample(loader, 4) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000004.png`, `DIV2K_train_LR_bicubic/X2/00000004x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.27 s` ⬅️ DDC called sample(loader, 5) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000005.png`, `DIV2K_train_LR_bicubic/X2/00000005x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.28 s` ⬅️ DDC called sample(loader, 6) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000006.png`, `DIV2K_train_LR_bicubic/X2/00000006x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.29 s` ⬅️ DDC called sample(loader, 7) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [0, 255] (0.01 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000007.png`, `DIV2K_train_LR_bicubic/X2/00000007x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.31 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 4 of 5 probes arrive rotated (by 90, 90, 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `9.31 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.31 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpi0s8wfou/w/GT/clip_000`
- `9.31 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpi0s8wfou/w/LQ/clip_000`
- `9.38 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.06 s)
- `9.44 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.06 s)
- `9.44 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.06 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`, `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.44 s` 🔎 draw 1: DDC read the frame numbers [0] in the delivered frames
- `9.44 s` ⬅️ DDC called sample(loader, 1) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000001.png`, `DIV2K_train_LR_bicubic/X2/00000001x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.44 s` 🔎 draw 2: DDC read the frame numbers [1] in the delivered frames
- `9.44 s` ⬅️ DDC called sample(loader, 2) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000002.png`, `DIV2K_train_LR_bicubic/X2/00000002x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.44 s` 🔎 draw 3: DDC read the frame numbers [2] in the delivered frames
- `9.45 s` ⬅️ DDC called sample(loader, 3) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000003.png`, `DIV2K_train_LR_bicubic/X2/00000003x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.45 s` 🔎 draw 4: DDC read the frame numbers [3] in the delivered frames
- `9.45 s` ⬅️ DDC called sample(loader, 4) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000004.png`, `DIV2K_train_LR_bicubic/X2/00000004x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.45 s` 🔎 draw 5: DDC read the frame numbers [4] in the delivered frames
- `9.45 s` ⬅️ DDC called sample(loader, 5) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000005.png`, `DIV2K_train_LR_bicubic/X2/00000005x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.45 s` 🔎 draw 6: DDC read the frame numbers [5] in the delivered frames
- `9.45 s` ⬅️ DDC called sample(loader, 6) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000006.png`, `DIV2K_train_LR_bicubic/X2/00000006x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.45 s` 🔎 draw 7: DDC read the frame numbers [6] in the delivered frames
- `9.45 s` ⬅️ DDC called sample(loader, 7) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000007.png`, `DIV2K_train_LR_bicubic/X2/00000007x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.45 s` 🔎 draw 8: DDC read the frame numbers [7] in the delivered frames
- `9.45 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `9.45 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.46 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpi0s8wfou/i/GT/clip_000`
- `9.47 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpi0s8wfou/i/LQ/clip_000`
- `9.54 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → MyConcatDataset with 16000 item(s) (0.07 s)
- `9.54 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.54 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.54 s` ⬅️ DDC called sample(loader, 1) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000001.png`, `DIV2K_train_LR_bicubic/X2/00000001x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.54 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.54 s` ⬅️ DDC called sample(loader, 2) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000002.png`, `DIV2K_train_LR_bicubic/X2/00000002x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.54 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.55 s` ⬅️ DDC called sample(loader, 3) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000003.png`, `DIV2K_train_LR_bicubic/X2/00000003x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.55 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.55 s` ⬅️ DDC called sample(loader, 4) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000004.png`, `DIV2K_train_LR_bicubic/X2/00000004x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.55 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.55 s` ⬅️ DDC called sample(loader, 5) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000005.png`, `DIV2K_train_LR_bicubic/X2/00000005x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.55 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.55 s` ⬅️ DDC called sample(loader, 6) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000006.png`, `DIV2K_train_LR_bicubic/X2/00000006x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.55 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.55 s` ⬅️ DDC called sample(loader, 7) → input (3, 48, 48) float32 in [0, 255]; GT (3, 96, 96) float32 in [128, 128] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000007.png`, `DIV2K_train_LR_bicubic/X2/00000007x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.55 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.55 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `9.55 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpi0s8wfou/r/GT/clip_000`
- `9.56 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpi0s8wfou/r/LQ/clip_000`
- `9.56 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.62 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.06 s)
- `9.62 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.62 s` ⬅️ DDC called sample(loader, 1) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000001.png`, `DIV2K_train_LR_bicubic/X2/00000001x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.62 s` ⬅️ DDC called sample(loader, 2) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000002.png`, `DIV2K_train_LR_bicubic/X2/00000002x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.62 s` ⬅️ DDC called sample(loader, 3) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000003.png`, `DIV2K_train_LR_bicubic/X2/00000003x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.62 s` ⬅️ DDC called sample(loader, 4) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000004.png`, `DIV2K_train_LR_bicubic/X2/00000004x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.62 s` ⬅️ DDC called sample(loader, 5) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000005.png`, `DIV2K_train_LR_bicubic/X2/00000005x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.62 s` ⬅️ DDC called sample(loader, 6) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000006.png`, `DIV2K_train_LR_bicubic/X2/00000006x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.62 s` ⬅️ DDC called sample(loader, 7) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000007.png`, `DIV2K_train_LR_bicubic/X2/00000007x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.62 s` 🔎 run 1: fingerprint of the 8 items delivered: a29c1e72f45d1ff8
- `9.62 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.69 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.06 s)
- `9.69 s` ⬅️ DDC called sample(loader, 0) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000000.png`, `DIV2K_train_LR_bicubic/X2/00000000x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.69 s` ⬅️ DDC called sample(loader, 1) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000001.png`, `DIV2K_train_LR_bicubic/X2/00000001x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.69 s` ⬅️ DDC called sample(loader, 2) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000002.png`, `DIV2K_train_LR_bicubic/X2/00000002x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.69 s` ⬅️ DDC called sample(loader, 3) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000003.png`, `DIV2K_train_LR_bicubic/X2/00000003x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.69 s` ⬅️ DDC called sample(loader, 4) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000004.png`, `DIV2K_train_LR_bicubic/X2/00000004x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.69 s` ⬅️ DDC called sample(loader, 5) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000005.png`, `DIV2K_train_LR_bicubic/X2/00000005x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.69 s` ⬅️ DDC called sample(loader, 6) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000006.png`, `DIV2K_train_LR_bicubic/X2/00000006x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.69 s` ⬅️ DDC called sample(loader, 7) → input (3, 48, 48) float32 in [0, 91]; GT (3, 96, 96) float32 in [0, 255] (0.00 s)
  - your loader opened (served from the fixture): `DIV2K/DIV2K_train_HR/00000007.png`, `DIV2K_train_LR_bicubic/X2/00000007x2.png`
  - operations recorded: `data/common.py:<listcomp>` ×4, `random.Random.random` ×3, `imageio.imread` ×2, `random.randrange` ×2, `data/common.py:_augment` ×2, `data/common.py:_set_channel` ×2, `data/common.py:_np2Tensor` ×2, `numpy.ndarray.transpose` ×2 … (22 functions)
- `9.69 s` 🔎 run 2: fingerprint of the 8 items delivered: a29c1e72f45d1ff8
- `9.69 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 2 (from command line: scale); patch = 96 (from command line: patch_size).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `19.45 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `20.42 s` 📝 DDC ran the wizard again, in a separate process, with --scale = 4: failed: FileNotFoundError: No such file: '/path/to/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000000x4.png'
- `30.84 s` 📝 DDC ran the wizard again, in a separate process, with --patch_size = 48: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `30.88 s` ✅ PASS · requirement:scale: scale: declared 2 (command line: scale); target [96, 96], input [48, 48]
- `30.88 s` ✅ PASS · requirement:patch: patch: declared 96 (command line: patch_size); all 6 stored sizes delivered as [96, 96]
- `30.88 s` ⏭️ SKIP · follows:scale: command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/path/to/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000000x4.png'
- `30.88 s` ✅ PASS · follows:patch: command line: patch_size changed to 48: the delivery follows

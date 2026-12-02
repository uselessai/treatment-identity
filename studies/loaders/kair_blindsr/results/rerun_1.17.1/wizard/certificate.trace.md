# What DDC did, step by step: DatasetBlindSR

Run with `python -m treatment_identity.wizard --cwd /path/to/zKAIR --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/results/rerun_1.17.1/wizard --follow-config --contract /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/contract.yml -- python main_train_psnr.py --opt options/train_bsrgan_x4_psnr.json`, from `/path/to/zKAIR`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 58.5 s: DDC wrote 20 fixture(s), called your loader's `build` 11 time(s) and `sample` 90 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 5 | [Profile · frame window](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:scale`, ❌ FAIL `requirement:patch`, ✅ PASS `follows:scale`, ⏭️ SKIP `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `main_train_psnr.py --opt options/train_bsrgan_x4_psnr.json` in /path/to/zKAIR and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.62 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.62 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zKAIR/trainsets/trainH (gt)
- `2.63 s` 📝 the project created its training DataLoader: dataset DatasetBlindSR; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `3.00 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.36 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp8a7afyfl/s/GT/clip_000`
- `3.72 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp8a7afyfl/s/LQ/clip_000`
- `4.37 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 16 item(s) (0.64 s)
- `4.46 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.1373, 0.8706]; GT (3, 288, 288) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
- `4.46 s` 🔎 input: one frame [72, 72, 3], 1 frame(s), values from 0.137 to 0.871, 3 channel(s)
- `4.46 s` 🔎 GT: one frame [288, 288, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `4.46 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.47 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp8a7afyfl/o/GT/clip_000`
- `4.48 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp8a7afyfl/o/LQ/clip_000`
- `4.55 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 16 item(s) (0.07 s)
- `4.58 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.051, 0.6824]; GT (3, 288, 288) float32 in [0.0392, 0.6745] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.randint` ×10, `random.Random.random` ×8, `numpy.core.multiarray.dot` ×4, `numpy.arange` ×4, `utils/utils_image.py:uint2single` ×3, `numpy.random.mtrand.RandomState.rand` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2 … (45 functions)
- `4.58 s` 🔎 draw 1: 91 calls recorded, 45 different functions
- `4.58 s` ⬅️ DDC called sample(loader, 1) → input (3, 72, 72) float32 in [0.0745, 0.2784]; GT (3, 288, 288) float32 in [0.102, 0.2353] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000001.png`
  - operations recorded: `random.randint` ×10, `random.Random.random` ×8, `numpy.arange` ×4, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `random.choice` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (42 functions)
- `4.58 s` 🔎 draw 2: 83 calls recorded, 42 different functions
- `4.62 s` ⬅️ DDC called sample(loader, 2) → input (3, 72, 72) float32 in [0.3529, 0.898]; GT (3, 288, 288) float32 in [0.3451, 0.8941] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000002.png`
  - operations recorded: `random.randint` ×10, `random.Random.random` ×10, `numpy.array` ×4, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.core.multiarray.dot` ×3, `numpy.ndarray.copy` ×2, `random.choice` ×2 … (49 functions)
- `4.62 s` 🔎 draw 3: 90 calls recorded, 49 different functions
- `4.64 s` ⬅️ DDC called sample(loader, 3) → input (3, 72, 72) float32 in [0.1255, 1]; GT (3, 288, 288) float32 in [0.3451, 0.9294] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000003.png`
  - operations recorded: `random.randint` ×10, `random.Random.random` ×10, `numpy.core.multiarray.dot` ×7, `numpy.array` ×4, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.random.mtrand.RandomState.rand` ×3, `numpy.ndarray.copy` ×2 … (52 functions)
- `4.64 s` 🔎 draw 4: 99 calls recorded, 52 different functions
- `4.69 s` ⬅️ DDC called sample(loader, 4) → input (3, 72, 72) float32 in [0, 0.7059]; GT (3, 288, 288) float32 in [0.0196, 0.651] (0.05 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000004.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `numpy.clip` ×4, `utils/utils_image.py:uint2single` ×3, `random.choice` ×3, `numpy.ndarray.copy` ×2 … (42 functions)
- `4.69 s` 🔎 draw 5: 99 calls recorded, 42 different functions
- `4.82 s` ⬅️ DDC called sample(loader, 5) → input (3, 72, 72) float32 in [0.0196, 0.1451]; GT (3, 288, 288) float32 in [0.0314, 0.1059] (0.13 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000005.png`
  - operations recorded: `random.randint` ×10, `random.Random.random` ×10, `numpy.array` ×4, `utils/utils_image.py:uint2single` ×3, `numpy.core.multiarray.dot` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (47 functions)
- `4.82 s` 🔎 draw 6: 88 calls recorded, 47 different functions
- `4.98 s` ⬅️ DDC called sample(loader, 6) → input (3, 72, 72) float32 in [0.3569, 0.6627]; GT (3, 288, 288) float32 in [0.3608, 0.6549] (0.17 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000006.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `numpy.clip` ×5, `numpy.arange` ×4, `utils/utils_image.py:uint2single` ×3, `numpy.expand_dims` ×3 … (50 functions)
- `4.98 s` 🔎 draw 7: 110 calls recorded, 50 different functions
- `5.05 s` ⬅️ DDC called sample(loader, 7) → input (3, 72, 72) float32 in [0.2941, 0.8549]; GT (3, 288, 288) float32 in [0.3529, 0.7961] (0.07 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000007.png`
  - operations recorded: `random.randint` ×10, `random.Random.random` ×10, `numpy.array` ×4, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.core.multiarray.dot` ×3, `numpy.ndarray.copy` ×2, `random.choice` ×2 … (47 functions)
- `5.05 s` 🔎 draw 8: 88 calls recorded, 47 different functions
- `5.14 s` ⬅️ DDC called sample(loader, 8) → input (3, 72, 72) float32 in [0.0784, 0.7373]; GT (3, 288, 288) float32 in [0.1176, 0.6902] (0.09 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000008.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `numpy.clip` ×5, `numpy.arange` ×4, `utils/utils_image.py:uint2single` ×3, `numpy.expand_dims` ×3 … (50 functions)
- `5.14 s` 🔎 draw 9: 110 calls recorded, 50 different functions
- `5.23 s` ⬅️ DDC called sample(loader, 9) → input (3, 72, 72) float32 in [0.4392, 1]; GT (3, 288, 288) float32 in [0.7333, 0.9255] (0.09 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000009.png`
  - operations recorded: `random.randint` ×10, `random.Random.random` ×10, `numpy.arange` ×6, `numpy.clip` ×5, `numpy.array` ×4, `utils/utils_image.py:uint2single` ×3, `numpy.ndarray.sum` ×3, `numpy.expand_dims` ×3 … (49 functions)
- `5.23 s` 🔎 draw 10: 102 calls recorded, 49 different functions
- `5.26 s` ⬅️ DDC called sample(loader, 10) → input (3, 72, 72) float32 in [0.1647, 0.4157]; GT (3, 288, 288) float32 in [0.2431, 0.3333] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000010.png`
  - operations recorded: `random.Random.random` ×10, `random.randint` ×9, `numpy.array` ×4, `numpy.clip` ×3, `numpy.core.multiarray.dot` ×3, `utils/utils_image.py:uint2single` ×2, `numpy.ndarray.copy` ×2, `random.choice` ×2 … (48 functions)
- `5.26 s` 🔎 draw 11: 83 calls recorded, 48 different functions
- `5.34 s` ⬅️ DDC called sample(loader, 11) → input (3, 72, 72) float32 in [0.8235, 0.9373]; GT (3, 288, 288) float32 in [0.8275, 0.9373] (0.07 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000011.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `5.34 s` 🔎 draw 12: 95 calls recorded, 41 different functions
- `5.34 s` 📝 profile, operators: the calls made by 1 of 11 functions ran in different orders: utils/utils_blindsr.py:degradation_bsrgan

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `5.34 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.73 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp8a7afyfl/c/w169_6/GT/clip_000`
- `6.12 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp8a7afyfl/c/w169_6/LQ/clip_000`
- `6.86 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 16 item(s) (0.74 s)
- `6.89 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.2314, 0.6471]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `6.89 s` 🔎 source 480×854, bars every 6/10 px: delivered 288×288, periods measured 6.0/9.9 px → scale across ×1.00, down ×0.99
- `6.90 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.2, 0.7098]; GT (3, 288, 288) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `6.92 s` ⬅️ DDC called sample(loader, 1) → input (3, 72, 72) float32 in [0.2941, 0.5137]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000001.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `6.94 s` ⬅️ DDC called sample(loader, 2) → input (3, 72, 72) float32 in [0.2314, 0.5216]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000002.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `6.96 s` ⬅️ DDC called sample(loader, 3) → input (3, 72, 72) float32 in [0.0275, 0.8784]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000003.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `7.11 s` ⬅️ DDC called sample(loader, 4) → input (3, 72, 72) float32 in [0.2275, 0.5804]; GT (3, 288, 288) float32 in [0, 1] (0.14 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000004.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `7.12 s` ⬅️ DDC called sample(loader, 5) → input (3, 72, 72) float32 in [0, 0.6588]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000005.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `7.15 s` ⬅️ DDC called sample(loader, 6) → input (3, 72, 72) float32 in [0.2431, 0.6039]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000006.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `7.16 s` ⬅️ DDC called sample(loader, 7) → input (3, 72, 72) float32 in [0.0471, 0.6471]; GT (3, 288, 288) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000007.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `7.47 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp8a7afyfl/c/w43_6/GT/clip_000`
- `7.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp8a7afyfl/c/w43_6/LQ/clip_000`
- `8.35 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 16 item(s) (0.57 s)
- `8.38 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0, 0.9294]; GT (3, 288, 288) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `8.38 s` 🔎 source 480×640, bars every 6/10 px: delivered 288×288, periods measured 9.9/6.0 px → scale across ×1.66, down ×0.60
- `8.40 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.0275, 0.8863]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `8.41 s` ⬅️ DDC called sample(loader, 1) → input (3, 72, 72) float32 in [0.0588, 0.7255]; GT (3, 288, 288) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000001.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `8.44 s` ⬅️ DDC called sample(loader, 2) → input (3, 72, 72) float32 in [0.2706, 0.5608]; GT (3, 288, 288) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000002.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `8.55 s` ⬅️ DDC called sample(loader, 3) → input (3, 72, 72) float32 in [0.2431, 0.5843]; GT (3, 288, 288) float32 in [0, 1] (0.12 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000003.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `8.64 s` ⬅️ DDC called sample(loader, 4) → input (3, 72, 72) float32 in [0.2392, 0.5451]; GT (3, 288, 288) float32 in [0, 1] (0.09 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000004.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `8.65 s` ⬅️ DDC called sample(loader, 5) → input (3, 72, 72) float32 in [0.2706, 0.5333]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000005.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `8.68 s` ⬅️ DDC called sample(loader, 6) → input (3, 72, 72) float32 in [0.1059, 0.698]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000006.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `8.73 s` ⬅️ DDC called sample(loader, 7) → input (3, 72, 72) float32 in [0.302, 0.5216]; GT (3, 288, 288) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000007.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `8.96 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp8a7afyfl/c/w11_6/GT/clip_000`
- `9.20 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp8a7afyfl/c/w11_6/LQ/clip_000`
- `9.63 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 16 item(s) (0.43 s)
- `9.69 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0, 0.9137]; GT (3, 288, 288) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `9.69 s` 🔎 source 480×480, bars every 6/10 px: delivered 288×288, periods measured 6.0/9.9 px → scale across ×1.00, down ×0.99
- `9.74 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.2745, 0.5294]; GT (3, 288, 288) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `9.77 s` ⬅️ DDC called sample(loader, 1) → input (3, 72, 72) float32 in [0.1765, 0.6353]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000001.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `9.78 s` ⬅️ DDC called sample(loader, 2) → input (3, 72, 72) float32 in [0.0157, 0.6706]; GT (3, 288, 288) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000002.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `9.80 s` ⬅️ DDC called sample(loader, 3) → input (3, 72, 72) float32 in [0.2275, 0.5804]; GT (3, 288, 288) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000003.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `9.87 s` ⬅️ DDC called sample(loader, 4) → input (3, 72, 72) float32 in [0.0941, 0.7569]; GT (3, 288, 288) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000004.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `9.91 s` ⬅️ DDC called sample(loader, 5) → input (3, 72, 72) float32 in [0.2706, 0.5216]; GT (3, 288, 288) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000005.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `9.91 s` ⬅️ DDC called sample(loader, 6) → input (3, 72, 72) float32 in [0.2275, 0.5804]; GT (3, 288, 288) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000006.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `9.97 s` ⬅️ DDC called sample(loader, 7) → input (3, 72, 72) float32 in [0.2627, 0.5451]; GT (3, 288, 288) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000007.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `10.28 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp8a7afyfl/c/w34_6/GT/clip_000`
- `10.58 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp8a7afyfl/c/w34_6/LQ/clip_000`
- `11.14 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 16 item(s) (0.56 s)
- `11.18 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0, 0.9765]; GT (3, 288, 288) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `11.18 s` 🔎 source 640×480, bars every 6/10 px: delivered 288×288, periods measured 9.9/6.0 px → scale across ×1.66, down ×0.60
- `11.22 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.2824, 0.5098]; GT (3, 288, 288) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `11.27 s` ⬅️ DDC called sample(loader, 1) → input (3, 72, 72) float32 in [0.2118, 0.5922]; GT (3, 288, 288) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000001.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `11.31 s` ⬅️ DDC called sample(loader, 2) → input (3, 72, 72) float32 in [0.1294, 0.6941]; GT (3, 288, 288) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000002.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `11.38 s` ⬅️ DDC called sample(loader, 3) → input (3, 72, 72) float32 in [0.1255, 0.7569]; GT (3, 288, 288) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000003.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `11.41 s` ⬅️ DDC called sample(loader, 4) → input (3, 72, 72) float32 in [0, 1]; GT (3, 288, 288) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000004.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `11.44 s` ⬅️ DDC called sample(loader, 5) → input (3, 72, 72) float32 in [0.1608, 0.651]; GT (3, 288, 288) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000005.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `11.46 s` ⬅️ DDC called sample(loader, 6) → input (3, 72, 72) float32 in [0.0627, 0.7686]; GT (3, 288, 288) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000006.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `11.60 s` ⬅️ DDC called sample(loader, 7) → input (3, 72, 72) float32 in [0.2667, 0.5569]; GT (3, 288, 288) float32 in [0, 1] (0.14 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000007.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `12.02 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp8a7afyfl/c/w916_6/GT/clip_000`
- `12.45 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp8a7afyfl/c/w916_6/LQ/clip_000`
- `13.19 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 16 item(s) (0.73 s)
- `13.30 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.2039, 0.6039]; GT (3, 288, 288) float32 in [0, 1] (0.12 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.30 s` 🔎 source 854×480, bars every 6/10 px: delivered 288×288, periods measured 9.9/6.0 px → scale across ×1.66, down ×0.60
- `13.33 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.2745, 0.5686]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.34 s` ⬅️ DDC called sample(loader, 1) → input (3, 72, 72) float32 in [0, 0.7529]; GT (3, 288, 288) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000001.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.36 s` ⬅️ DDC called sample(loader, 2) → input (3, 72, 72) float32 in [0.302, 0.5137]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000002.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.38 s` ⬅️ DDC called sample(loader, 3) → input (3, 72, 72) float32 in [0.1725, 0.6353]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000003.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.40 s` ⬅️ DDC called sample(loader, 4) → input (3, 72, 72) float32 in [0.3137, 0.5255]; GT (3, 288, 288) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000004.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.46 s` ⬅️ DDC called sample(loader, 5) → input (3, 72, 72) float32 in [0.2745, 0.5333]; GT (3, 288, 288) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000005.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.47 s` ⬅️ DDC called sample(loader, 6) → input (3, 72, 72) float32 in [0.1216, 0.6588]; GT (3, 288, 288) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000006.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.52 s` ⬅️ DDC called sample(loader, 7) → input (3, 72, 72) float32 in [0, 1]; GT (3, 288, 288) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000007.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.66 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `13.66 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.66 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp8a7afyfl/w/GT/clip_000`
- `13.66 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp8a7afyfl/w/LQ/clip_000`
- `13.74 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 16 item(s) (0.08 s)
- `13.76 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.051, 0.6824]; GT (3, 288, 288) float32 in [0.0392, 0.6745] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.76 s` 🔎 draw 1: DDC read the frame numbers [] in the delivered frames
- `13.77 s` ⬅️ DDC called sample(loader, 1) → input (3, 72, 72) float32 in [0.0745, 0.2784]; GT (3, 288, 288) float32 in [0.102, 0.2353] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000001.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.77 s` 🔎 draw 2: DDC read the frame numbers [] in the delivered frames
- `13.79 s` ⬅️ DDC called sample(loader, 2) → input (3, 72, 72) float32 in [0.3529, 0.898]; GT (3, 288, 288) float32 in [0.3451, 0.8941] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000002.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.79 s` 🔎 draw 3: DDC read the frame numbers [] in the delivered frames
- `13.80 s` ⬅️ DDC called sample(loader, 3) → input (3, 72, 72) float32 in [0.1255, 1]; GT (3, 288, 288) float32 in [0.3451, 0.9294] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000003.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.80 s` 🔎 draw 4: DDC read the frame numbers [] in the delivered frames
- `13.82 s` ⬅️ DDC called sample(loader, 4) → input (3, 72, 72) float32 in [0, 0.7059]; GT (3, 288, 288) float32 in [0.0196, 0.651] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000004.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.83 s` 🔎 draw 5: DDC read the frame numbers [] in the delivered frames
- `13.91 s` ⬅️ DDC called sample(loader, 5) → input (3, 72, 72) float32 in [0.0196, 0.1451]; GT (3, 288, 288) float32 in [0.0314, 0.1059] (0.09 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000005.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `13.92 s` 🔎 draw 6: DDC read the frame numbers [] in the delivered frames
- `14.04 s` ⬅️ DDC called sample(loader, 6) → input (3, 72, 72) float32 in [0.3569, 0.6627]; GT (3, 288, 288) float32 in [0.3608, 0.6549] (0.13 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000006.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.05 s` 🔎 draw 7: DDC read the frame numbers [] in the delivered frames
- `14.07 s` ⬅️ DDC called sample(loader, 7) → input (3, 72, 72) float32 in [0.2941, 0.8549]; GT (3, 288, 288) float32 in [0.3529, 0.7961] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000007.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.07 s` 🔎 draw 8: DDC read the frame numbers [] in the delivered frames
- `14.07 s` 📝 profile, window: the delivered frames carry no recoverable index

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `14.07 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.08 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp8a7afyfl/i/GT/clip_000`
- `14.09 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp8a7afyfl/i/LQ/clip_000`
- `14.17 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → DatasetBlindSR with 16 item(s) (0.08 s)
- `14.19 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.051, 0.6824]; GT (3, 288, 288) float32 in [0.0392, 0.6745] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.19 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.20 s` ⬅️ DDC called sample(loader, 1) → input (3, 72, 72) float32 in [0.0745, 0.2784]; GT (3, 288, 288) float32 in [0.102, 0.2353] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000001.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.20 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.21 s` ⬅️ DDC called sample(loader, 2) → input (3, 72, 72) float32 in [0.3529, 0.898]; GT (3, 288, 288) float32 in [0.3451, 0.8941] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000002.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.21 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.22 s` ⬅️ DDC called sample(loader, 3) → input (3, 72, 72) float32 in [0.1255, 1]; GT (3, 288, 288) float32 in [0.3451, 0.9294] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000003.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.22 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.24 s` ⬅️ DDC called sample(loader, 4) → input (3, 72, 72) float32 in [0, 0.7059]; GT (3, 288, 288) float32 in [0.0196, 0.651] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000004.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.24 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.33 s` ⬅️ DDC called sample(loader, 5) → input (3, 72, 72) float32 in [0.0196, 0.1451]; GT (3, 288, 288) float32 in [0.0314, 0.1059] (0.09 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000005.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.33 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.46 s` ⬅️ DDC called sample(loader, 6) → input (3, 72, 72) float32 in [0.3569, 0.6627]; GT (3, 288, 288) float32 in [0.3608, 0.6549] (0.13 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000006.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.46 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.49 s` ⬅️ DDC called sample(loader, 7) → input (3, 72, 72) float32 in [0.2941, 0.8549]; GT (3, 288, 288) float32 in [0.3529, 0.7961] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000007.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.49 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.49 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `14.49 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp8a7afyfl/r/GT/clip_000`
- `14.49 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp8a7afyfl/r/LQ/clip_000`
- `14.49 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.56 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 16 item(s) (0.07 s)
- `14.57 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.051, 0.6824]; GT (3, 288, 288) float32 in [0.0392, 0.6745] (0.02 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.58 s` ⬅️ DDC called sample(loader, 1) → input (3, 72, 72) float32 in [0.0745, 0.2784]; GT (3, 288, 288) float32 in [0.102, 0.2353] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000001.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.60 s` ⬅️ DDC called sample(loader, 2) → input (3, 72, 72) float32 in [0.3529, 0.898]; GT (3, 288, 288) float32 in [0.3451, 0.8941] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000002.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.60 s` ⬅️ DDC called sample(loader, 3) → input (3, 72, 72) float32 in [0.1255, 1]; GT (3, 288, 288) float32 in [0.3451, 0.9294] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000003.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.63 s` ⬅️ DDC called sample(loader, 4) → input (3, 72, 72) float32 in [0, 0.7059]; GT (3, 288, 288) float32 in [0.0196, 0.651] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000004.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.72 s` ⬅️ DDC called sample(loader, 5) → input (3, 72, 72) float32 in [0.0196, 0.1451]; GT (3, 288, 288) float32 in [0.0314, 0.1059] (0.09 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000005.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.85 s` ⬅️ DDC called sample(loader, 6) → input (3, 72, 72) float32 in [0.3569, 0.6627]; GT (3, 288, 288) float32 in [0.3608, 0.6549] (0.13 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000006.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.87 s` ⬅️ DDC called sample(loader, 7) → input (3, 72, 72) float32 in [0.2941, 0.8549]; GT (3, 288, 288) float32 in [0.3529, 0.7961] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000007.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.87 s` 🔎 run 1: fingerprint of the 8 items delivered: b7135f00e67f56de
- `14.87 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.94 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 16 item(s) (0.07 s)
- `14.95 s` ⬅️ DDC called sample(loader, 0) → input (3, 72, 72) float32 in [0.051, 0.6824]; GT (3, 288, 288) float32 in [0.0392, 0.6745] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000000.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.96 s` ⬅️ DDC called sample(loader, 1) → input (3, 72, 72) float32 in [0.0745, 0.2784]; GT (3, 288, 288) float32 in [0.102, 0.2353] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000001.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.97 s` ⬅️ DDC called sample(loader, 2) → input (3, 72, 72) float32 in [0.3529, 0.898]; GT (3, 288, 288) float32 in [0.3451, 0.8941] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000002.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `14.98 s` ⬅️ DDC called sample(loader, 3) → input (3, 72, 72) float32 in [0.1255, 1]; GT (3, 288, 288) float32 in [0.3451, 0.9294] (0.01 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000003.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `15.01 s` ⬅️ DDC called sample(loader, 4) → input (3, 72, 72) float32 in [0, 0.7059]; GT (3, 288, 288) float32 in [0.0196, 0.651] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000004.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `15.10 s` ⬅️ DDC called sample(loader, 5) → input (3, 72, 72) float32 in [0.0196, 0.1451]; GT (3, 288, 288) float32 in [0.0314, 0.1059] (0.09 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000005.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `15.22 s` ⬅️ DDC called sample(loader, 6) → input (3, 72, 72) float32 in [0.3569, 0.6627]; GT (3, 288, 288) float32 in [0.3608, 0.6549] (0.13 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000006.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `15.25 s` ⬅️ DDC called sample(loader, 7) → input (3, 72, 72) float32 in [0.2941, 0.8549]; GT (3, 288, 288) float32 in [0.3529, 0.7961] (0.03 s)
  - your loader opened (served from the fixture): `trainsets/trainH/00000007.png`
  - operations recorded: `random.Random.random` ×12, `random.randint` ×10, `numpy.array` ×8, `numpy.core.multiarray.dot` ×6, `utils/utils_image.py:uint2single` ×3, `numpy.clip` ×3, `numpy.ndarray.copy` ×2, `utils/utils_blindsr.py:add_blur` ×2 … (41 functions)
- `15.25 s` 🔎 run 2: fingerprint of the 8 items delivered: b7135f00e67f56de
- `15.25 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 4 (from options/train_bsrgan_x4_psnr.json: scale); patch = 320 (from /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/contract.yml).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `28.67 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `43.27 s` 📝 DDC ran the wizard again, in a separate process, with options/train_bsrgan_x4_psnr.json:scale = 2: finished
- `44.44 s` 📝 DDC ran the wizard again, in a separate process, with options/train_bsrgan_x4_psnr.json:datasets.train.H_size = 160: failed: ValueError: img size (160X160) is too small!
- `45.61 s` 📝 DDC ran the wizard again, in a separate process, with options/train_bsrgan_x4_psnr.json:datasets.train.H_size = 240: failed: ValueError: img size (240X240) is too small!
- `59.10 s` 📝 DDC ran the wizard again, in a separate process, with options/train_bsrgan_x4_psnr.json:datasets.train.use_sharp = True: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `59.12 s` ✅ PASS · requirement:scale: scale: declared 4 (options/train_bsrgan_x4_psnr.json: scale); target [288, 288], input [72, 72]
- `59.12 s` ❌ FAIL · requirement:patch: patch: declared 320 (/home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/contract.yml); stored stream fixture delivered [288, 288]; stored [480, 854] delivered [288, 288]; stored [480, 640] delivered [288, 288]; stored [480, 480] delivered [288, 288]; stored [640, 480] delivered [288, 288]; stored [854, 480] delivered [288, 288]
- `59.12 s` ✅ PASS · follows:scale: options/train_bsrgan_x4_psnr.json: scale changed to 2: the delivery follows
- `59.12 s` ⏭️ SKIP · follows:patch: options/train_bsrgan_x4_psnr.json: datasets.train.H_size changed to 240: the run failed: ValueError: img size (240X240) is too small!

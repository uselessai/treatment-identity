# What DDC did, step by step: ClipDataset

Run with `python -m treatment_identity.wizard --cwd <treatment-identity>/examples/out/wizard_project --answers <treatment-identity>/examples/out/wizard_answers.json --contract contract_wizard.yml --profile <treatment-identity>/examples/out/wizard_profile.json --certificate <treatment-identity>/examples/out/wizard_certificate.json --follow-config -- python train.py -opt options.yml`, from `<treatment-identity>/examples`.

**Files:** [wizard_certificate.md (the report)](wizard_certificate.md) · [wizard_certificate.json (the record)](wizard_certificate.json) · [wizard_certificate.trace.jsonl (these steps, one JSON object per line)](wizard_certificate.trace.jsonl)

DDC 1.17.0 (git 471d4cf1522d). 9 steps in 69.1 s: DDC wrote 18 fixture(s), called your loader's `build` 10 time(s) and `sample` 74 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 7 | [Requirements judged on the profile](#step-7) | 0 | 0 | 0 |  |
| 8 | [Wizard · does the code follow the configuration?](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · verdicts](#step-9) | 0 | 0 | 0 | ✅ PASS `requirement:input`, ✅ PASS `requirement:frames`, ✅ PASS `requirement:patch`, ✅ PASS `requirement:window`, ✅ PASS `requirement:content`, ✅ PASS `requirement:value_range`, ✅ PASS `requirement:channels`, ✅ PASS `follows:frames`, ✅ PASS `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `train.py -opt options.yml` in <treatment-identity>/examples/out/wizard_project and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.78 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.78 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under <treatment-identity>/examples/out/wizard_project/data/gt (gt), <treatment-identity>/examples/out/wizard_project/data/lq (lq)
- `0.81 s` 📝 the project created its training DataLoader: dataset ClipDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `0.81 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `1.18 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp0n1b240y/s/GT/clip_000`
- `1.56 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp0n1b240y/s/LQ/clip_000`
- `2.21 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 2 item(s) (0.65 s)
- `2.27 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `lq/clip_000/00000012.png` … (10 files)
  - input: ![lq](wizard_profile.trace/0009_lq.png) GT: ![gt](wizard_profile.trace/0009_gt.png)
- `2.27 s` 🔎 input: one frame [128, 128, 3], 5 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `2.27 s` 🔎 GT: one frame [128, 128, 3], 5 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.27 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `2.28 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp0n1b240y/o/GT/clip_000`
- `2.29 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp0n1b240y/o/LQ/clip_000`
- `2.35 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 2 item(s) (0.06 s)
- `2.36 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `lq/clip_000/00000012.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0017_lq.png) GT: ![gt](wizard_profile.trace/0017_gt.png)
- `2.36 s` 🔎 draw 1: 30 calls recorded, 13 different functions
- `2.36 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000015.png`, `gt/clip_001/00000016.png`, `gt/clip_001/00000017.png`, `gt/clip_001/00000018.png`, `gt/clip_001/00000019.png`, `lq/clip_001/00000015.png` … (10 files)
  - operations recorded: `random.randint` ×3, `data.py:<genexpr>` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0019_lq.png) GT: ![gt](wizard_profile.trace/0019_gt.png)
- `2.36 s` 🔎 draw 2: 25 calls recorded, 13 different functions
- `2.37 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000011.png`, `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `lq/clip_000/00000011.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0021_lq.png) GT: ![gt](wizard_profile.trace/0021_gt.png)
- `2.37 s` 🔎 draw 3: 30 calls recorded, 13 different functions
- `2.37 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000003.png`, `gt/clip_001/00000004.png`, `gt/clip_001/00000005.png`, `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `lq/clip_001/00000003.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0023_lq.png) GT: ![gt](wizard_profile.trace/0023_gt.png)
- `2.38 s` 🔎 draw 4: 30 calls recorded, 13 different functions
- `2.38 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000002.png`, `gt/clip_000/00000003.png`, `gt/clip_000/00000004.png`, `gt/clip_000/00000005.png`, `gt/clip_000/00000006.png`, `lq/clip_000/00000002.png` … (10 files)
  - operations recorded: `random.randint` ×3, `data.py:<genexpr>` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0025_lq.png) GT: ![gt](wizard_profile.trace/0025_gt.png)
- `2.38 s` 🔎 draw 5: 25 calls recorded, 13 different functions
- `2.38 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `gt/clip_001/00000015.png`, `lq/clip_001/00000011.png` … (10 files)
  - operations recorded: `random.randint` ×3, `data.py:<genexpr>` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0027_lq.png) GT: ![gt](wizard_profile.trace/0027_gt.png)
- `2.38 s` 🔎 draw 6: 25 calls recorded, 13 different functions
- `2.39 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000006.png`, `gt/clip_000/00000007.png`, `gt/clip_000/00000008.png`, `gt/clip_000/00000009.png`, `gt/clip_000/00000010.png`, `lq/clip_000/00000006.png` … (10 files)
  - operations recorded: `random.randint` ×3, `data.py:<genexpr>` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0029_lq.png) GT: ![gt](wizard_profile.trace/0029_gt.png)
- `2.39 s` 🔎 draw 7: 25 calls recorded, 13 different functions
- `2.40 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000008.png`, `gt/clip_001/00000009.png`, `gt/clip_001/00000010.png`, `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `lq/clip_001/00000008.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0031_lq.png) GT: ![gt](wizard_profile.trace/0031_gt.png)
- `2.40 s` 🔎 draw 8: 30 calls recorded, 13 different functions
- `2.40 s` ⬅️ DDC called sample(loader, 8) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `lq/clip_000/00000012.png` … (10 files)
  - operations recorded: `random.randint` ×3, `data.py:<genexpr>` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0033_lq.png) GT: ![gt](wizard_profile.trace/0033_gt.png)
- `2.40 s` 🔎 draw 9: 25 calls recorded, 13 different functions
- `2.41 s` ⬅️ DDC called sample(loader, 9) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000010.png`, `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `lq/clip_001/00000010.png` … (10 files)
  - operations recorded: `random.randint` ×3, `data.py:<genexpr>` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0035_lq.png) GT: ![gt](wizard_profile.trace/0035_gt.png)
- `2.41 s` 🔎 draw 10: 25 calls recorded, 13 different functions
- `2.41 s` ⬅️ DDC called sample(loader, 10) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000002.png`, `gt/clip_000/00000003.png`, `gt/clip_000/00000004.png`, `gt/clip_000/00000005.png`, `gt/clip_000/00000006.png`, `lq/clip_000/00000002.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0037_lq.png) GT: ![gt](wizard_profile.trace/0037_gt.png)
- `2.41 s` 🔎 draw 11: 30 calls recorded, 13 different functions
- `2.42 s` ⬅️ DDC called sample(loader, 11) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000004.png`, `gt/clip_001/00000005.png`, `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `gt/clip_001/00000008.png`, `lq/clip_001/00000004.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0039_lq.png) GT: ![gt](wizard_profile.trace/0039_gt.png)
- `2.42 s` 🔎 draw 12: 30 calls recorded, 13 different functions
- `2.42 s` 📝 profile, operators: each of 1 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.42 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `2.82 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp0n1b240y/c/w169_6/GT/clip_000`
- `3.23 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp0n1b240y/c/w169_6/LQ/clip_000`
- `3.99 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 2 item(s) (0.76 s)
- `4.07 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `lq/clip_000/00000012.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0047_lq.png) GT: ![gt](wizard_profile.trace/0047_gt.png)
- `4.07 s` 🔎 source 480×854, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `4.14 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `gt/clip_000/00000017.png`, `gt/clip_000/00000018.png`, `gt/clip_000/00000019.png`, `lq/clip_000/00000015.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0049_lq.png) GT: ![gt](wizard_profile.trace/0049_gt.png)
- `4.22 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `gt/clip_001/00000015.png`, `lq/clip_001/00000011.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0050_lq.png) GT: ![gt](wizard_profile.trace/0050_gt.png)
- `4.30 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000009.png`, `gt/clip_000/00000010.png`, `gt/clip_000/00000011.png`, `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `lq/clip_000/00000009.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0051_lq.png) GT: ![gt](wizard_profile.trace/0051_gt.png)
- `4.37 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000008.png`, `gt/clip_001/00000009.png`, `gt/clip_001/00000010.png`, `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `lq/clip_001/00000008.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0052_lq.png) GT: ![gt](wizard_profile.trace/0052_gt.png)
- `4.45 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000004.png`, `gt/clip_000/00000005.png`, `gt/clip_000/00000006.png`, `gt/clip_000/00000007.png`, `gt/clip_000/00000008.png`, `lq/clip_000/00000004.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0053_lq.png) GT: ![gt](wizard_profile.trace/0053_gt.png)
- `4.53 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000010.png`, `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `lq/clip_001/00000010.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0054_lq.png) GT: ![gt](wizard_profile.trace/0054_gt.png)
- `4.60 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `gt/clip_000/00000017.png`, `lq/clip_000/00000013.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0055_lq.png) GT: ![gt](wizard_profile.trace/0055_gt.png)
- `4.68 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `gt/clip_001/00000008.png`, `gt/clip_001/00000009.png`, `gt/clip_001/00000010.png`, `lq/clip_001/00000006.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0056_lq.png) GT: ![gt](wizard_profile.trace/0056_gt.png)
- `5.16 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp0n1b240y/c/w43_6/GT/clip_000`
- `5.47 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp0n1b240y/c/w43_6/LQ/clip_000`
- `6.03 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 2 item(s) (0.56 s)
- `6.09 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000008.png`, `gt/clip_000/00000009.png`, `gt/clip_000/00000010.png`, `gt/clip_000/00000011.png`, `gt/clip_000/00000012.png`, `lq/clip_000/00000008.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0060_lq.png) GT: ![gt](wizard_profile.trace/0060_gt.png)
- `6.09 s` 🔎 source 480×640, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `6.15 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `lq/clip_000/00000012.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0062_lq.png) GT: ![gt](wizard_profile.trace/0062_gt.png)
- `6.20 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000010.png`, `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `lq/clip_001/00000010.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0063_lq.png) GT: ![gt](wizard_profile.trace/0063_gt.png)
- `6.26 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000002.png`, `gt/clip_000/00000003.png`, `gt/clip_000/00000004.png`, `gt/clip_000/00000005.png`, `gt/clip_000/00000006.png`, `lq/clip_000/00000002.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0064_lq.png) GT: ![gt](wizard_profile.trace/0064_gt.png)
- `6.32 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000004.png`, `gt/clip_001/00000005.png`, `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `gt/clip_001/00000008.png`, `lq/clip_001/00000004.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0065_lq.png) GT: ![gt](wizard_profile.trace/0065_gt.png)
- `6.37 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000010.png`, `gt/clip_000/00000011.png`, `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `lq/clip_000/00000010.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0066_lq.png) GT: ![gt](wizard_profile.trace/0066_gt.png)
- `6.43 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000009.png`, `gt/clip_001/00000010.png`, `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `lq/clip_001/00000009.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0067_lq.png) GT: ![gt](wizard_profile.trace/0067_gt.png)
- `6.49 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000006.png`, `gt/clip_000/00000007.png`, `gt/clip_000/00000008.png`, `gt/clip_000/00000009.png`, `gt/clip_000/00000010.png`, `lq/clip_000/00000006.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0068_lq.png) GT: ![gt](wizard_profile.trace/0068_gt.png)
- `6.54 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `gt/clip_001/00000015.png`, `gt/clip_001/00000016.png`, `lq/clip_001/00000012.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0069_lq.png) GT: ![gt](wizard_profile.trace/0069_gt.png)
- `6.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp0n1b240y/c/w11_6/GT/clip_000`
- `7.03 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp0n1b240y/c/w11_6/LQ/clip_000`
- `7.46 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 2 item(s) (0.43 s)
- `7.50 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000006.png`, `gt/clip_000/00000007.png`, `gt/clip_000/00000008.png`, `gt/clip_000/00000009.png`, `gt/clip_000/00000010.png`, `lq/clip_000/00000006.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0073_lq.png) GT: ![gt](wizard_profile.trace/0073_gt.png)
- `7.50 s` 🔎 source 480×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `7.54 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000008.png`, `gt/clip_000/00000009.png`, `gt/clip_000/00000010.png`, `gt/clip_000/00000011.png`, `gt/clip_000/00000012.png`, `lq/clip_000/00000008.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0075_lq.png) GT: ![gt](wizard_profile.trace/0075_gt.png)
- `7.59 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000004.png`, `gt/clip_001/00000005.png`, `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `gt/clip_001/00000008.png`, `lq/clip_001/00000004.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0076_lq.png) GT: ![gt](wizard_profile.trace/0076_gt.png)
- `7.64 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `lq/clip_000/00000012.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0077_lq.png) GT: ![gt](wizard_profile.trace/0077_gt.png)
- `7.69 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000007.png`, `gt/clip_001/00000008.png`, `gt/clip_001/00000009.png`, `gt/clip_001/00000010.png`, `gt/clip_001/00000011.png`, `lq/clip_001/00000007.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0078_lq.png) GT: ![gt](wizard_profile.trace/0078_gt.png)
- `7.73 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `gt/clip_000/00000017.png`, `lq/clip_000/00000013.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0079_lq.png) GT: ![gt](wizard_profile.trace/0079_gt.png)
- `7.78 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `gt/clip_001/00000015.png`, `lq/clip_001/00000011.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0080_lq.png) GT: ![gt](wizard_profile.trace/0080_gt.png)
- `7.83 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `gt/clip_000/00000017.png`, `gt/clip_000/00000018.png`, `gt/clip_000/00000019.png`, `lq/clip_000/00000015.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0081_lq.png) GT: ![gt](wizard_profile.trace/0081_gt.png)
- `7.88 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `gt/clip_001/00000008.png`, `gt/clip_001/00000009.png`, `gt/clip_001/00000010.png`, `lq/clip_001/00000006.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0082_lq.png) GT: ![gt](wizard_profile.trace/0082_gt.png)
- `8.20 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp0n1b240y/c/w34_6/GT/clip_000`
- `8.53 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp0n1b240y/c/w34_6/LQ/clip_000`
- `9.15 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 2 item(s) (0.63 s)
- `9.25 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000003.png`, `gt/clip_000/00000004.png`, `gt/clip_000/00000005.png`, `gt/clip_000/00000006.png`, `gt/clip_000/00000007.png`, `lq/clip_000/00000003.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0086_lq.png) GT: ![gt](wizard_profile.trace/0086_gt.png)
- `9.25 s` 🔎 source 640×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `9.36 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000010.png`, `gt/clip_000/00000011.png`, `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `lq/clip_000/00000010.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0088_lq.png) GT: ![gt](wizard_profile.trace/0088_gt.png)
- `9.44 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.09 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000004.png`, `gt/clip_001/00000005.png`, `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `gt/clip_001/00000008.png`, `lq/clip_001/00000004.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0089_lq.png) GT: ![gt](wizard_profile.trace/0089_gt.png)
- `9.60 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000002.png`, `gt/clip_000/00000003.png`, `gt/clip_000/00000004.png`, `gt/clip_000/00000005.png`, `gt/clip_000/00000006.png`, `lq/clip_000/00000002.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0090_lq.png) GT: ![gt](wizard_profile.trace/0090_gt.png)
- `9.69 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000003.png`, `gt/clip_001/00000004.png`, `gt/clip_001/00000005.png`, `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `lq/clip_001/00000003.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0091_lq.png) GT: ![gt](wizard_profile.trace/0091_gt.png)
- `9.74 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000003.png`, `gt/clip_000/00000004.png`, `gt/clip_000/00000005.png`, `gt/clip_000/00000006.png`, `gt/clip_000/00000007.png`, `lq/clip_000/00000003.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0092_lq.png) GT: ![gt](wizard_profile.trace/0092_gt.png)
- `9.80 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000005.png`, `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `gt/clip_001/00000008.png`, `gt/clip_001/00000009.png`, `lq/clip_001/00000005.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0093_lq.png) GT: ![gt](wizard_profile.trace/0093_gt.png)
- `9.86 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000001.png`, `gt/clip_000/00000002.png`, `gt/clip_000/00000003.png`, `gt/clip_000/00000004.png`, `gt/clip_000/00000005.png`, `lq/clip_000/00000001.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0094_lq.png) GT: ![gt](wizard_profile.trace/0094_gt.png)
- `9.92 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000003.png`, `gt/clip_001/00000004.png`, `gt/clip_001/00000005.png`, `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `lq/clip_001/00000003.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0095_lq.png) GT: ![gt](wizard_profile.trace/0095_gt.png)
- `10.35 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp0n1b240y/c/w916_6/GT/clip_000`
- `10.77 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp0n1b240y/c/w916_6/LQ/clip_000`
- `11.50 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 2 item(s) (0.73 s)
- `11.58 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000009.png`, `gt/clip_000/00000010.png`, `gt/clip_000/00000011.png`, `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `lq/clip_000/00000009.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0099_lq.png) GT: ![gt](wizard_profile.trace/0099_gt.png)
- `11.58 s` 🔎 source 854×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `11.66 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `gt/clip_000/00000017.png`, `gt/clip_000/00000018.png`, `lq/clip_000/00000014.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0101_lq.png) GT: ![gt](wizard_profile.trace/0101_gt.png)
- `11.74 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `gt/clip_001/00000015.png`, `gt/clip_001/00000016.png`, `lq/clip_001/00000012.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0102_lq.png) GT: ![gt](wizard_profile.trace/0102_gt.png)
- `11.81 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `gt/clip_000/00000017.png`, `gt/clip_000/00000018.png`, `gt/clip_000/00000019.png`, `lq/clip_000/00000015.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0103_lq.png) GT: ![gt](wizard_profile.trace/0103_gt.png)
- `11.89 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `gt/clip_001/00000008.png`, `gt/clip_001/00000009.png`, `gt/clip_001/00000010.png`, `lq/clip_001/00000006.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0104_lq.png) GT: ![gt](wizard_profile.trace/0104_gt.png)
- `11.97 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000005.png`, `gt/clip_000/00000006.png`, `gt/clip_000/00000007.png`, `gt/clip_000/00000008.png`, `gt/clip_000/00000009.png`, `lq/clip_000/00000005.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0105_lq.png) GT: ![gt](wizard_profile.trace/0105_gt.png)
- `12.05 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000014.png`, `gt/clip_001/00000015.png`, `gt/clip_001/00000016.png`, `gt/clip_001/00000017.png`, `gt/clip_001/00000018.png`, `lq/clip_001/00000014.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0106_lq.png) GT: ![gt](wizard_profile.trace/0106_gt.png)
- `12.12 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `gt/clip_000/00000017.png`, `lq/clip_000/00000013.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0107_lq.png) GT: ![gt](wizard_profile.trace/0107_gt.png)
- `12.20 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `gt/clip_001/00000015.png`, `lq/clip_001/00000011.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0108_lq.png) GT: ![gt](wizard_profile.trace/0108_gt.png)
- `12.24 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `12.24 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `12.25 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp0n1b240y/w/GT/clip_000`
- `12.25 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp0n1b240y/w/LQ/clip_000`
- `12.31 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 2 item(s) (0.06 s)
- `12.37 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 2 item(s) (0.06 s)
- `12.37 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `lq/clip_000/00000012.png` … (20 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0116_lq.png) GT: ![gt](wizard_profile.trace/0116_gt.png)
- `12.37 s` 🔎 draw 1: DDC read the frame numbers [13, 14, 15, 16, 17] in the delivered frames
- `12.37 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000015.png`, `gt/clip_001/00000016.png`, `gt/clip_001/00000017.png`, `gt/clip_001/00000018.png`, `gt/clip_001/00000019.png`, `lq/clip_001/00000015.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0118_lq.png) GT: ![gt](wizard_profile.trace/0118_gt.png)
- `12.38 s` 🔎 draw 2: DDC read the frame numbers [15, 16, 17, 18, 19] in the delivered frames
- `12.38 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000011.png`, `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `lq/clip_000/00000011.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0120_lq.png) GT: ![gt](wizard_profile.trace/0120_gt.png)
- `12.38 s` 🔎 draw 3: DDC read the frame numbers [11, 12, 13, 14, 15] in the delivered frames
- `12.39 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000003.png`, `gt/clip_001/00000004.png`, `gt/clip_001/00000005.png`, `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `lq/clip_001/00000003.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0122_lq.png) GT: ![gt](wizard_profile.trace/0122_gt.png)
- `12.39 s` 🔎 draw 4: DDC read the frame numbers [3, 4, 5, 6, 7] in the delivered frames
- `12.39 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000002.png`, `gt/clip_000/00000003.png`, `gt/clip_000/00000004.png`, `gt/clip_000/00000005.png`, `gt/clip_000/00000006.png`, `lq/clip_000/00000002.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0124_lq.png) GT: ![gt](wizard_profile.trace/0124_gt.png)
- `12.40 s` 🔎 draw 5: DDC read the frame numbers [2, 3, 4, 5, 6] in the delivered frames
- `12.40 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `gt/clip_001/00000015.png`, `lq/clip_001/00000011.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0126_lq.png) GT: ![gt](wizard_profile.trace/0126_gt.png)
- `12.40 s` 🔎 draw 6: DDC read the frame numbers [11, 12, 13, 14, 15] in the delivered frames
- `12.40 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000006.png`, `gt/clip_000/00000007.png`, `gt/clip_000/00000008.png`, `gt/clip_000/00000009.png`, `gt/clip_000/00000010.png`, `lq/clip_000/00000006.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0128_lq.png) GT: ![gt](wizard_profile.trace/0128_gt.png)
- `12.41 s` 🔎 draw 7: DDC read the frame numbers [6, 7, 8, 9, 10] in the delivered frames
- `12.41 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000008.png`, `gt/clip_001/00000009.png`, `gt/clip_001/00000010.png`, `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `lq/clip_001/00000008.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0130_lq.png) GT: ![gt](wizard_profile.trace/0130_gt.png)
- `12.41 s` 🔎 draw 8: DDC read the frame numbers [8, 9, 10, 11, 12] in the delivered frames
- `12.41 s` 📝 profile, window: 5 frame(s) per item; 7 distinct windows over 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `12.41 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `12.42 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp0n1b240y/i/GT/clip_000`
- `12.44 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp0n1b240y/i/LQ/clip_000`
- `12.50 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 2 item(s) (0.07 s)
- `12.51 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `gt/clip_000/00000016.png`, `lq/clip_000/00000012.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0138_lq.png) GT: ![gt](wizard_profile.trace/0138_gt.png)
- `12.51 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `12.51 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000015.png`, `gt/clip_001/00000016.png`, `gt/clip_001/00000017.png`, `gt/clip_001/00000018.png`, `gt/clip_001/00000019.png`, `lq/clip_001/00000015.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0140_lq.png) GT: ![gt](wizard_profile.trace/0140_gt.png)
- `12.51 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `12.52 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000011.png`, `gt/clip_000/00000012.png`, `gt/clip_000/00000013.png`, `gt/clip_000/00000014.png`, `gt/clip_000/00000015.png`, `lq/clip_000/00000011.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0142_lq.png) GT: ![gt](wizard_profile.trace/0142_gt.png)
- `12.52 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `12.52 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000003.png`, `gt/clip_001/00000004.png`, `gt/clip_001/00000005.png`, `gt/clip_001/00000006.png`, `gt/clip_001/00000007.png`, `lq/clip_001/00000003.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0144_lq.png) GT: ![gt](wizard_profile.trace/0144_gt.png)
- `12.52 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `12.52 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000002.png`, `gt/clip_000/00000003.png`, `gt/clip_000/00000004.png`, `gt/clip_000/00000005.png`, `gt/clip_000/00000006.png`, `lq/clip_000/00000002.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0146_lq.png) GT: ![gt](wizard_profile.trace/0146_gt.png)
- `12.53 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `12.53 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `gt/clip_001/00000013.png`, `gt/clip_001/00000014.png`, `gt/clip_001/00000015.png`, `lq/clip_001/00000011.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0148_lq.png) GT: ![gt](wizard_profile.trace/0148_gt.png)
- `12.53 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `12.53 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_000/00000006.png`, `gt/clip_000/00000007.png`, `gt/clip_000/00000008.png`, `gt/clip_000/00000009.png`, `gt/clip_000/00000010.png`, `lq/clip_000/00000006.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0150_lq.png) GT: ![gt](wizard_profile.trace/0150_gt.png)
- `12.53 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `12.54 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `gt/clip_001/00000008.png`, `gt/clip_001/00000009.png`, `gt/clip_001/00000010.png`, `gt/clip_001/00000011.png`, `gt/clip_001/00000012.png`, `lq/clip_001/00000008.png` … (10 files)
  - operations recorded: `data.py:<genexpr>` ×6, `data.py:<listcomp>` ×4, `random.randint` ×3, `data.py:ClipDataset.<listcomp>` ×2, `data.py:to_tensor` ×2, `numpy.stack` ×2, `numpy.ndarray.copy` ×2, `torch.from_numpy` ×2 … (13 functions)
  - input: ![lq](wizard_profile.trace/0152_lq.png) GT: ![gt](wizard_profile.trace/0152_gt.png)
- `12.54 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `12.54 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. input = 'stored' (from options.yml: datasets.train.dataroot_lq); frames = 5 (from options.yml: datasets.train.num_frame); patch = 128 (from options.yml: datasets.train.gt_size); window = 'moves' (from contract_wizard.yml); content = 'crop' (from contract_wizard.yml); value_range = [0, 1] (from contract_wizard.yml); channels = 3 (from contract_wizard.yml).


<a id="step-8"></a>
## 8. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `24.80 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `35.79 s` 📝 DDC ran the wizard again, in a separate process, with options.yml:datasets.train.num_frame = 2: finished
- `57.63 s` 📝 DDC ran the wizard again, in a separate process, with options.yml:datasets.train.gt_size = 64: finished
- `69.57 s` 📝 DDC ran the wizard again, in a separate process, with options.yml:datasets.train.use_hflip = False: finished

<a id="step-9"></a>
## 9. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `69.93 s` ✅ PASS · requirement:input: input: declared 'stored' (options.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
- `69.93 s` ✅ PASS · requirement:frames: frames: declared 5 (options.yml: datasets.train.num_frame); 5 frame(s) per item
- `69.93 s` ✅ PASS · requirement:patch: patch: declared 128 (options.yml: datasets.train.gt_size); all 6 stored sizes delivered as [128, 128]
- `69.93 s` ✅ PASS · requirement:window: window: declared 'moves' (contract_wizard.yml); 5 frame(s) per item; 7 distinct windows over 8 draws
- `69.93 s` ✅ PASS · requirement:content: content: declared 'crop' (contract_wizard.yml); the content arrives at its original scale: the loader crops it or passes it through whole
- `69.93 s` ✅ PASS · requirement:value_range: value_range: declared [0, 1] (contract_wizard.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]}
- `69.93 s` ✅ PASS · requirement:channels: channels: declared 3 (contract_wizard.yml); 3 channel(s)
- `69.93 s` ✅ PASS · follows:frames: options.yml: datasets.train.num_frame changed to 2: the delivery follows
- `69.93 s` ✅ PASS · follows:patch: options.yml: datasets.train.gt_size changed to 64: the delivery follows

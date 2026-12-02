# What DDC did, step by step: VideoFrameSequenceDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zDART/repo --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/dart/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/dart/results/rerun_1.17.1/wizard --follow-config -- python scripts/train.py +trainer.num_sanity_val_steps=0 '~logger'`, from `/path/to/zDART/repo`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 262.0 s: DDC wrote 30 fixture(s), called your loader's `build` 16 time(s) and `sample` 95 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 4 | [Profile · content scale](#step-4) | 20 | 10 | 50 |  |
| 5 | [Profile · frame window](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:patch`, ✅ PASS `requirement:frames`, ✅ PASS `follows:patch`, ✅ PASS `follows:frames` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `scripts/train.py +trainer.num_sanity_val_steps=0 ~logger` in /path/to/zDART/repo and stops it when the project creates the DataLoader of its training set, before any training step.

- `5.72 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `5.72 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zDART/repo/data/synthetic_eval/degraded (lq), /path/to/zDART/repo/data/synthetic_eval/gt (gt), /path/to/zDART/repo/data/REDS/train_sharp (gt)
- `32.23 s` 📝 the project created its training DataLoader: dataset VideoFrameSequenceDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `33.89 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `34.25 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpi27vea9a/s/GT/clip_000`
- `34.60 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpi27vea9a/s/LQ/clip_000`
- `35.37 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.77 s)
- `36.24 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-0.5294, 0.9922]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.87 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
- `36.24 s` 🔎 input: one frame [256, 256, 3], 7 frame(s), values from -0.365 to 0.906, 3 channel(s), channels identical
- `36.24 s` 🔎 GT: one frame [256, 256, 3], 7 frame(s), values from -1.0 to 1.0, 3 channel(s), channels identical

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `36.24 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `36.25 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpi27vea9a/o/GT/clip_000`
- `36.26 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpi27vea9a/o/LQ/clip_000`
- `36.47 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.21 s)
- `36.94 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 98, 118) float32 in [-1, 1]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.47 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×276, `numpy.clip` ×250, `absolute_degradation/scratches/film_scratch_generator.py:FilmScratchGenerator._get_noise_slice` ×70, `numpy.arange` ×66, `random.uniform` ×60, `numpy.array` ×46, `numpy.ndarray.clip` ×44, `numpy.ndarray.copy` ×39 … (184 functions)
- `36.94 s` 🔎 draw 1: 2322 calls recorded, 184 different functions
- `37.43 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 98, 118) float32 in [-0.8588, 0.7804]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.49 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×227, `numpy.clip` ×209, `random.uniform` ×75, `numpy.ndarray.copy` ×45, `pathlib.parent` ×42, `numpy.ndarray.clip` ×42, `pathlib.name` ×41, `numpy.arange` ×40 … (170 functions)
- `37.43 s` 🔎 draw 2: 1987 calls recorded, 170 different functions
- `37.86 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 98, 118) float32 in [-0.8275, 0.9451]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.43 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×244, `numpy.clip` ×218, `random.uniform` ×65, `numpy.array` ×54, `numpy.ndarray.clip` ×50, `numpy.arange` ×48, `numpy.ndarray.copy` ×42, `random.choice` ×35 … (170 functions)
- `37.86 s` 🔎 draw 3: 2168 calls recorded, 170 different functions
- `38.87 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 98, 118) float32 in [-0.5608, 1]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (1.01 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×298, `numpy.clip` ×254, `random.uniform` ×83, `pathlib.parent` ×64, `pathlib.name` ×63, `numpy.arange` ×61, `absolute_degradation/scratches/film_scratch_generator.py:FilmScratchGenerator._get_noise_slice` ×60, `numpy.ndarray.copy` ×47 … (176 functions)
- `38.87 s` 🔎 draw 4: 2484 calls recorded, 176 different functions
- `39.12 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 98, 118) float32 in [-0.6078, 0.6157]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.25 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×230, `numpy.clip` ×206, `numpy.arange` ×48, `numpy.ndarray.clip` ×47, `random.uniform` ×46, `numpy.ndarray.max` ×36, `numpy.ndarray.copy` ×35, `random.choice` ×31 … (169 functions)
- `39.12 s` 🔎 draw 5: 1855 calls recorded, 169 different functions
- `39.68 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 98, 118) float32 in [-0.3333, 0.9922]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.55 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.clip` ×230, `numpy.ndarray.astype` ×220, `random.uniform` ×70, `numpy.array` ×54, `numpy.ndarray.clip` ×48, `numpy.arange` ×48, `numpy.ndarray.copy` ×40, `random.choice` ×35 … (168 functions)
- `39.68 s` 🔎 draw 6: 2075 calls recorded, 168 different functions
- `40.35 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 98, 118) float32 in [-1, 1]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.68 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×286, `numpy.clip` ×236, `random.uniform` ×91, `pathlib.parent` ×74, `pathlib.name` ×73, `numpy.ndarray.copy` ×50, `numpy.arange` ×49, `random.choice` ×41 … (177 functions)
- `40.35 s` 🔎 draw 7: 2467 calls recorded, 177 different functions
- `40.56 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 98, 118) float32 in [-0.9059, 1]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.clip` ×211, `numpy.ndarray.astype` ×206, `random.uniform` ×61, `numpy.ndarray.clip` ×44, `numpy.arange` ×44, `numpy.ndarray.copy` ×37, `numpy.array` ×34, `random.randint` ×32 … (170 functions)
- `40.56 s` 🔎 draw 8: 1864 calls recorded, 170 different functions
- `41.10 s` ⬅️ DDC called sample(loader, 8) → input (7, 3, 98, 118) float32 in [-0.5608, 0.7961]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.54 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png`, `train_sharp/000/00000013.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×214, `numpy.clip` ×207, `random.uniform` ×58, `numpy.ndarray.clip` ×45, `numpy.arange` ×44, `numpy.ndarray.copy` ×37, `numpy.array` ×34, `random.choice` ×31 … (174 functions)
- `41.10 s` 🔎 draw 9: 1879 calls recorded, 174 different functions
- `41.77 s` ⬅️ DDC called sample(loader, 9) → input (7, 3, 98, 118) float32 in [-0.9608, 0.9373]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.67 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png`, `train_sharp/000/00000013.png`, `train_sharp/000/00000014.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×213, `numpy.clip` ×201, `random.uniform` ×68, `pathlib.parent` ×47, `pathlib.name` ×46, `numpy.ndarray.clip` ×45, `numpy.arange` ×40, `enum.<genexpr>` ×38 … (170 functions)
- `41.77 s` 🔎 draw 10: 1956 calls recorded, 170 different functions
- `42.68 s` ⬅️ DDC called sample(loader, 10) → input (7, 3, 118, 98) float32 in [-0.9373, 0.6706]; GT (7, 3, 118, 98) float32 in [0.0039, 0.0039] (0.91 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png`, `train_sharp/000/00000013.png`, `train_sharp/000/00000014.png`, `train_sharp/000/00000015.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×229, `numpy.clip` ×209, `random.uniform` ×103, `pathlib.parent` ×69, `pathlib.name` ×68, `numpy.ndarray.copy` ×50, `numpy.ndarray.clip` ×42, `random.choice` ×39 … (165 functions)
- `42.68 s` 🔎 draw 11: 2124 calls recorded, 165 different functions
- `43.26 s` ⬅️ DDC called sample(loader, 11) → input (7, 3, 118, 98) float32 in [-0.7882, 0.9216]; GT (7, 3, 118, 98) float32 in [0.0039, 0.0039] (0.58 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png`, `train_sharp/000/00000013.png`, `train_sharp/000/00000014.png`, `train_sharp/000/00000015.png`, `train_sharp/000/00000016.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `43.26 s` 🔎 draw 12: 2233 calls recorded, 169 different functions
- `43.28 s` 📝 profile, operators: the calls made by 6 of 51 functions ran in different orders: absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.apply_to_mask, absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.distort, absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.rebuild, absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.apply_to_mask, absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.distort, absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.rebuild

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `43.28 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `43.71 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpi27vea9a/c/w169_6/GT/clip_000`
- `44.15 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpi27vea9a/c/w169_6/LQ/clip_000`
- `45.04 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.89 s)
- `45.35 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.6078]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.31 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `45.67 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpi27vea9a/c/w169_12/GT/clip_000`
- `45.99 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpi27vea9a/c/w169_12/LQ/clip_000`
- `46.66 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.67 s)
- `47.49 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.84 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `47.49 s` 🔎 source 480×854, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `48.22 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.73 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `48.88 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.66 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `49.61 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.73 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `50.84 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (1.23 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `51.54 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-0.9686, 0.9765]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.69 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `53.04 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (1.51 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `53.57 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.53 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `54.27 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.69 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `54.59 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpi27vea9a/c/w43_6/GT/clip_000`
- `54.91 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpi27vea9a/c/w43_6/LQ/clip_000`
- `55.60 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.69 s)
- `56.47 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-0.9451, 0.8824]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.88 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `56.69 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpi27vea9a/c/w43_12/GT/clip_000`
- `56.91 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpi27vea9a/c/w43_12/LQ/clip_000`
- `57.45 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.55 s)
- `58.03 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.57 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `58.03 s` 🔎 source 480×640, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `58.46 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.43 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `59.00 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.55 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `59.46 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-0.9922, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.46 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `59.83 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.37 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `60.81 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.98 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `61.67 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.86 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `62.73 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-0.9922, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (1.06 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `63.27 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-0.9843, 0.9922]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.54 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `63.53 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpi27vea9a/c/w11_6/GT/clip_000`
- `63.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpi27vea9a/c/w11_6/LQ/clip_000`
- `64.36 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.57 s)
- `65.38 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.9686]; GT (7, 3, 256, 256) float32 in [-1, 1] (1.03 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `65.55 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpi27vea9a/c/w11_12/GT/clip_000`
- `65.70 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpi27vea9a/c/w11_12/LQ/clip_000`
- `66.16 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.46 s)
- `66.56 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.9451]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.40 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `66.56 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `67.19 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.62 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `67.68 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.49 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `68.83 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-0.8196, 0.5451]; GT (7, 3, 256, 256) float32 in [-1, 1] (1.16 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `69.73 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.90 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `70.20 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.47 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `70.82 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.62 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `71.63 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-0.9686, 0.5922]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.81 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `71.97 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.35 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `72.32 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpi27vea9a/c/w34_6/GT/clip_000`
- `72.66 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpi27vea9a/c/w34_6/LQ/clip_000`
- `73.35 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.69 s)
- `73.97 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.62 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `74.19 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpi27vea9a/c/w34_12/GT/clip_000`
- `74.40 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpi27vea9a/c/w34_12/LQ/clip_000`
- `74.94 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.54 s)
- `75.66 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.71 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `75.66 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `76.49 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.8196]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.83 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `77.09 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.60 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `77.44 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.35 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `77.79 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.34 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `78.18 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.39 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `78.63 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.46 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `79.24 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.61 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `80.21 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.96 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `80.66 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpi27vea9a/c/w916_6/GT/clip_000`
- `81.11 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpi27vea9a/c/w916_6/LQ/clip_000`
- `81.97 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.86 s)
- `83.03 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.9922]; GT (7, 3, 256, 256) float32 in [-1, 1] (1.06 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `83.33 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpi27vea9a/c/w916_12/GT/clip_000`
- `83.63 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpi27vea9a/c/w916_12/LQ/clip_000`
- `84.28 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.66 s)
- `85.09 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.81 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `85.09 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 19.8/12.1 px → scale across ×1.65, down ×0.61
- `85.79 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.69 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `86.16 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-0.9843, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.37 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `86.67 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-0.9686, 0.9529]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.51 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `87.66 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (1.00 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `88.84 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (1.18 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `89.65 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.81 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `90.38 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.72 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `91.00 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.63 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `91.16 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 1 of 5 probes arrive rotated (by 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `91.16 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `91.17 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpi27vea9a/w/GT/clip_000`
- `91.17 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpi27vea9a/w/LQ/clip_000`
- `91.37 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.20 s)
- `91.55 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 54, 34) float32 in [-1, -0.6941]; GT (7, 3, 54, 34) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `91.55 s` 🔎 draw 1: DDC read the frame numbers [0, 0, 1, 2, 3, 4, 5] in the delivered frames
- `91.94 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 34, 54) float32 in [-1, -0.8118]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.39 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `91.94 s` 🔎 draw 2: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6] in the delivered frames
- `92.19 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 34, 54) float32 in [-1, -0.4118]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `92.19 s` 🔎 draw 3: DDC read the frame numbers [1, 2, 3, 4, 5, 6, 7] in the delivered frames
- `92.71 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 54, 34) float32 in [-1, 0.8039]; GT (7, 3, 54, 34) float32 in [-1, 1] (0.52 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `92.71 s` 🔎 draw 4: DDC read the frame numbers [2, 3, 4, 5, 6, 7, 8] in the delivered frames
- `93.36 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 34, 54) float32 in [-1, -0.3569]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.65 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `93.36 s` 🔎 draw 5: DDC read the frame numbers [3, 4, 5, 6, 7, 8, 9] in the delivered frames
- `93.83 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 34, 54) float32 in [-0.9843, 0.9059]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.46 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `93.83 s` 🔎 draw 6: DDC read the frame numbers [4, 5, 6, 7, 8, 9, 10] in the delivered frames
- `94.18 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 54, 34) float32 in [-0.9843, 1]; GT (7, 3, 54, 34) float32 in [-1, 1] (0.35 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `94.18 s` 🔎 draw 7: DDC read the frame numbers [5, 6, 7, 8, 9, 10, 11] in the delivered frames
- `94.66 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 34, 54) float32 in [-1, 0.8353]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.48 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `94.66 s` 🔎 draw 8: DDC read the frame numbers [6, 7, 8, 9, 10, 11, 12] in the delivered frames
- `94.66 s` 📝 profile, window: 7 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `94.66 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `94.67 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpi27vea9a/i/GT/clip_000`
- `94.68 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpi27vea9a/i/LQ/clip_000`
- `94.89 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.21 s)
- `95.10 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 98, 118) float32 in [-0.3882, 0.8039]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `95.11 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `95.49 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 98, 118) float32 in [-0.7804, 0.8431]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.39 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `95.50 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `95.78 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 98, 118) float32 in [-1, 1]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.28 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `95.78 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `96.16 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 118, 98) float32 in [-0.8902, 0.898]; GT (7, 3, 118, 98) float32 in [0.0039, 0.0039] (0.38 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `96.16 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `96.61 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 98, 118) float32 in [-0.7255, 0.3725]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.45 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `96.61 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `96.98 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 98, 118) float32 in [-0.9294, 1]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.36 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `96.98 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `97.18 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 98, 118) float32 in [-0.3882, 0.5137]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `97.18 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `97.55 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 98, 118) float32 in [-1, 1]; GT (7, 3, 98, 118) float32 in [0.0039, 0.0039] (0.37 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `97.55 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `97.55 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `97.55 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpi27vea9a/r/GT/clip_000`
- `97.55 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpi27vea9a/r/LQ/clip_000`
- `97.55 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `97.75 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.20 s)
- `97.92 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 34, 54) float32 in [-1, 0.1843]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `98.26 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 34, 54) float32 in [-0.9843, -0.6941]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.35 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `98.75 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 34, 54) float32 in [-1, 0.0275]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.49 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `99.22 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 34, 54) float32 in [-1, 1]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.47 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `99.59 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 34, 54) float32 in [-1, 0.2706]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.37 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `99.98 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 34, 54) float32 in [-0.9922, -0.8118]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.39 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `100.47 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 34, 54) float32 in [-1, -0.3569]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.50 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `100.82 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 34, 54) float32 in [-0.9843, 0.5137]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.35 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `100.82 s` 🔎 run 1: fingerprint of the 8 items delivered: 7a551cb7dbe2c9d9
- `100.82 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `101.02 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoFrameSequenceDataset with 376 item(s) (0.20 s)
- `101.36 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 34, 54) float32 in [-1, 1]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.34 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `101.79 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 34, 54) float32 in [-1, 1]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.42 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `102.16 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 34, 54) float32 in [-1, 0.2784]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.38 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `102.47 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 34, 54) float32 in [-1, 1]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.30 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `103.10 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 34, 54) float32 in [-1, 1]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.64 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `103.29 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 34, 54) float32 in [-0.9765, -0.6392]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.19 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `103.67 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 34, 54) float32 in [-1, -0.6157]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.38 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `103.93 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 34, 54) float32 in [-1, -0.3255]; GT (7, 3, 34, 54) float32 in [-1, 1] (0.26 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×249, `numpy.clip` ×212, `random.uniform` ×84, `pathlib.parent` ×63, `pathlib.name` ×62, `numpy.ndarray.clip` ×47, `numpy.ndarray.copy` ×45, `numpy.arange` ×44 … (169 functions)
- `103.93 s` 🔎 run 2: fingerprint of the 8 items delivered: aac9c5f39344ef39
- `103.93 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back different: something in the loader draws at random outside the generators DDC fixes
- `103.95 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back different: something in the loader draws at random outside the generators DDC fixes; probable cause: albumentations, which keeps a random generator of its own, called by the loader

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. patch = 256 (from configs/train.yaml: data.crop_size); frames = 7 (from configs/train.yaml: data.num_frames).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `163.35 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `213.42 s` 📝 DDC ran the wizard again, in a separate process, with configs/train.yaml:data.crop_size = 128: finished
- `254.77 s` 📝 DDC ran the wizard again, in a separate process, with configs/train.yaml:data.num_frames = 3: finished
- `267.72 s` 📝 DDC ran the wizard again, in a separate process, with configs/train.yaml:data.preload = True: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `267.75 s` ✅ PASS · requirement:patch: patch: declared 256 (configs/train.yaml: data.crop_size); all 6 stored sizes delivered as [256, 256]
- `267.75 s` ✅ PASS · requirement:frames: frames: declared 7 (configs/train.yaml: data.num_frames); 7 frame(s) per item
- `267.75 s` ✅ PASS · follows:patch: configs/train.yaml: data.crop_size changed to 128: the delivery follows
- `267.75 s` ✅ PASS · follows:frames: configs/train.yaml: data.num_frames changed to 3: the delivery follows

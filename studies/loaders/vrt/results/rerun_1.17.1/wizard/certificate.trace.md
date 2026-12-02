# What DDC did, step by step: VideoRecurrentTrainDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zKAIR --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/vrt/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/vrt/results/rerun_1.17.1/wizard --follow-config -- python main_train_vrt.py --opt options/vrt/001_train_vrt_videosr_bi_reds_6frames.json`, from `/path/to/zKAIR`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 158.8 s: DDC wrote 30 fixture(s), called your loader's `build` 17 time(s) and `sample` 95 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:scale`, ✅ PASS `requirement:input`, ✅ PASS `requirement:frames`, ✅ PASS `requirement:patch`, ✅ PASS `requirement:rotation`, ✅ PASS `follows:scale`, ✅ PASS `follows:frames`, ✅ PASS `follows:patch`, ✅ PASS `follows:rotation` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `main_train_vrt.py --opt options/vrt/.ddc_wizard_001_train_vrt_videosr_bi_reds_6frames.json` in /path/to/zKAIR and stops it when the project creates the DataLoader of its training set, before any training step.

- `3.57 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `3.57 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zKAIR/trainsets/REDS/train_sharp_bicubic_with_val.lmdb (lq), /path/to/zKAIR/trainsets/REDS/train_sharp_bicubic_with_val (lq), /path/to/zKAIR/trainsets/REDS/train_sharp_with_val.lmdb (gt), /path/to/zKAIR/trainsets/REDS/train_sharp_with_val (gt), /path/to/zKAIR/testsets/REDS4/sharp_bicubic (lq), /path/to/zKAIR/testsets/REDS4/GT (gt)
- `4.10 s` 📝 the project created its training DataLoader: dataset VideoRecurrentTrainDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `4.11 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.46 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpb3_gcxk1/s/GT/clip_000`
- `4.82 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpb3_gcxk1/s/LQ/clip_000`
- `5.48 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.66 s)
- `5.53 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0.5922, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
- `5.53 s` 🔎 input: one frame [64, 64, 3], 6 frame(s), values from 0.592 to 1.0, 3 channel(s)
- `5.53 s` 🔎 GT: one frame [256, 256, 3], 6 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `5.53 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.53 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpb3_gcxk1/o/GT/clip_000`
- `5.54 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpb3_gcxk1/o/LQ/clip_000`
- `5.63 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.08 s)
- `5.72 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.09 s)
- `5.73 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.10 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (24 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×24, `utils/utils_video.py:HardDiskBackend.get` ×24, `utils/utils_video.py:imfrombytes` ×24, `numpy.frombuffer` ×24, `numpy.ndarray.astype` ×24, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `5.73 s` 🔎 draw 1: 203 calls recorded, 21 different functions
- `5.74 s` ⬅️ DDC called sample(loader, 1) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `5.74 s` 🔎 draw 2: 138 calls recorded, 21 different functions
- `5.75 s` ⬅️ DDC called sample(loader, 2) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `5.75 s` 🔎 draw 3: 138 calls recorded, 21 different functions
- `5.76 s` ⬅️ DDC called sample(loader, 3) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `5.76 s` 🔎 draw 4: 138 calls recorded, 21 different functions
- `5.76 s` ⬅️ DDC called sample(loader, 4) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `5.76 s` 🔎 draw 5: 138 calls recorded, 21 different functions
- `5.77 s` ⬅️ DDC called sample(loader, 5) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `5.77 s` 🔎 draw 6: 138 calls recorded, 21 different functions
- `5.78 s` ⬅️ DDC called sample(loader, 6) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (12 files)
  - operations recorded: `numpy.ndarray.transpose` ×24, `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12 … (21 functions)
- `5.78 s` 🔎 draw 7: 150 calls recorded, 21 different functions
- `5.79 s` ⬅️ DDC called sample(loader, 7) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `5.79 s` 🔎 draw 8: 138 calls recorded, 21 different functions
- `5.80 s` ⬅️ DDC called sample(loader, 8) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png`, `train_sharp_bicubic_with_val/000/00000010.png`, `train_sharp_with_val/000/00000010.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `5.80 s` 🔎 draw 9: 138 calls recorded, 21 different functions
- `5.81 s` ⬅️ DDC called sample(loader, 9) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png`, `train_sharp_bicubic_with_val/000/00000010.png`, `train_sharp_with_val/000/00000010.png`, `train_sharp_bicubic_with_val/000/00000011.png`, `train_sharp_with_val/000/00000011.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `5.81 s` 🔎 draw 10: 138 calls recorded, 21 different functions
- `5.82 s` ⬅️ DDC called sample(loader, 10) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000010.png`, `train_sharp_with_val/000/00000010.png`, `train_sharp_bicubic_with_val/000/00000011.png`, `train_sharp_with_val/000/00000011.png`, `train_sharp_bicubic_with_val/000/00000012.png`, `train_sharp_with_val/000/00000012.png` … (12 files)
  - operations recorded: `numpy.ndarray.transpose` ×24, `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12 … (21 functions)
- `5.82 s` 🔎 draw 11: 150 calls recorded, 21 different functions
- `5.83 s` ⬅️ DDC called sample(loader, 11) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000011.png`, `train_sharp_with_val/000/00000011.png`, `train_sharp_bicubic_with_val/000/00000012.png`, `train_sharp_with_val/000/00000012.png`, `train_sharp_bicubic_with_val/000/00000013.png`, `train_sharp_with_val/000/00000013.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `5.83 s` 🔎 draw 12: 138 calls recorded, 21 different functions
- `5.83 s` 📝 profile, operators: each of 3 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `5.83 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `6.23 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpb3_gcxk1/c/w169_6/GT/clip_000`
- `6.64 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpb3_gcxk1/c/w169_6/LQ/clip_000`
- `7.41 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.77 s)
- `7.46 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `7.74 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpb3_gcxk1/c/w169_12/GT/clip_000`
- `8.02 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpb3_gcxk1/c/w169_12/LQ/clip_000`
- `8.56 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.54 s)
- `8.60 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `8.60 s` 🔎 source 480×854, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `8.63 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `8.67 s` ⬅️ DDC called sample(loader, 1) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `8.71 s` ⬅️ DDC called sample(loader, 2) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `8.75 s` ⬅️ DDC called sample(loader, 3) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `8.79 s` ⬅️ DDC called sample(loader, 4) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `8.82 s` ⬅️ DDC called sample(loader, 5) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `8.86 s` ⬅️ DDC called sample(loader, 6) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `8.90 s` ⬅️ DDC called sample(loader, 7) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `9.19 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpb3_gcxk1/c/w43_6/GT/clip_000`
- `9.49 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpb3_gcxk1/c/w43_6/LQ/clip_000`
- `10.06 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.57 s)
- `10.10 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `10.30 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpb3_gcxk1/c/w43_12/GT/clip_000`
- `10.50 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpb3_gcxk1/c/w43_12/LQ/clip_000`
- `10.93 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.42 s)
- `10.96 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `10.96 s` 🔎 source 480×640, bars every 12/20 px: delivered 256×256, periods measured 19.8/12.1 px → scale across ×1.65, down ×0.61
- `10.99 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `11.02 s` ⬅️ DDC called sample(loader, 1) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `11.04 s` ⬅️ DDC called sample(loader, 2) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `11.08 s` ⬅️ DDC called sample(loader, 3) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `11.11 s` ⬅️ DDC called sample(loader, 4) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `11.14 s` ⬅️ DDC called sample(loader, 5) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `11.17 s` ⬅️ DDC called sample(loader, 6) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `11.20 s` ⬅️ DDC called sample(loader, 7) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `11.43 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpb3_gcxk1/c/w11_6/GT/clip_000`
- `11.67 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpb3_gcxk1/c/w11_6/LQ/clip_000`
- `12.12 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.45 s)
- `12.15 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `12.30 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpb3_gcxk1/c/w11_12/GT/clip_000`
- `12.45 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpb3_gcxk1/c/w11_12/LQ/clip_000`
- `12.78 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.34 s)
- `12.80 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `12.80 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `12.83 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `12.85 s` ⬅️ DDC called sample(loader, 1) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `12.87 s` ⬅️ DDC called sample(loader, 2) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `12.89 s` ⬅️ DDC called sample(loader, 3) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `12.92 s` ⬅️ DDC called sample(loader, 4) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `12.94 s` ⬅️ DDC called sample(loader, 5) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `12.97 s` ⬅️ DDC called sample(loader, 6) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `12.99 s` ⬅️ DDC called sample(loader, 7) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `13.30 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpb3_gcxk1/c/w34_6/GT/clip_000`
- `13.62 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpb3_gcxk1/c/w34_6/LQ/clip_000`
- `14.21 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.59 s)
- `14.24 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `14.45 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpb3_gcxk1/c/w34_12/GT/clip_000`
- `14.66 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpb3_gcxk1/c/w34_12/LQ/clip_000`
- `15.09 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.43 s)
- `15.12 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `15.12 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `15.15 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `15.18 s` ⬅️ DDC called sample(loader, 1) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `15.21 s` ⬅️ DDC called sample(loader, 2) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `15.24 s` ⬅️ DDC called sample(loader, 3) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `15.27 s` ⬅️ DDC called sample(loader, 4) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `15.30 s` ⬅️ DDC called sample(loader, 5) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `15.33 s` ⬅️ DDC called sample(loader, 6) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `15.36 s` ⬅️ DDC called sample(loader, 7) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `15.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpb3_gcxk1/c/w916_6/GT/clip_000`
- `16.20 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpb3_gcxk1/c/w916_6/LQ/clip_000`
- `16.96 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.76 s)
- `17.02 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `17.29 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpb3_gcxk1/c/w916_12/GT/clip_000`
- `17.56 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpb3_gcxk1/c/w916_12/LQ/clip_000`
- `18.11 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.55 s)
- `18.15 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.15 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `18.19 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.23 s` ⬅️ DDC called sample(loader, 1) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.27 s` ⬅️ DDC called sample(loader, 2) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.30 s` ⬅️ DDC called sample(loader, 3) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.34 s` ⬅️ DDC called sample(loader, 4) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.38 s` ⬅️ DDC called sample(loader, 5) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.42 s` ⬅️ DDC called sample(loader, 6) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.46 s` ⬅️ DDC called sample(loader, 7) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.59 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `18.59 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `18.60 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpb3_gcxk1/w/GT/clip_000`
- `18.60 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpb3_gcxk1/w/LQ/clip_000`
- `18.69 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.09 s)
- `18.69 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 0.0196]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.70 s` 🔎 draw 1: DDC read the frame numbers [0, 1, 2, 3, 4, 5] in the delivered frames
- `18.71 s` ⬅️ DDC called sample(loader, 1) → input (6, 3, 64, 64) float32 in [0, 0.0235]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.72 s` 🔎 draw 2: DDC read the frame numbers [1, 2, 3, 4, 5, 6] in the delivered frames
- `18.73 s` ⬅️ DDC called sample(loader, 2) → input (6, 3, 64, 64) float32 in [0, 0.0275]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.74 s` 🔎 draw 3: DDC read the frame numbers [2, 3, 4, 5, 6, 7] in the delivered frames
- `18.75 s` ⬅️ DDC called sample(loader, 3) → input (6, 3, 64, 64) float32 in [0, 0.0314]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.76 s` 🔎 draw 4: DDC read the frame numbers [3, 4, 5, 6, 7, 8] in the delivered frames
- `18.77 s` ⬅️ DDC called sample(loader, 4) → input (6, 3, 64, 64) float32 in [0, 0.0353]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.78 s` 🔎 draw 5: DDC read the frame numbers [4, 5, 6, 7, 8, 9] in the delivered frames
- `18.78 s` ⬅️ DDC called sample(loader, 5) → input (6, 3, 64, 64) float32 in [0, 0.0392]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.79 s` 🔎 draw 6: DDC read the frame numbers [5, 6, 7, 8, 9, 10] in the delivered frames
- `18.80 s` ⬅️ DDC called sample(loader, 6) → input (6, 3, 64, 64) float32 in [0, 0.0431]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.81 s` 🔎 draw 7: DDC read the frame numbers [6, 7, 8, 9, 10, 11] in the delivered frames
- `18.82 s` ⬅️ DDC called sample(loader, 7) → input (6, 3, 64, 64) float32 in [0, 0.0471]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.83 s` 🔎 draw 8: DDC read the frame numbers [7, 8, 9, 10, 11, 12] in the delivered frames
- `18.83 s` 📝 profile, window: 6 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `18.83 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `18.84 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpb3_gcxk1/i/GT/clip_000`
- `18.85 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpb3_gcxk1/i/LQ/clip_000`
- `18.95 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.10 s)
- `18.95 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.95 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `18.96 s` ⬅️ DDC called sample(loader, 1) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.96 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `18.97 s` ⬅️ DDC called sample(loader, 2) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.97 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `18.97 s` ⬅️ DDC called sample(loader, 3) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.97 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `18.98 s` ⬅️ DDC called sample(loader, 4) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.98 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `18.99 s` ⬅️ DDC called sample(loader, 5) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.99 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `18.99 s` ⬅️ DDC called sample(loader, 6) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `18.99 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `19.00 s` ⬅️ DDC called sample(loader, 7) → input (6, 3, 64, 64) float32 in [0, 1]; GT (6, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.00 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `19.00 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `19.00 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpb3_gcxk1/r/GT/clip_000`
- `19.01 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpb3_gcxk1/r/LQ/clip_000`
- `19.01 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `19.09 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.08 s)
- `19.10 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 0.0196]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.11 s` ⬅️ DDC called sample(loader, 1) → input (6, 3, 64, 64) float32 in [0, 0.0235]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.11 s` ⬅️ DDC called sample(loader, 2) → input (6, 3, 64, 64) float32 in [0, 0.0275]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.12 s` ⬅️ DDC called sample(loader, 3) → input (6, 3, 64, 64) float32 in [0, 0.0314]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.13 s` ⬅️ DDC called sample(loader, 4) → input (6, 3, 64, 64) float32 in [0, 0.0353]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.14 s` ⬅️ DDC called sample(loader, 5) → input (6, 3, 64, 64) float32 in [0, 0.0392]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.15 s` ⬅️ DDC called sample(loader, 6) → input (6, 3, 64, 64) float32 in [0, 0.0431]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.16 s` ⬅️ DDC called sample(loader, 7) → input (6, 3, 64, 64) float32 in [0, 0.0471]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.16 s` 🔎 run 1: fingerprint of the 8 items delivered: 1e2fbe9310c1978f
- `19.16 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `19.24 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.08 s)
- `19.25 s` ⬅️ DDC called sample(loader, 0) → input (6, 3, 64, 64) float32 in [0, 0.0196]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.26 s` ⬅️ DDC called sample(loader, 1) → input (6, 3, 64, 64) float32 in [0, 0.0235]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.27 s` ⬅️ DDC called sample(loader, 2) → input (6, 3, 64, 64) float32 in [0, 0.0275]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.28 s` ⬅️ DDC called sample(loader, 3) → input (6, 3, 64, 64) float32 in [0, 0.0314]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.29 s` ⬅️ DDC called sample(loader, 4) → input (6, 3, 64, 64) float32 in [0, 0.0353]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.29 s` ⬅️ DDC called sample(loader, 5) → input (6, 3, 64, 64) float32 in [0, 0.0392]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.30 s` ⬅️ DDC called sample(loader, 6) → input (6, 3, 64, 64) float32 in [0, 0.0431]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.31 s` ⬅️ DDC called sample(loader, 7) → input (6, 3, 64, 64) float32 in [0, 0.0471]; GT (6, 3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (12 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×12, `utils/utils_video.py:HardDiskBackend.get` ×12, `utils/utils_video.py:imfrombytes` ×12, `numpy.frombuffer` ×12, `numpy.ndarray.astype` ×12, `utils/utils_video.py:_augment` ×12, `utils/utils_video.py:_totensor` ×12, `numpy.ndarray.transpose` ×12 … (21 functions)
- `19.31 s` 🔎 run 2: fingerprint of the 8 items delivered: 1e2fbe9310c1978f
- `19.31 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 4 (from options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: scale); input = 'stored' (from options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.dataroot_lq); frames = 6 (from options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.num_frame); patch = 256 (from options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.gt_size); rotation = 'allowed' (from options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.use_rot).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `39.30 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `60.77 s` 📝 DDC ran the wizard again, in a separate process, with options/vrt/001_train_vrt_videosr_bi_reds_6frames.json:scale = 2: finished
- `80.41 s` 📝 DDC ran the wizard again, in a separate process, with options/vrt/001_train_vrt_videosr_bi_reds_6frames.json:datasets.train.num_frame = 3: finished
- `96.57 s` 📝 DDC ran the wizard again, in a separate process, with options/vrt/001_train_vrt_videosr_bi_reds_6frames.json:datasets.train.gt_size = 128: finished
- `117.46 s` 📝 DDC ran the wizard again, in a separate process, with options/vrt/001_train_vrt_videosr_bi_reds_6frames.json:datasets.train.use_rot = False: finished
- `122.21 s` 📝 DDC ran the wizard again, in a separate process, with options/vrt/001_train_vrt_videosr_bi_reds_6frames.json:datasets.train.test_mode = True: failed: IndexError: list index out of range
- `142.28 s` 📝 DDC ran the wizard again, in a separate process, with options/vrt/001_train_vrt_videosr_bi_reds_6frames.json:datasets.train.random_reverse = True: finished
- `162.32 s` 📝 DDC ran the wizard again, in a separate process, with options/vrt/001_train_vrt_videosr_bi_reds_6frames.json:datasets.train.use_hflip = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `162.35 s` ✅ PASS · requirement:scale: scale: declared 4 (options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: scale); target [256, 256], input [64, 64]
- `162.35 s` ✅ PASS · requirement:input: input: declared 'stored' (options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
- `162.35 s` ✅ PASS · requirement:frames: frames: declared 6 (options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.num_frame); 6 frame(s) per item
- `162.35 s` ✅ PASS · requirement:patch: patch: declared 256 (options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
- `162.35 s` ✅ PASS · requirement:rotation: rotation: declared 'allowed' (options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.use_rot); 3 of 5 probes rotated
- `162.35 s` ✅ PASS · follows:scale: options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: scale changed to 2: the delivery follows
- `162.35 s` ✅ PASS · follows:frames: options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.num_frame changed to 3: the delivery follows
- `162.35 s` ✅ PASS · follows:patch: options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.gt_size changed to 128: the delivery follows
- `162.35 s` ✅ PASS · follows:rotation: options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.use_rot changed to False: the delivery follows

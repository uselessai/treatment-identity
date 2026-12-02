# What DDC did, step by step: VideoRecurrentTrainDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zKAIR --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_video/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_video/results/rerun_1.17.1/wizard --follow-config -- python main_train_vrt.py --opt options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json`, from `/path/to/zKAIR`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 232.6 s: DDC wrote 30 fixture(s), called your loader's `build` 17 time(s) and `sample` 95 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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

DDC runs `main_train_vrt.py --opt options/rvrt/.ddc_wizard_001_train_rvrt_videosr_bi_reds_30frames.json` in /path/to/zKAIR and stops it when the project creates the DataLoader of its training set, before any training step.

- `3.54 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `3.54 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zKAIR/trainsets/REDS/train_sharp_bicubic_with_val.lmdb (lq), /path/to/zKAIR/trainsets/REDS/train_sharp_bicubic_with_val (lq), /path/to/zKAIR/trainsets/REDS/train_sharp_with_val.lmdb (gt), /path/to/zKAIR/trainsets/REDS/train_sharp_with_val (gt), /path/to/zKAIR/testsets/REDS4/sharp_bicubic (lq), /path/to/zKAIR/testsets/REDS4/GT (gt)
- `4.07 s` 📝 the project created its training DataLoader: dataset VideoRecurrentTrainDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `4.12 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.48 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmptf9wfr98/s/GT/clip_000`
- `4.84 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmptf9wfr98/s/LQ/clip_000`
- `5.50 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.66 s)
- `5.73 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0.5922, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.23 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
- `5.74 s` 🔎 input: one frame [64, 64, 3], 30 frame(s), values from 0.592 to 1.0, 3 channel(s)
- `5.74 s` 🔎 GT: one frame [256, 256, 3], 30 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `5.74 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.75 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmptf9wfr98/o/GT/clip_000`
- `5.76 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmptf9wfr98/o/LQ/clip_000`
- `5.84 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.09 s)
- `5.95 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.09 s)
- `6.00 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (120 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×120, `utils/utils_video.py:HardDiskBackend.get` ×120, `utils/utils_video.py:imfrombytes` ×120, `numpy.frombuffer` ×120, `numpy.ndarray.astype` ×120, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `6.00 s` 🔎 draw 1: 923 calls recorded, 21 different functions
- `6.05 s` ⬅️ DDC called sample(loader, 1) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `6.05 s` 🔎 draw 2: 618 calls recorded, 21 different functions
- `6.10 s` ⬅️ DDC called sample(loader, 2) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `6.10 s` 🔎 draw 3: 618 calls recorded, 21 different functions
- `6.15 s` ⬅️ DDC called sample(loader, 3) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `6.15 s` 🔎 draw 4: 618 calls recorded, 21 different functions
- `6.20 s` ⬅️ DDC called sample(loader, 4) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `6.20 s` 🔎 draw 5: 618 calls recorded, 21 different functions
- `6.25 s` ⬅️ DDC called sample(loader, 5) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `6.25 s` 🔎 draw 6: 618 calls recorded, 21 different functions
- `6.30 s` ⬅️ DDC called sample(loader, 6) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (60 files)
  - operations recorded: `numpy.ndarray.transpose` ×120, `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60 … (21 functions)
- `6.30 s` 🔎 draw 7: 678 calls recorded, 21 different functions
- `6.35 s` ⬅️ DDC called sample(loader, 7) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `6.35 s` 🔎 draw 8: 618 calls recorded, 21 different functions
- `6.40 s` ⬅️ DDC called sample(loader, 8) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png`, `train_sharp_bicubic_with_val/000/00000010.png`, `train_sharp_with_val/000/00000010.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `6.40 s` 🔎 draw 9: 618 calls recorded, 21 different functions
- `6.45 s` ⬅️ DDC called sample(loader, 9) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png`, `train_sharp_bicubic_with_val/000/00000010.png`, `train_sharp_with_val/000/00000010.png`, `train_sharp_bicubic_with_val/000/00000011.png`, `train_sharp_with_val/000/00000011.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `6.45 s` 🔎 draw 10: 618 calls recorded, 21 different functions
- `6.50 s` ⬅️ DDC called sample(loader, 10) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000010.png`, `train_sharp_with_val/000/00000010.png`, `train_sharp_bicubic_with_val/000/00000011.png`, `train_sharp_with_val/000/00000011.png`, `train_sharp_bicubic_with_val/000/00000012.png`, `train_sharp_with_val/000/00000012.png` … (60 files)
  - operations recorded: `numpy.ndarray.transpose` ×120, `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60 … (21 functions)
- `6.50 s` 🔎 draw 11: 678 calls recorded, 21 different functions
- `6.55 s` ⬅️ DDC called sample(loader, 11) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.05 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000011.png`, `train_sharp_with_val/000/00000011.png`, `train_sharp_bicubic_with_val/000/00000012.png`, `train_sharp_with_val/000/00000012.png`, `train_sharp_bicubic_with_val/000/00000013.png`, `train_sharp_with_val/000/00000013.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `6.55 s` 🔎 draw 12: 618 calls recorded, 21 different functions
- `6.55 s` 📝 profile, operators: each of 3 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `6.55 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `6.95 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmptf9wfr98/c/w169_6/GT/clip_000`
- `7.35 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmptf9wfr98/c/w169_6/LQ/clip_000`
- `8.12 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.77 s)
- `8.40 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.28 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `8.68 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmptf9wfr98/c/w169_12/GT/clip_000`
- `8.95 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmptf9wfr98/c/w169_12/LQ/clip_000`
- `9.49 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.54 s)
- `9.69 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `9.69 s` 🔎 source 480×854, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `9.89 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.19 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `10.08 s` ⬅️ DDC called sample(loader, 1) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `10.28 s` ⬅️ DDC called sample(loader, 2) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `10.49 s` ⬅️ DDC called sample(loader, 3) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `10.68 s` ⬅️ DDC called sample(loader, 4) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `10.88 s` ⬅️ DDC called sample(loader, 5) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `11.09 s` ⬅️ DDC called sample(loader, 6) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `11.28 s` ⬅️ DDC called sample(loader, 7) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `11.57 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmptf9wfr98/c/w43_6/GT/clip_000`
- `11.86 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmptf9wfr98/c/w43_6/LQ/clip_000`
- `12.43 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.57 s)
- `12.63 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `12.88 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmptf9wfr98/c/w43_12/GT/clip_000`
- `13.12 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmptf9wfr98/c/w43_12/LQ/clip_000`
- `13.54 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.42 s)
- `13.70 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `13.70 s` 🔎 source 480×640, bars every 12/20 px: delivered 256×256, periods measured 19.8/12.1 px → scale across ×1.65, down ×0.61
- `13.86 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `14.01 s` ⬅️ DDC called sample(loader, 1) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `14.16 s` ⬅️ DDC called sample(loader, 2) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `14.32 s` ⬅️ DDC called sample(loader, 3) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `14.48 s` ⬅️ DDC called sample(loader, 4) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `14.63 s` ⬅️ DDC called sample(loader, 5) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `14.79 s` ⬅️ DDC called sample(loader, 6) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `14.95 s` ⬅️ DDC called sample(loader, 7) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `15.19 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmptf9wfr98/c/w11_6/GT/clip_000`
- `15.45 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmptf9wfr98/c/w11_6/LQ/clip_000`
- `15.89 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.45 s)
- `16.06 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `16.22 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmptf9wfr98/c/w11_12/GT/clip_000`
- `16.36 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmptf9wfr98/c/w11_12/LQ/clip_000`
- `16.70 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.33 s)
- `16.81 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `16.82 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `16.93 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `17.06 s` ⬅️ DDC called sample(loader, 1) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `17.18 s` ⬅️ DDC called sample(loader, 2) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `17.30 s` ⬅️ DDC called sample(loader, 3) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.13 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `17.43 s` ⬅️ DDC called sample(loader, 4) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `17.55 s` ⬅️ DDC called sample(loader, 5) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.13 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `17.68 s` ⬅️ DDC called sample(loader, 6) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `17.80 s` ⬅️ DDC called sample(loader, 7) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `18.11 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmptf9wfr98/c/w34_6/GT/clip_000`
- `18.41 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmptf9wfr98/c/w34_6/LQ/clip_000`
- `18.98 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.57 s)
- `19.20 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.22 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `19.41 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmptf9wfr98/c/w34_12/GT/clip_000`
- `19.62 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmptf9wfr98/c/w34_12/LQ/clip_000`
- `20.05 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.43 s)
- `20.21 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `20.21 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `20.36 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `20.52 s` ⬅️ DDC called sample(loader, 1) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `20.68 s` ⬅️ DDC called sample(loader, 2) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `20.84 s` ⬅️ DDC called sample(loader, 3) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `21.00 s` ⬅️ DDC called sample(loader, 4) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `21.15 s` ⬅️ DDC called sample(loader, 5) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `21.31 s` ⬅️ DDC called sample(loader, 6) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `21.47 s` ⬅️ DDC called sample(loader, 7) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `21.88 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmptf9wfr98/c/w916_6/GT/clip_000`
- `22.29 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmptf9wfr98/c/w916_6/LQ/clip_000`
- `23.05 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.76 s)
- `23.32 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.27 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `23.59 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmptf9wfr98/c/w916_12/GT/clip_000`
- `23.86 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmptf9wfr98/c/w916_12/LQ/clip_000`
- `24.40 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.54 s)
- `24.61 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `24.61 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `24.81 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `25.01 s` ⬅️ DDC called sample(loader, 1) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `25.21 s` ⬅️ DDC called sample(loader, 2) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `25.42 s` ⬅️ DDC called sample(loader, 3) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `25.62 s` ⬅️ DDC called sample(loader, 4) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `25.82 s` ⬅️ DDC called sample(loader, 5) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `26.02 s` ⬅️ DDC called sample(loader, 6) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `26.23 s` ⬅️ DDC called sample(loader, 7) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `26.89 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `26.89 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `26.89 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmptf9wfr98/w/GT/clip_000`
- `26.89 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmptf9wfr98/w/LQ/clip_000`
- `26.98 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.09 s)
- `27.02 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 0.1137]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.08 s` 🔎 draw 1: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29] in the delivered frames
- `27.11 s` ⬅️ DDC called sample(loader, 1) → input (30, 3, 64, 64) float32 in [0, 0.1176]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.17 s` 🔎 draw 2: DDC read the frame numbers [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30] in the delivered frames
- `27.21 s` ⬅️ DDC called sample(loader, 2) → input (30, 3, 64, 64) float32 in [0, 0.1216]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.26 s` 🔎 draw 3: DDC read the frame numbers [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31] in the delivered frames
- `27.30 s` ⬅️ DDC called sample(loader, 3) → input (30, 3, 64, 64) float32 in [0, 0.1255]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.36 s` 🔎 draw 4: DDC read the frame numbers [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32] in the delivered frames
- `27.39 s` ⬅️ DDC called sample(loader, 4) → input (30, 3, 64, 64) float32 in [0, 0.1294]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.45 s` 🔎 draw 5: DDC read the frame numbers [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33] in the delivered frames
- `27.48 s` ⬅️ DDC called sample(loader, 5) → input (30, 3, 64, 64) float32 in [0, 0.1333]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.54 s` 🔎 draw 6: DDC read the frame numbers [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34] in the delivered frames
- `27.58 s` ⬅️ DDC called sample(loader, 6) → input (30, 3, 64, 64) float32 in [0, 0.1373]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.64 s` 🔎 draw 7: DDC read the frame numbers [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35] in the delivered frames
- `27.68 s` ⬅️ DDC called sample(loader, 7) → input (30, 3, 64, 64) float32 in [0, 0.1412]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.74 s` 🔎 draw 8: DDC read the frame numbers [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36] in the delivered frames
- `27.74 s` 📝 profile, window: 30 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `27.74 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `27.75 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmptf9wfr98/i/GT/clip_000`
- `27.76 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmptf9wfr98/i/LQ/clip_000`
- `27.87 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.11 s)
- `27.91 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.91 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `27.95 s` ⬅️ DDC called sample(loader, 1) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.95 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `27.99 s` ⬅️ DDC called sample(loader, 2) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `27.99 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `28.02 s` ⬅️ DDC called sample(loader, 3) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.03 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `28.06 s` ⬅️ DDC called sample(loader, 4) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.06 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `28.10 s` ⬅️ DDC called sample(loader, 5) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.10 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `28.14 s` ⬅️ DDC called sample(loader, 6) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.14 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `28.18 s` ⬅️ DDC called sample(loader, 7) → input (30, 3, 64, 64) float32 in [0, 1]; GT (30, 3, 256, 256) float32 in [0.502, 0.502] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.18 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `28.18 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `28.18 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmptf9wfr98/r/GT/clip_000`
- `28.19 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmptf9wfr98/r/LQ/clip_000`
- `28.19 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `28.27 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.09 s)
- `28.31 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 0.1137]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.36 s` ⬅️ DDC called sample(loader, 1) → input (30, 3, 64, 64) float32 in [0, 0.1176]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.41 s` ⬅️ DDC called sample(loader, 2) → input (30, 3, 64, 64) float32 in [0, 0.1216]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.45 s` ⬅️ DDC called sample(loader, 3) → input (30, 3, 64, 64) float32 in [0, 0.1255]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.50 s` ⬅️ DDC called sample(loader, 4) → input (30, 3, 64, 64) float32 in [0, 0.1294]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.54 s` ⬅️ DDC called sample(loader, 5) → input (30, 3, 64, 64) float32 in [0, 0.1333]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.59 s` ⬅️ DDC called sample(loader, 6) → input (30, 3, 64, 64) float32 in [0, 0.1373]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.64 s` ⬅️ DDC called sample(loader, 7) → input (30, 3, 64, 64) float32 in [0, 0.1412]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.65 s` 🔎 run 1: fingerprint of the 8 items delivered: 6970e3b808e5a46a
- `28.65 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `28.73 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 27000 item(s) (0.08 s)
- `28.77 s` ⬅️ DDC called sample(loader, 0) → input (30, 3, 64, 64) float32 in [0, 0.1137]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000000.png`, `train_sharp_with_val/000/00000000.png`, `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.82 s` ⬅️ DDC called sample(loader, 1) → input (30, 3, 64, 64) float32 in [0, 0.1176]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000001.png`, `train_sharp_with_val/000/00000001.png`, `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.87 s` ⬅️ DDC called sample(loader, 2) → input (30, 3, 64, 64) float32 in [0, 0.1216]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000002.png`, `train_sharp_with_val/000/00000002.png`, `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.91 s` ⬅️ DDC called sample(loader, 3) → input (30, 3, 64, 64) float32 in [0, 0.1255]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000003.png`, `train_sharp_with_val/000/00000003.png`, `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `28.96 s` ⬅️ DDC called sample(loader, 4) → input (30, 3, 64, 64) float32 in [0, 0.1294]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000004.png`, `train_sharp_with_val/000/00000004.png`, `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `29.00 s` ⬅️ DDC called sample(loader, 5) → input (30, 3, 64, 64) float32 in [0, 0.1333]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000005.png`, `train_sharp_with_val/000/00000005.png`, `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `29.05 s` ⬅️ DDC called sample(loader, 6) → input (30, 3, 64, 64) float32 in [0, 0.1373]; GT (30, 3, 256, 256) float32 in [0, 1] (0.04 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000006.png`, `train_sharp_with_val/000/00000006.png`, `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `29.10 s` ⬅️ DDC called sample(loader, 7) → input (30, 3, 64, 64) float32 in [0, 0.1412]; GT (30, 3, 256, 256) float32 in [0, 1] (0.03 s)
  - your loader opened (served from the fixture): `train_sharp_bicubic_with_val/000/00000007.png`, `train_sharp_with_val/000/00000007.png`, `train_sharp_bicubic_with_val/000/00000008.png`, `train_sharp_with_val/000/00000008.png`, `train_sharp_bicubic_with_val/000/00000009.png`, `train_sharp_with_val/000/00000009.png` … (60 files)
  - operations recorded: `utils/utils_video.py:FileClient.get` ×60, `utils/utils_video.py:HardDiskBackend.get` ×60, `utils/utils_video.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `utils/utils_video.py:_augment` ×60, `utils/utils_video.py:_totensor` ×60, `numpy.ndarray.transpose` ×60 … (21 functions)
- `29.11 s` 🔎 run 2: fingerprint of the 8 items delivered: 6970e3b808e5a46a
- `29.11 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 4 (from options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale); input = 'stored' (from options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataroot_lq); frames = 30 (from options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame); patch = 256 (from options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size); rotation = 'allowed' (from options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `58.86 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `92.28 s` 📝 DDC ran the wizard again, in a separate process, with options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json:scale = 2: finished
- `116.68 s` 📝 DDC ran the wizard again, in a separate process, with options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json:datasets.train.num_frame = 15: finished
- `141.77 s` 📝 DDC ran the wizard again, in a separate process, with options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json:datasets.train.gt_size = 128: finished
- `172.02 s` 📝 DDC ran the wizard again, in a separate process, with options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json:datasets.train.use_rot = False: finished
- `176.77 s` 📝 DDC ran the wizard again, in a separate process, with options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json:datasets.train.test_mode = True: failed: IndexError: list index out of range
- `206.41 s` 📝 DDC ran the wizard again, in a separate process, with options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json:datasets.train.random_reverse = True: finished
- `236.12 s` 📝 DDC ran the wizard again, in a separate process, with options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json:datasets.train.use_hflip = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `236.14 s` ✅ PASS · requirement:scale: scale: declared 4 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale); target [256, 256], input [64, 64]
- `236.14 s` ✅ PASS · requirement:input: input: declared 'stored' (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
- `236.14 s` ✅ PASS · requirement:frames: frames: declared 30 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame); 30 frame(s) per item
- `236.14 s` ✅ PASS · requirement:patch: patch: declared 256 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
- `236.14 s` ✅ PASS · requirement:rotation: rotation: declared 'allowed' (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot); 3 of 5 probes rotated
- `236.14 s` ✅ PASS · follows:scale: options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale changed to 2: the delivery follows
- `236.14 s` ✅ PASS · follows:frames: options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame changed to 15: the delivery follows
- `236.14 s` ✅ PASS · follows:patch: options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size changed to 128: the delivery follows
- `236.14 s` ✅ PASS · follows:rotation: options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot changed to False: the delivery follows

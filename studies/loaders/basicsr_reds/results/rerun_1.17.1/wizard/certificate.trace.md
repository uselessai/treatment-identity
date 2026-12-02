# What DDC did, step by step: REDSRecurrentDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zBasicSR --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/basicsr_reds/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/basicsr_reds/results/rerun_1.17.1/wizard --follow-config -- python basicsr/train.py -opt options/train/BasicVSR/train_BasicVSR_REDS.yml`, from `/path/to/zBasicSR`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 199.1 s: DDC wrote 30 fixture(s), called your loader's `build` 17 time(s) and `sample` 95 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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

DDC runs `basicsr/train.py -opt options/train/BasicVSR/train_BasicVSR_REDS.yml` in /path/to/zBasicSR and stops it when the project creates the DataLoader of its training set, before any training step.

- `2.41 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `2.41 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zBasicSR/datasets/REDS/train_sharp_bicubic/X4 (lq), /path/to/zBasicSR/datasets/REDS4/sharp_bicubic (lq), /path/to/zBasicSR/datasets/REDS/train_sharp (gt), /path/to/zBasicSR/datasets/REDS4/GT (gt)
- `4.70 s` 📝 the project created its training DataLoader: dataset REDSRecurrentDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `4.72 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.08 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpw6a7p08v/s/GT/clip_000`
- `5.43 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpw6a7p08v/s/LQ/clip_000`
- `6.12 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.69 s)
- `6.23 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0.5922, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.11 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
- `6.23 s` 🔎 input: one frame [64, 64, 3], 15 frame(s), values from 0.592 to 1.0, 3 channel(s)
- `6.23 s` 🔎 GT: one frame [256, 256, 3], 15 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `6.23 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `6.24 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpw6a7p08v/o/GT/clip_000`
- `6.25 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpw6a7p08v/o/LQ/clip_000`
- `6.35 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.10 s)
- `6.47 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.11 s)
- `6.50 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.15 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (60 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×60, `basicsr/utils/file_client.py:HardDiskBackend.get` ×60, `basicsr/utils/img_util.py:imfrombytes` ×60, `numpy.frombuffer` ×60, `numpy.ndarray.astype` ×60, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `6.50 s` 🔎 draw 1: 473 calls recorded, 22 different functions
- `6.53 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.03 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `6.53 s` 🔎 draw 2: 318 calls recorded, 22 different functions
- `6.55 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.03 s)
  - your loader opened (served from the fixture): `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `6.55 s` 🔎 draw 3: 318 calls recorded, 22 different functions
- `6.57 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `6.57 s` 🔎 draw 4: 318 calls recorded, 22 different functions
- `6.60 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `6.60 s` 🔎 draw 5: 318 calls recorded, 22 different functions
- `6.62 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `6.62 s` 🔎 draw 6: 318 calls recorded, 22 different functions
- `6.65 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.03 s)
  - your loader opened (served from the fixture): `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png` … (30 files)
  - operations recorded: `numpy.ndarray.transpose` ×60, `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30 … (22 functions)
- `6.65 s` 🔎 draw 7: 348 calls recorded, 22 different functions
- `6.67 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `6.67 s` 🔎 draw 8: 318 calls recorded, 22 different functions
- `6.69 s` ⬅️ DDC called sample(loader, 8) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png`, `X4/001/00000010.png`, `train_sharp/001/00000010.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `6.69 s` 🔎 draw 9: 318 calls recorded, 22 different functions
- `6.72 s` ⬅️ DDC called sample(loader, 9) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000009.png`, `train_sharp/001/00000009.png`, `X4/001/00000010.png`, `train_sharp/001/00000010.png`, `X4/001/00000011.png`, `train_sharp/001/00000011.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `6.72 s` 🔎 draw 10: 318 calls recorded, 22 different functions
- `6.74 s` ⬅️ DDC called sample(loader, 10) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.03 s)
  - your loader opened (served from the fixture): `X4/001/00000010.png`, `train_sharp/001/00000010.png`, `X4/001/00000011.png`, `train_sharp/001/00000011.png`, `X4/001/00000012.png`, `train_sharp/001/00000012.png` … (30 files)
  - operations recorded: `numpy.ndarray.transpose` ×60, `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30 … (22 functions)
- `6.74 s` 🔎 draw 11: 348 calls recorded, 22 different functions
- `6.77 s` ⬅️ DDC called sample(loader, 11) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000011.png`, `train_sharp/001/00000011.png`, `X4/001/00000012.png`, `train_sharp/001/00000012.png`, `X4/001/00000013.png`, `train_sharp/001/00000013.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `6.77 s` 🔎 draw 12: 318 calls recorded, 22 different functions
- `6.77 s` 📝 profile, operators: each of 3 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `6.77 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `7.17 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpw6a7p08v/c/w169_6/GT/clip_000`
- `7.57 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpw6a7p08v/c/w169_6/LQ/clip_000`
- `8.36 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.79 s)
- `8.51 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.14 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `8.79 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpw6a7p08v/c/w169_12/GT/clip_000`
- `9.06 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpw6a7p08v/c/w169_12/LQ/clip_000`
- `9.62 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.56 s)
- `9.72 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `9.72 s` 🔎 source 480×854, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `9.81 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `9.91 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `10.01 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `10.11 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `10.21 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `10.30 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `10.40 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `10.50 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `10.79 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpw6a7p08v/c/w43_6/GT/clip_000`
- `11.08 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpw6a7p08v/c/w43_6/LQ/clip_000`
- `11.67 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.59 s)
- `11.77 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `11.97 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpw6a7p08v/c/w43_12/GT/clip_000`
- `12.17 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpw6a7p08v/c/w43_12/LQ/clip_000`
- `12.62 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.44 s)
- `12.69 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `12.70 s` 🔎 source 480×640, bars every 12/20 px: delivered 256×256, periods measured 19.8/12.1 px → scale across ×1.65, down ×0.61
- `12.77 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `12.85 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `12.92 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `12.99 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `13.07 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `13.15 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `13.23 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `13.30 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `13.55 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpw6a7p08v/c/w11_6/GT/clip_000`
- `13.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpw6a7p08v/c/w11_6/LQ/clip_000`
- `14.25 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.47 s)
- `14.33 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `14.48 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpw6a7p08v/c/w11_12/GT/clip_000`
- `14.63 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpw6a7p08v/c/w11_12/LQ/clip_000`
- `14.99 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.36 s)
- `15.04 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `15.05 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `15.10 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `15.16 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `15.22 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `15.28 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `15.34 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `15.40 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `15.46 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `15.52 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.06 s)
  - your loader opened (served from the fixture): `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `15.84 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpw6a7p08v/c/w34_6/GT/clip_000`
- `16.14 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpw6a7p08v/c/w34_6/LQ/clip_000`
- `16.74 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.60 s)
- `16.84 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `17.05 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpw6a7p08v/c/w34_12/GT/clip_000`
- `17.25 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpw6a7p08v/c/w34_12/LQ/clip_000`
- `17.69 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.44 s)
- `17.77 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `17.77 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `17.84 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `17.92 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `18.00 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `18.08 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `18.15 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `18.23 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.07 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `18.31 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `18.39 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.08 s)
  - your loader opened (served from the fixture): `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `18.81 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpw6a7p08v/c/w916_6/GT/clip_000`
- `19.23 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpw6a7p08v/c/w916_6/LQ/clip_000`
- `20.00 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.77 s)
- `20.14 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.13 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `20.41 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpw6a7p08v/c/w916_12/GT/clip_000`
- `20.67 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpw6a7p08v/c/w916_12/LQ/clip_000`
- `21.23 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.56 s)
- `21.33 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `21.33 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `21.43 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `21.53 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `21.63 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `21.73 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `21.83 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `21.93 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.03 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.13 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.40 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `22.40 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `22.40 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpw6a7p08v/w/GT/clip_000`
- `22.40 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpw6a7p08v/w/LQ/clip_000`
- `22.51 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.11 s)
- `22.53 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 0.0549]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.56 s` 🔎 draw 1: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14] in the delivered frames
- `22.58 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) float32 in [0, 0.0588]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.61 s` 🔎 draw 2: DDC read the frame numbers [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] in the delivered frames
- `22.62 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) float32 in [0, 0.0627]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.65 s` 🔎 draw 3: DDC read the frame numbers [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16] in the delivered frames
- `22.67 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) float32 in [0, 0.0667]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.70 s` 🔎 draw 4: DDC read the frame numbers [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17] in the delivered frames
- `22.71 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) float32 in [0, 0.0706]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.75 s` 🔎 draw 5: DDC read the frame numbers [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18] in the delivered frames
- `22.76 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) float32 in [0, 0.0745]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.79 s` 🔎 draw 6: DDC read the frame numbers [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19] in the delivered frames
- `22.81 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) float32 in [0, 0.0784]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.84 s` 🔎 draw 7: DDC read the frame numbers [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20] in the delivered frames
- `22.86 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) float32 in [0, 0.0824]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `22.89 s` 🔎 draw 8: DDC read the frame numbers [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21] in the delivered frames
- `22.89 s` 📝 profile, window: 15 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `22.89 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `22.89 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpw6a7p08v/i/GT/clip_000`
- `22.91 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpw6a7p08v/i/LQ/clip_000`
- `23.02 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → REDSRecurrentDataset with 26600 item(s) (0.12 s)
- `23.04 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.04 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `23.06 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.06 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `23.08 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.08 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `23.09 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.09 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `23.11 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.11 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `23.13 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.13 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `23.15 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.15 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `23.17 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) float32 in [0, 1]; GT (15, 3, 256, 256) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.17 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `23.17 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `23.17 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpw6a7p08v/r/GT/clip_000`
- `23.17 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpw6a7p08v/r/LQ/clip_000`
- `23.17 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `23.28 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.10 s)
- `23.30 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 0.0549]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.32 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) float32 in [0, 0.0588]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.34 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) float32 in [0, 0.0627]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.37 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) float32 in [0, 0.0667]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.39 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) float32 in [0, 0.0706]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.41 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) float32 in [0, 0.0745]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.44 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) float32 in [0, 0.0784]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.46 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) float32 in [0, 0.0824]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.47 s` 🔎 run 1: fingerprint of the 8 items delivered: 82918f42c0a3c177
- `23.47 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `23.57 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSRecurrentDataset with 26600 item(s) (0.10 s)
- `23.59 s` ⬅️ DDC called sample(loader, 0) → input (15, 3, 64, 64) float32 in [0, 0.0549]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000000.png`, `train_sharp/001/00000000.png`, `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.61 s` ⬅️ DDC called sample(loader, 1) → input (15, 3, 64, 64) float32 in [0, 0.0588]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000001.png`, `train_sharp/001/00000001.png`, `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.64 s` ⬅️ DDC called sample(loader, 2) → input (15, 3, 64, 64) float32 in [0, 0.0627]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000002.png`, `train_sharp/001/00000002.png`, `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.66 s` ⬅️ DDC called sample(loader, 3) → input (15, 3, 64, 64) float32 in [0, 0.0667]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000003.png`, `train_sharp/001/00000003.png`, `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.68 s` ⬅️ DDC called sample(loader, 4) → input (15, 3, 64, 64) float32 in [0, 0.0706]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000004.png`, `train_sharp/001/00000004.png`, `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.70 s` ⬅️ DDC called sample(loader, 5) → input (15, 3, 64, 64) float32 in [0, 0.0745]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000005.png`, `train_sharp/001/00000005.png`, `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.73 s` ⬅️ DDC called sample(loader, 6) → input (15, 3, 64, 64) float32 in [0, 0.0784]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000006.png`, `train_sharp/001/00000006.png`, `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.75 s` ⬅️ DDC called sample(loader, 7) → input (15, 3, 64, 64) float32 in [0, 0.0824]; GT (15, 3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `X4/001/00000007.png`, `train_sharp/001/00000007.png`, `X4/001/00000008.png`, `train_sharp/001/00000008.png`, `X4/001/00000009.png`, `train_sharp/001/00000009.png` … (30 files)
  - operations recorded: `basicsr/utils/file_client.py:FileClient.get` ×30, `basicsr/utils/file_client.py:HardDiskBackend.get` ×30, `basicsr/utils/img_util.py:imfrombytes` ×30, `numpy.frombuffer` ×30, `numpy.ndarray.astype` ×30, `basicsr/data/transforms.py:_augment` ×30, `basicsr/utils/img_util.py:_totensor` ×30, `numpy.ndarray.transpose` ×30 … (22 functions)
- `23.76 s` 🔎 run 2: fingerprint of the 8 items delivered: 82918f42c0a3c177
- `23.76 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 4 (from options/train/BasicVSR/train_BasicVSR_REDS.yml: scale); input = 'stored' (from options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.dataroot_lq); frames = 15 (from options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.num_frame); patch = 256 (from options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.gt_size); rotation = 'allowed' (from options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_rot).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `46.35 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `71.26 s` 📝 DDC ran the wizard again, in a separate process, with options/train/BasicVSR/train_BasicVSR_REDS.yml:scale = 2: finished
- `91.65 s` 📝 DDC ran the wizard again, in a separate process, with options/train/BasicVSR/train_BasicVSR_REDS.yml:datasets.train.num_frame = 7: finished
- `110.21 s` 📝 DDC ran the wizard again, in a separate process, with options/train/BasicVSR/train_BasicVSR_REDS.yml:datasets.train.gt_size = 128: finished
- `133.70 s` 📝 DDC ran the wizard again, in a separate process, with options/train/BasicVSR/train_BasicVSR_REDS.yml:datasets.train.use_rot = False: finished
- `156.28 s` 📝 DDC ran the wizard again, in a separate process, with options/train/BasicVSR/train_BasicVSR_REDS.yml:datasets.train.test_mode = True: finished
- `178.86 s` 📝 DDC ran the wizard again, in a separate process, with options/train/BasicVSR/train_BasicVSR_REDS.yml:datasets.train.random_reverse = True: finished
- `201.44 s` 📝 DDC ran the wizard again, in a separate process, with options/train/BasicVSR/train_BasicVSR_REDS.yml:datasets.train.use_hflip = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `201.47 s` ✅ PASS · requirement:scale: scale: declared 4 (options/train/BasicVSR/train_BasicVSR_REDS.yml: scale); target [256, 256], input [64, 64]
- `201.47 s` ✅ PASS · requirement:input: input: declared 'stored' (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
- `201.47 s` ✅ PASS · requirement:frames: frames: declared 15 (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.num_frame); 15 frame(s) per item
- `201.47 s` ✅ PASS · requirement:patch: patch: declared 256 (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
- `201.47 s` ✅ PASS · requirement:rotation: rotation: declared 'allowed' (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_rot); 3 of 5 probes rotated
- `201.47 s` ✅ PASS · follows:scale: options/train/BasicVSR/train_BasicVSR_REDS.yml: scale changed to 2: the delivery follows
- `201.47 s` ✅ PASS · follows:frames: options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.num_frame changed to 7: the delivery follows
- `201.47 s` ✅ PASS · follows:patch: options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.gt_size changed to 128: the delivery follows
- `201.47 s` ✅ PASS · follows:rotation: options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_rot changed to False: the delivery follows

# What DDC did, step by step: PairedImageDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/NAFNet --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/nafnet/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/nafnet/results/rerun_1.17.1/wizard --follow-config -- python basicsr/train.py -opt options/train/REDS/NAFNet-width64.yml`, from `/path/to/NAFNet`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 55.4 s: DDC wrote 30 fixture(s), called your loader's `build` 16 time(s) and `sample` 95 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:scale`, ✅ PASS `requirement:input`, ✅ PASS `requirement:patch`, ✅ PASS `requirement:rotation`, ✅ PASS `follows:patch`, ✅ PASS `follows:rotation` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `basicsr/train.py -opt options/train/REDS/.ddc_wizard_NAFNet-width64.yml` in /path/to/NAFNet and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.60 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.60 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/NAFNet/datasets/REDS/train/train_blur_jpeg (lq), /path/to/NAFNet/datasets/REDS/train/train_sharp (gt)
- `1.02 s` 📝 the project created its training DataLoader: dataset PairedImageDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.02 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.38 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp28p01tye/s/GT/clip_000`
- `1.74 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp28p01tye/s/LQ/clip_000`
- `2.40 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.66 s)
- `2.41 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
- `2.41 s` 🔎 input: one frame [256, 256, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `2.41 s` 🔎 GT: one frame [256, 256, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.41 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.42 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp28p01tye/o/GT/clip_000`
- `2.43 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp28p01tye/o/LQ/clip_000`
- `2.52 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.09 s)
- `2.52 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `numpy.ndarray.transpose` ×4, `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2 … (20 functions)
- `2.52 s` 🔎 draw 1: 37 calls recorded, 20 different functions
- `2.52 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000014.png`, `train/train_blur_jpeg/00000014.png`
  - operations recorded: `numpy.ndarray.transpose` ×4, `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2 … (20 functions)
- `2.52 s` 🔎 draw 2: 37 calls recorded, 20 different functions
- `2.52 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000013.png`, `train/train_blur_jpeg/00000013.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `2.52 s` 🔎 draw 3: 35 calls recorded, 20 different functions
- `2.53 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000012.png`, `train/train_blur_jpeg/00000012.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `2.53 s` 🔎 draw 4: 35 calls recorded, 20 different functions
- `2.53 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000011.png`, `train/train_blur_jpeg/00000011.png`
  - operations recorded: `numpy.ndarray.transpose` ×4, `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2 … (20 functions)
- `2.53 s` 🔎 draw 5: 37 calls recorded, 20 different functions
- `2.53 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000010.png`, `train/train_blur_jpeg/00000010.png`
  - operations recorded: `numpy.ndarray.transpose` ×4, `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2 … (20 functions)
- `2.53 s` 🔎 draw 6: 37 calls recorded, 20 different functions
- `2.53 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000009.png`, `train/train_blur_jpeg/00000009.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `2.53 s` 🔎 draw 7: 35 calls recorded, 20 different functions
- `2.53 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000008.png`, `train/train_blur_jpeg/00000008.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `2.53 s` 🔎 draw 8: 35 calls recorded, 20 different functions
- `2.54 s` ⬅️ DDC called sample(loader, 8) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000007.png`, `train/train_blur_jpeg/00000007.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `2.54 s` 🔎 draw 9: 35 calls recorded, 20 different functions
- `2.54 s` ⬅️ DDC called sample(loader, 9) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000006.png`, `train/train_blur_jpeg/00000006.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `2.54 s` 🔎 draw 10: 35 calls recorded, 20 different functions
- `2.54 s` ⬅️ DDC called sample(loader, 10) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000005.png`, `train/train_blur_jpeg/00000005.png`
  - operations recorded: `numpy.ndarray.transpose` ×4, `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2 … (20 functions)
- `2.54 s` 🔎 draw 11: 37 calls recorded, 20 different functions
- `2.54 s` ⬅️ DDC called sample(loader, 11) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000004.png`, `train/train_blur_jpeg/00000004.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `2.54 s` 🔎 draw 12: 35 calls recorded, 20 different functions
- `2.54 s` 📝 profile, operators: each of 3 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.54 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.93 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp28p01tye/c/w169_6/GT/clip_000`
- `3.32 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp28p01tye/c/w169_6/LQ/clip_000`
- `4.08 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.76 s)
- `4.10 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `4.40 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp28p01tye/c/w169_12/GT/clip_000`
- `4.69 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp28p01tye/c/w169_12/LQ/clip_000`
- `5.25 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.55 s)
- `5.26 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `5.26 s` 🔎 source 480×854, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `5.27 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `5.28 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000014.png`, `train/train_blur_jpeg/00000014.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `5.29 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000013.png`, `train/train_blur_jpeg/00000013.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `5.31 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000012.png`, `train/train_blur_jpeg/00000012.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `5.32 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000011.png`, `train/train_blur_jpeg/00000011.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `5.33 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000010.png`, `train/train_blur_jpeg/00000010.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `5.34 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000009.png`, `train/train_blur_jpeg/00000009.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `5.35 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000008.png`, `train/train_blur_jpeg/00000008.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `5.64 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp28p01tye/c/w43_6/GT/clip_000`
- `5.93 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp28p01tye/c/w43_6/LQ/clip_000`
- `6.52 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.59 s)
- `6.54 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `6.74 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp28p01tye/c/w43_12/GT/clip_000`
- `6.94 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp28p01tye/c/w43_12/LQ/clip_000`
- `7.36 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.42 s)
- `7.37 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `7.37 s` 🔎 source 480×640, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `7.38 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `7.39 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000014.png`, `train/train_blur_jpeg/00000014.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `7.40 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000013.png`, `train/train_blur_jpeg/00000013.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `7.40 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000012.png`, `train/train_blur_jpeg/00000012.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `7.41 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000011.png`, `train/train_blur_jpeg/00000011.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `7.42 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000010.png`, `train/train_blur_jpeg/00000010.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `7.43 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000009.png`, `train/train_blur_jpeg/00000009.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `7.44 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000008.png`, `train/train_blur_jpeg/00000008.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `7.68 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp28p01tye/c/w11_6/GT/clip_000`
- `7.93 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp28p01tye/c/w11_6/LQ/clip_000`
- `8.38 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.46 s)
- `8.39 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `8.54 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp28p01tye/c/w11_12/GT/clip_000`
- `8.69 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp28p01tye/c/w11_12/LQ/clip_000`
- `9.03 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.34 s)
- `9.04 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `9.04 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `9.04 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `9.05 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000014.png`, `train/train_blur_jpeg/00000014.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `9.06 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000013.png`, `train/train_blur_jpeg/00000013.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `9.06 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000012.png`, `train/train_blur_jpeg/00000012.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `9.07 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000011.png`, `train/train_blur_jpeg/00000011.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `9.08 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000010.png`, `train/train_blur_jpeg/00000010.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `9.08 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000009.png`, `train/train_blur_jpeg/00000009.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `9.09 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000008.png`, `train/train_blur_jpeg/00000008.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `9.41 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp28p01tye/c/w34_6/GT/clip_000`
- `9.73 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp28p01tye/c/w34_6/LQ/clip_000`
- `10.31 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.58 s)
- `10.32 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `10.53 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp28p01tye/c/w34_12/GT/clip_000`
- `10.73 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp28p01tye/c/w34_12/LQ/clip_000`
- `11.15 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.42 s)
- `11.16 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `11.16 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `11.17 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `11.18 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000014.png`, `train/train_blur_jpeg/00000014.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `11.19 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000013.png`, `train/train_blur_jpeg/00000013.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `11.20 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000012.png`, `train/train_blur_jpeg/00000012.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `11.21 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000011.png`, `train/train_blur_jpeg/00000011.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `11.21 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000010.png`, `train/train_blur_jpeg/00000010.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `11.22 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000009.png`, `train/train_blur_jpeg/00000009.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `11.23 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000008.png`, `train/train_blur_jpeg/00000008.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `11.65 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp28p01tye/c/w916_6/GT/clip_000`
- `12.06 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp28p01tye/c/w916_6/LQ/clip_000`
- `12.81 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.75 s)
- `12.83 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `13.10 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp28p01tye/c/w916_12/GT/clip_000`
- `13.37 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp28p01tye/c/w916_12/LQ/clip_000`
- `13.91 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.54 s)
- `13.92 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `13.93 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `13.94 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `13.95 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000014.png`, `train/train_blur_jpeg/00000014.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `13.96 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000013.png`, `train/train_blur_jpeg/00000013.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `13.97 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000012.png`, `train/train_blur_jpeg/00000012.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `13.98 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000011.png`, `train/train_blur_jpeg/00000011.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `13.99 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000010.png`, `train/train_blur_jpeg/00000010.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.00 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000009.png`, `train/train_blur_jpeg/00000009.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.01 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000008.png`, `train/train_blur_jpeg/00000008.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.12 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `14.12 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.12 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp28p01tye/w/GT/clip_000`
- `14.13 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp28p01tye/w/LQ/clip_000`
- `14.22 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.09 s)
- `14.22 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.22 s` 🔎 draw 1: DDC read the frame numbers [15] in the delivered frames
- `14.22 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000014.png`, `train/train_blur_jpeg/00000014.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.22 s` 🔎 draw 2: DDC read the frame numbers [14] in the delivered frames
- `14.22 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000013.png`, `train/train_blur_jpeg/00000013.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.23 s` 🔎 draw 3: DDC read the frame numbers [13] in the delivered frames
- `14.23 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000012.png`, `train/train_blur_jpeg/00000012.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.23 s` 🔎 draw 4: DDC read the frame numbers [12] in the delivered frames
- `14.23 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000011.png`, `train/train_blur_jpeg/00000011.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.23 s` 🔎 draw 5: DDC read the frame numbers [11] in the delivered frames
- `14.23 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000010.png`, `train/train_blur_jpeg/00000010.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.23 s` 🔎 draw 6: DDC read the frame numbers [10] in the delivered frames
- `14.24 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000009.png`, `train/train_blur_jpeg/00000009.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.24 s` 🔎 draw 7: DDC read the frame numbers [9] in the delivered frames
- `14.24 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000008.png`, `train/train_blur_jpeg/00000008.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.24 s` 🔎 draw 8: DDC read the frame numbers [8] in the delivered frames
- `14.24 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `14.24 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.25 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp28p01tye/i/GT/clip_000`
- `14.26 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp28p01tye/i/LQ/clip_000`
- `14.36 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → PairedImageDataset with 16 item(s) (0.10 s)
- `14.36 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.36 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.36 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000014.png`, `train/train_blur_jpeg/00000014.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.36 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.36 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000013.png`, `train/train_blur_jpeg/00000013.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.36 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.36 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000012.png`, `train/train_blur_jpeg/00000012.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.36 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.36 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000011.png`, `train/train_blur_jpeg/00000011.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.36 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.37 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000010.png`, `train/train_blur_jpeg/00000010.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.37 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.37 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000009.png`, `train/train_blur_jpeg/00000009.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.37 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.37 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000008.png`, `train/train_blur_jpeg/00000008.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.37 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.37 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `14.37 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp28p01tye/r/GT/clip_000`
- `14.37 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp28p01tye/r/LQ/clip_000`
- `14.37 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.46 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.08 s)
- `14.46 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.46 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000014.png`, `train/train_blur_jpeg/00000014.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.46 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000013.png`, `train/train_blur_jpeg/00000013.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.46 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000012.png`, `train/train_blur_jpeg/00000012.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.46 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000011.png`, `train/train_blur_jpeg/00000011.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.47 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000010.png`, `train/train_blur_jpeg/00000010.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.47 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000009.png`, `train/train_blur_jpeg/00000009.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.47 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000008.png`, `train/train_blur_jpeg/00000008.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.47 s` 🔎 run 1: fingerprint of the 8 items delivered: e89bc37e86b7cd49
- `14.47 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.55 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 16 item(s) (0.08 s)
- `14.55 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000015.png`, `train/train_blur_jpeg/00000015.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.55 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000014.png`, `train/train_blur_jpeg/00000014.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.55 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000013.png`, `train/train_blur_jpeg/00000013.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.56 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000012.png`, `train/train_blur_jpeg/00000012.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.56 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000011.png`, `train/train_blur_jpeg/00000011.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.56 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000010.png`, `train/train_blur_jpeg/00000010.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.56 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000009.png`, `train/train_blur_jpeg/00000009.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.56 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/train_sharp/00000008.png`, `train/train_blur_jpeg/00000008.png`
  - operations recorded: `basicsr/data/transforms.py:<listcomp>` ×3, `random.Random.random` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `random.randint` ×2 … (20 functions)
- `14.56 s` 🔎 run 2: fingerprint of the 8 items delivered: e89bc37e86b7cd49
- `14.56 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 1 (from options/train/REDS/NAFNet-width64.yml: scale); input = 'stored' (from options/train/REDS/NAFNet-width64.yml: datasets.train.dataroot_lq); patch = 256 (from options/train/REDS/NAFNet-width64.yml: datasets.train.gt_size); rotation = 'allowed' (from options/train/REDS/NAFNet-width64.yml: datasets.train.use_rot).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `29.36 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `40.37 s` 📝 DDC ran the wizard again, in a separate process, with options/train/REDS/NAFNet-width64.yml:datasets.train.gt_size = 128: finished
- `55.93 s` 📝 DDC ran the wizard again, in a separate process, with options/train/REDS/NAFNet-width64.yml:datasets.train.use_rot = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `55.97 s` ✅ PASS · requirement:scale: scale: declared 1 (options/train/REDS/NAFNet-width64.yml: scale); target [256, 256], input [256, 256]
- `55.97 s` ✅ PASS · requirement:input: input: declared 'stored' (options/train/REDS/NAFNet-width64.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
- `55.97 s` ✅ PASS · requirement:patch: patch: declared 256 (options/train/REDS/NAFNet-width64.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
- `55.97 s` ✅ PASS · requirement:rotation: rotation: declared 'allowed' (options/train/REDS/NAFNet-width64.yml: datasets.train.use_rot); 3 of 5 probes rotated
- `55.97 s` ✅ PASS · follows:patch: options/train/REDS/NAFNet-width64.yml: datasets.train.gt_size changed to 128: the delivery follows
- `55.97 s` ✅ PASS · follows:rotation: options/train/REDS/NAFNet-width64.yml: datasets.train.use_rot changed to False: the delivery follows

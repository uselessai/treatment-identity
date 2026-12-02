# What DDC did, step by step: Dataset_PairedImage

Run with `python -m treatment_identity.wizard --cwd /path/to/zRestormer --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/restormer/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/restormer/results/rerun_1.17.1/wizard --follow-config -- python basicsr/train.py -opt Deraining/Options/Deraining_Restormer.yml`, from `/path/to/zRestormer`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 42.3 s: DDC wrote 20 fixture(s), called your loader's `build` 11 time(s) and `sample` 90 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:scale`, ✅ PASS `requirement:input`, ✅ PASS `requirement:patch`, ✅ PASS `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `basicsr/train.py -opt Deraining/Options/Deraining_Restormer.yml` in /path/to/zRestormer and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.60 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.60 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zRestormer/Deraining/Datasets/test/Rain100L/target (gt), /path/to/zRestormer/Deraining/Datasets/train/Rain13K/target (gt), /path/to/zRestormer/Deraining/Datasets/test/Rain100L/input (lq), /path/to/zRestormer/Deraining/Datasets/train/Rain13K/input (lq)
- `1.02 s` 📝 the project created its training DataLoader: dataset Dataset_PairedImage; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.02 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.38 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp3whm9ctg/s/GT/clip_000`
- `1.74 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp3whm9ctg/s/LQ/clip_000`
- `2.40 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.66 s)
- `2.42 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
- `2.42 s` 🔎 input: one frame [384, 384, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `2.42 s` 🔎 GT: one frame [384, 384, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.42 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.42 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp3whm9ctg/o/GT/clip_000`
- `2.43 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp3whm9ctg/o/LQ/clip_000`
- `2.52 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.09 s)
- `2.54 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (20 functions)
- `2.54 s` 🔎 draw 1: 34 calls recorded, 20 different functions
- `2.55 s` ⬅️ DDC called sample(loader, 1) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000014.png`, `Rain13K/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.55 s` 🔎 draw 2: 36 calls recorded, 21 different functions
- `2.55 s` ⬅️ DDC called sample(loader, 2) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000013.png`, `Rain13K/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `2.55 s` 🔎 draw 3: 38 calls recorded, 22 different functions
- `2.55 s` ⬅️ DDC called sample(loader, 3) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000012.png`, `Rain13K/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.55 s` 🔎 draw 4: 36 calls recorded, 21 different functions
- `2.56 s` ⬅️ DDC called sample(loader, 4) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000011.png`, `Rain13K/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.56 s` 🔎 draw 5: 36 calls recorded, 21 different functions
- `2.56 s` ⬅️ DDC called sample(loader, 5) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000010.png`, `Rain13K/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.56 s` 🔎 draw 6: 36 calls recorded, 21 different functions
- `2.56 s` ⬅️ DDC called sample(loader, 6) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000009.png`, `Rain13K/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `2.56 s` 🔎 draw 7: 38 calls recorded, 22 different functions
- `2.56 s` ⬅️ DDC called sample(loader, 7) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000008.png`, `Rain13K/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.56 s` 🔎 draw 8: 36 calls recorded, 21 different functions
- `2.57 s` ⬅️ DDC called sample(loader, 8) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000007.png`, `Rain13K/input/00000007.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `2.57 s` 🔎 draw 9: 38 calls recorded, 22 different functions
- `2.57 s` ⬅️ DDC called sample(loader, 9) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000006.png`, `Rain13K/input/00000006.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (20 functions)
- `2.57 s` 🔎 draw 10: 34 calls recorded, 20 different functions
- `2.57 s` ⬅️ DDC called sample(loader, 10) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000005.png`, `Rain13K/input/00000005.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.57 s` 🔎 draw 11: 36 calls recorded, 21 different functions
- `2.58 s` ⬅️ DDC called sample(loader, 11) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000004.png`, `Rain13K/input/00000004.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `2.58 s` 🔎 draw 12: 38 calls recorded, 22 different functions
- `2.58 s` 📝 profile, operators: each of 4 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.58 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.96 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp3whm9ctg/c/w169_6/GT/clip_000`
- `3.36 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp3whm9ctg/c/w169_6/LQ/clip_000`
- `4.12 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.76 s)
- `4.13 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.13 s` 🔎 source 480×854, bars every 6/10 px: delivered 384×384, periods measured 10.1/6.0 px → scale across ×1.68, down ×0.60
- `4.15 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.17 s` ⬅️ DDC called sample(loader, 1) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000014.png`, `Rain13K/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.18 s` ⬅️ DDC called sample(loader, 2) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000013.png`, `Rain13K/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.20 s` ⬅️ DDC called sample(loader, 3) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000012.png`, `Rain13K/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.22 s` ⬅️ DDC called sample(loader, 4) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000011.png`, `Rain13K/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.24 s` ⬅️ DDC called sample(loader, 5) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000010.png`, `Rain13K/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.25 s` ⬅️ DDC called sample(loader, 6) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000009.png`, `Rain13K/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.27 s` ⬅️ DDC called sample(loader, 7) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000008.png`, `Rain13K/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.58 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp3whm9ctg/c/w43_6/GT/clip_000`
- `4.88 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp3whm9ctg/c/w43_6/LQ/clip_000`
- `5.46 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.58 s)
- `5.48 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.48 s` 🔎 source 480×640, bars every 6/10 px: delivered 384×384, periods measured 10.1/6.0 px → scale across ×1.68, down ×0.60
- `5.49 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.51 s` ⬅️ DDC called sample(loader, 1) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000014.png`, `Rain13K/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.52 s` ⬅️ DDC called sample(loader, 2) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000013.png`, `Rain13K/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.53 s` ⬅️ DDC called sample(loader, 3) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000012.png`, `Rain13K/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.54 s` ⬅️ DDC called sample(loader, 4) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000011.png`, `Rain13K/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.55 s` ⬅️ DDC called sample(loader, 5) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000010.png`, `Rain13K/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.57 s` ⬅️ DDC called sample(loader, 6) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000009.png`, `Rain13K/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.58 s` ⬅️ DDC called sample(loader, 7) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000008.png`, `Rain13K/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.82 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp3whm9ctg/c/w11_6/GT/clip_000`
- `6.05 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp3whm9ctg/c/w11_6/LQ/clip_000`
- `6.50 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.45 s)
- `6.51 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.51 s` 🔎 source 480×480, bars every 6/10 px: delivered 384×384, periods measured 10.1/6.0 px → scale across ×1.68, down ×0.60
- `6.52 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.53 s` ⬅️ DDC called sample(loader, 1) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000014.png`, `Rain13K/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.54 s` ⬅️ DDC called sample(loader, 2) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000013.png`, `Rain13K/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.55 s` ⬅️ DDC called sample(loader, 3) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000012.png`, `Rain13K/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.56 s` ⬅️ DDC called sample(loader, 4) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000011.png`, `Rain13K/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.57 s` ⬅️ DDC called sample(loader, 5) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000010.png`, `Rain13K/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.58 s` ⬅️ DDC called sample(loader, 6) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000009.png`, `Rain13K/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.59 s` ⬅️ DDC called sample(loader, 7) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000008.png`, `Rain13K/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.90 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp3whm9ctg/c/w34_6/GT/clip_000`
- `7.21 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp3whm9ctg/c/w34_6/LQ/clip_000`
- `7.79 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.57 s)
- `7.80 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.80 s` 🔎 source 640×480, bars every 6/10 px: delivered 384×384, periods measured 10.1/6.0 px → scale across ×1.68, down ×0.60
- `7.82 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.83 s` ⬅️ DDC called sample(loader, 1) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000014.png`, `Rain13K/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.84 s` ⬅️ DDC called sample(loader, 2) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000013.png`, `Rain13K/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.86 s` ⬅️ DDC called sample(loader, 3) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000012.png`, `Rain13K/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.87 s` ⬅️ DDC called sample(loader, 4) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000011.png`, `Rain13K/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.88 s` ⬅️ DDC called sample(loader, 5) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000010.png`, `Rain13K/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.89 s` ⬅️ DDC called sample(loader, 6) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000009.png`, `Rain13K/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.91 s` ⬅️ DDC called sample(loader, 7) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000008.png`, `Rain13K/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `8.33 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp3whm9ctg/c/w916_6/GT/clip_000`
- `8.75 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp3whm9ctg/c/w916_6/LQ/clip_000`
- `9.50 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.75 s)
- `9.52 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.52 s` 🔎 source 854×480, bars every 6/10 px: delivered 384×384, periods measured 10.1/6.0 px → scale across ×1.68, down ×0.60
- `9.54 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.55 s` ⬅️ DDC called sample(loader, 1) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000014.png`, `Rain13K/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.57 s` ⬅️ DDC called sample(loader, 2) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000013.png`, `Rain13K/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.59 s` ⬅️ DDC called sample(loader, 3) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000012.png`, `Rain13K/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.61 s` ⬅️ DDC called sample(loader, 4) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000011.png`, `Rain13K/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.62 s` ⬅️ DDC called sample(loader, 5) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000010.png`, `Rain13K/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.64 s` ⬅️ DDC called sample(loader, 6) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000009.png`, `Rain13K/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.65 s` ⬅️ DDC called sample(loader, 7) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000008.png`, `Rain13K/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.91 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 5 of 5 probes arrive rotated (by 90, 90, 90, 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `9.91 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.91 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp3whm9ctg/w/GT/clip_000`
- `9.91 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp3whm9ctg/w/LQ/clip_000`
- `10.00 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.09 s)
- `10.00 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.01 s` 🔎 draw 1: DDC read the frame numbers [15] in the delivered frames
- `10.01 s` ⬅️ DDC called sample(loader, 1) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000014.png`, `Rain13K/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.02 s` 🔎 draw 2: DDC read the frame numbers [14] in the delivered frames
- `10.02 s` ⬅️ DDC called sample(loader, 2) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000013.png`, `Rain13K/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.02 s` 🔎 draw 3: DDC read the frame numbers [13] in the delivered frames
- `10.02 s` ⬅️ DDC called sample(loader, 3) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000012.png`, `Rain13K/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.03 s` 🔎 draw 4: DDC read the frame numbers [12] in the delivered frames
- `10.03 s` ⬅️ DDC called sample(loader, 4) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000011.png`, `Rain13K/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.04 s` 🔎 draw 5: DDC read the frame numbers [11] in the delivered frames
- `10.04 s` ⬅️ DDC called sample(loader, 5) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000010.png`, `Rain13K/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.04 s` 🔎 draw 6: DDC read the frame numbers [10] in the delivered frames
- `10.04 s` ⬅️ DDC called sample(loader, 6) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000009.png`, `Rain13K/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.05 s` 🔎 draw 7: DDC read the frame numbers [9] in the delivered frames
- `10.05 s` ⬅️ DDC called sample(loader, 7) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000008.png`, `Rain13K/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.06 s` 🔎 draw 8: DDC read the frame numbers [8] in the delivered frames
- `10.06 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `10.06 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.06 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp3whm9ctg/i/GT/clip_000`
- `10.08 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp3whm9ctg/i/LQ/clip_000`
- `10.17 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → Dataset_PairedImage with 16 item(s) (0.10 s)
- `10.17 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.18 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.18 s` ⬅️ DDC called sample(loader, 1) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000014.png`, `Rain13K/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.18 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.18 s` ⬅️ DDC called sample(loader, 2) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000013.png`, `Rain13K/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.18 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.18 s` ⬅️ DDC called sample(loader, 3) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000012.png`, `Rain13K/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.18 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.19 s` ⬅️ DDC called sample(loader, 4) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000011.png`, `Rain13K/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.19 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.19 s` ⬅️ DDC called sample(loader, 5) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000010.png`, `Rain13K/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.19 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.19 s` ⬅️ DDC called sample(loader, 6) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000009.png`, `Rain13K/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.19 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.19 s` ⬅️ DDC called sample(loader, 7) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000008.png`, `Rain13K/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.19 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.19 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `10.20 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp3whm9ctg/r/GT/clip_000`
- `10.20 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp3whm9ctg/r/LQ/clip_000`
- `10.20 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.28 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.08 s)
- `10.28 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.29 s` ⬅️ DDC called sample(loader, 1) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000014.png`, `Rain13K/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.29 s` ⬅️ DDC called sample(loader, 2) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000013.png`, `Rain13K/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.29 s` ⬅️ DDC called sample(loader, 3) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000012.png`, `Rain13K/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.30 s` ⬅️ DDC called sample(loader, 4) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000011.png`, `Rain13K/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.30 s` ⬅️ DDC called sample(loader, 5) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000010.png`, `Rain13K/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.30 s` ⬅️ DDC called sample(loader, 6) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000009.png`, `Rain13K/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.31 s` ⬅️ DDC called sample(loader, 7) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000008.png`, `Rain13K/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.31 s` 🔎 run 1: fingerprint of the 8 items delivered: 90e3cb24c34ef455
- `10.31 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.39 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.08 s)
- `10.39 s` ⬅️ DDC called sample(loader, 0) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000015.png`, `Rain13K/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.40 s` ⬅️ DDC called sample(loader, 1) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000014.png`, `Rain13K/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.40 s` ⬅️ DDC called sample(loader, 2) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000013.png`, `Rain13K/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.40 s` ⬅️ DDC called sample(loader, 3) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000012.png`, `Rain13K/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.41 s` ⬅️ DDC called sample(loader, 4) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000011.png`, `Rain13K/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.41 s` ⬅️ DDC called sample(loader, 5) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000010.png`, `Rain13K/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.41 s` ⬅️ DDC called sample(loader, 6) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000009.png`, `Rain13K/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.42 s` ⬅️ DDC called sample(loader, 7) → input (3, 384, 384) float32 in [0, 1]; GT (3, 384, 384) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Rain13K/target/00000008.png`, `Rain13K/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `10.42 s` 🔎 run 2: fingerprint of the 8 items delivered: 90e3cb24c34ef455
- `10.42 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 1 (from Deraining/Options/Deraining_Restormer.yml: scale); input = 'stored' (from Deraining/Options/Deraining_Restormer.yml: datasets.train.dataroot_lq); patch = 384 (from Deraining/Options/Deraining_Restormer.yml: datasets.train.gt_size).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `21.04 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `32.09 s` 📝 DDC ran the wizard again, in a separate process, with Deraining/Options/Deraining_Restormer.yml:datasets.train.gt_size = 192: finished
- `42.90 s` 📝 DDC ran the wizard again, in a separate process, with Deraining/Options/Deraining_Restormer.yml:datasets.train.geometric_augs = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `42.92 s` ✅ PASS · requirement:scale: scale: declared 1 (Deraining/Options/Deraining_Restormer.yml: scale); target [384, 384], input [384, 384]
- `42.92 s` ✅ PASS · requirement:input: input: declared 'stored' (Deraining/Options/Deraining_Restormer.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
- `42.92 s` ✅ PASS · requirement:patch: patch: declared 384 (Deraining/Options/Deraining_Restormer.yml: datasets.train.gt_size); all 6 stored sizes delivered as [384, 384]
- `42.92 s` ✅ PASS · follows:patch: Deraining/Options/Deraining_Restormer.yml: datasets.train.gt_size changed to 192: the delivery follows

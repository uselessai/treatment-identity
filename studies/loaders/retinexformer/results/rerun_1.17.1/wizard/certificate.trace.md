# What DDC did, step by step: Dataset_PairedImage

Run with `python -m treatment_identity.wizard --cwd /path/to/Retinexformer --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/retinexformer/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/retinexformer/results/rerun_1.17.1/wizard --follow-config -- python basicsr/train.py --opt Options/RetinexFormer_LOL_v1.yml`, from `/path/to/Retinexformer`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 52.0 s: DDC wrote 20 fixture(s), called your loader's `build` 11 time(s) and `sample` 90 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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

DDC runs `basicsr/train.py --opt Options/RetinexFormer_LOL_v1.yml` in /path/to/Retinexformer and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.61 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.61 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/Retinexformer/data/LOLv1/Train/target (gt), /path/to/Retinexformer/data/LOLv1/Test/target (gt), /path/to/Retinexformer/data/LOLv1/Train/input (lq), /path/to/Retinexformer/data/LOLv1/Test/input (lq)
- `0.96 s` 📝 the project created its training DataLoader: dataset Dataset_PairedImage; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `0.97 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.33 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpadzxegjn/s/GT/clip_000`
- `1.68 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpadzxegjn/s/LQ/clip_000`
- `2.34 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.66 s)
- `2.36 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
- `2.36 s` 🔎 input: one frame [128, 128, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `2.36 s` 🔎 GT: one frame [128, 128, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.36 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.36 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpadzxegjn/o/GT/clip_000`
- `2.37 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpadzxegjn/o/LQ/clip_000`
- `2.46 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.09 s)
- `2.46 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (20 functions)
- `2.46 s` 🔎 draw 1: 34 calls recorded, 20 different functions
- `2.47 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000014.png`, `Train/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.47 s` 🔎 draw 2: 36 calls recorded, 21 different functions
- `2.47 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000013.png`, `Train/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `2.47 s` 🔎 draw 3: 38 calls recorded, 22 different functions
- `2.47 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000012.png`, `Train/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.47 s` 🔎 draw 4: 36 calls recorded, 21 different functions
- `2.47 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000011.png`, `Train/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.47 s` 🔎 draw 5: 36 calls recorded, 21 different functions
- `2.47 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000010.png`, `Train/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.47 s` 🔎 draw 6: 36 calls recorded, 21 different functions
- `2.47 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000009.png`, `Train/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `2.47 s` 🔎 draw 7: 38 calls recorded, 22 different functions
- `2.48 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000008.png`, `Train/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.48 s` 🔎 draw 8: 36 calls recorded, 21 different functions
- `2.48 s` ⬅️ DDC called sample(loader, 8) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000007.png`, `Train/input/00000007.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `2.48 s` 🔎 draw 9: 38 calls recorded, 22 different functions
- `2.48 s` ⬅️ DDC called sample(loader, 9) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000006.png`, `Train/input/00000006.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (20 functions)
- `2.48 s` 🔎 draw 10: 34 calls recorded, 20 different functions
- `2.48 s` ⬅️ DDC called sample(loader, 10) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000005.png`, `Train/input/00000005.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (21 functions)
- `2.48 s` 🔎 draw 11: 36 calls recorded, 21 different functions
- `2.48 s` ⬅️ DDC called sample(loader, 11) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000004.png`, `Train/input/00000004.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `2.48 s` 🔎 draw 12: 38 calls recorded, 22 different functions
- `2.48 s` 📝 profile, operators: each of 4 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.48 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.87 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpadzxegjn/c/w169_6/GT/clip_000`
- `3.27 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpadzxegjn/c/w169_6/LQ/clip_000`
- `4.02 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.76 s)
- `4.04 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.04 s` 🔎 source 480×854, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `4.06 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.07 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000014.png`, `Train/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.09 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000013.png`, `Train/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.10 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000012.png`, `Train/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.12 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000011.png`, `Train/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.13 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000010.png`, `Train/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.14 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000009.png`, `Train/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.16 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Train/target/00000008.png`, `Train/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `4.47 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpadzxegjn/c/w43_6/GT/clip_000`
- `4.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpadzxegjn/c/w43_6/LQ/clip_000`
- `5.36 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.58 s)
- `5.38 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.38 s` 🔎 source 480×640, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `5.39 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.40 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000014.png`, `Train/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.41 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000013.png`, `Train/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.42 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000012.png`, `Train/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.43 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000011.png`, `Train/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.45 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000010.png`, `Train/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.46 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000009.png`, `Train/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.47 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000008.png`, `Train/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `5.70 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpadzxegjn/c/w11_6/GT/clip_000`
- `5.93 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpadzxegjn/c/w11_6/LQ/clip_000`
- `6.39 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.46 s)
- `6.40 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.40 s` 🔎 source 480×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `6.41 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.42 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000014.png`, `Train/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.43 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000013.png`, `Train/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.44 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000012.png`, `Train/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.45 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000011.png`, `Train/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.46 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000010.png`, `Train/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.46 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000009.png`, `Train/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.47 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000008.png`, `Train/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `6.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpadzxegjn/c/w34_6/GT/clip_000`
- `7.09 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpadzxegjn/c/w34_6/LQ/clip_000`
- `7.66 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.57 s)
- `7.67 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.67 s` 🔎 source 640×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `7.69 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.70 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000014.png`, `Train/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.71 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000013.png`, `Train/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.72 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000012.png`, `Train/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.73 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000011.png`, `Train/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.75 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000010.png`, `Train/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.76 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000009.png`, `Train/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `7.77 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000008.png`, `Train/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `8.19 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpadzxegjn/c/w916_6/GT/clip_000`
- `8.61 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpadzxegjn/c/w916_6/LQ/clip_000`
- `9.36 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.75 s)
- `9.38 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.38 s` 🔎 source 854×480, bars every 6/10 px: delivered 128×128, periods measured 9.9/6.1 px → scale across ×1.64, down ×0.61
- `9.39 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.41 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000014.png`, `Train/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.42 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `Train/target/00000013.png`, `Train/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.44 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000012.png`, `Train/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.45 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000011.png`, `Train/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.47 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000010.png`, `Train/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.48 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000009.png`, `Train/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.50 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Train/target/00000008.png`, `Train/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.53 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 1 of 5 probes arrive rotated (by 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `9.53 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.53 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpadzxegjn/w/GT/clip_000`
- `9.54 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpadzxegjn/w/LQ/clip_000`
- `9.63 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.09 s)
- `9.63 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.63 s` 🔎 draw 1: DDC read the frame numbers [15] in the delivered frames
- `9.63 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000014.png`, `Train/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.63 s` 🔎 draw 2: DDC read the frame numbers [14] in the delivered frames
- `9.63 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000013.png`, `Train/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.63 s` 🔎 draw 3: DDC read the frame numbers [13] in the delivered frames
- `9.63 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000012.png`, `Train/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.63 s` 🔎 draw 4: DDC read the frame numbers [12] in the delivered frames
- `9.63 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000011.png`, `Train/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.63 s` 🔎 draw 5: DDC read the frame numbers [11] in the delivered frames
- `9.63 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000010.png`, `Train/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.63 s` 🔎 draw 6: DDC read the frame numbers [10] in the delivered frames
- `9.63 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000009.png`, `Train/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.64 s` 🔎 draw 7: DDC read the frame numbers [9] in the delivered frames
- `9.64 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000008.png`, `Train/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.64 s` 🔎 draw 8: DDC read the frame numbers [8] in the delivered frames
- `9.64 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `9.64 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.64 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpadzxegjn/i/GT/clip_000`
- `9.66 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpadzxegjn/i/LQ/clip_000`
- `9.75 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → Dataset_PairedImage with 16 item(s) (0.10 s)
- `9.75 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.75 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.75 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000014.png`, `Train/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.75 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.75 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000013.png`, `Train/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.75 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.76 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000012.png`, `Train/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.76 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.76 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000011.png`, `Train/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.76 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.76 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000010.png`, `Train/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.76 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.76 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000009.png`, `Train/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.76 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.76 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000008.png`, `Train/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.76 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.76 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `9.76 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpadzxegjn/r/GT/clip_000`
- `9.77 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpadzxegjn/r/LQ/clip_000`
- `9.77 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.85 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.08 s)
- `9.85 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.85 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000014.png`, `Train/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.85 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000013.png`, `Train/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.85 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000012.png`, `Train/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.85 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000011.png`, `Train/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.85 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000010.png`, `Train/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.85 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000009.png`, `Train/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.85 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000008.png`, `Train/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.85 s` 🔎 run 1: fingerprint of the 8 items delivered: 315087a55903ec22
- `9.85 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.93 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Dataset_PairedImage with 16 item(s) (0.08 s)
- `9.93 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000015.png`, `Train/input/00000015.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.93 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000014.png`, `Train/input/00000014.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.93 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000013.png`, `Train/input/00000013.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.93 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000012.png`, `Train/input/00000012.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.94 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000011.png`, `Train/input/00000011.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.94 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000010.png`, `Train/input/00000010.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.94 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000009.png`, `Train/input/00000009.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.94 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Train/target/00000008.png`, `Train/input/00000008.png`
  - operations recorded: `random.randint` ×3, `basicsr/utils/file_client.py:FileClient.get` ×2, `basicsr/utils/file_client.py:HardDiskBackend.get` ×2, `basicsr/utils/img_util.py:imfrombytes` ×2, `numpy.frombuffer` ×2, `numpy.ndarray.astype` ×2, `basicsr/data/transforms.py:<listcomp>` ×2, `basicsr/data/transforms.py:data_augmentation` ×2 … (22 functions)
- `9.94 s` 🔎 run 2: fingerprint of the 8 items delivered: 315087a55903ec22
- `9.94 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 1 (from Options/RetinexFormer_LOL_v1.yml: scale); input = 'stored' (from Options/RetinexFormer_LOL_v1.yml: datasets.train.dataroot_lq); patch = 128 (from Options/RetinexFormer_LOL_v1.yml: datasets.train.gt_size).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `20.20 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `42.16 s` 📝 DDC ran the wizard again, in a separate process, with Options/RetinexFormer_LOL_v1.yml:datasets.train.gt_size = 64: finished
- `52.56 s` 📝 DDC ran the wizard again, in a separate process, with Options/RetinexFormer_LOL_v1.yml:datasets.train.geometric_augs = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `52.58 s` ✅ PASS · requirement:scale: scale: declared 1 (Options/RetinexFormer_LOL_v1.yml: scale); target [128, 128], input [128, 128]
- `52.58 s` ✅ PASS · requirement:input: input: declared 'stored' (Options/RetinexFormer_LOL_v1.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
- `52.58 s` ✅ PASS · requirement:patch: patch: declared 128 (Options/RetinexFormer_LOL_v1.yml: datasets.train.gt_size); all 6 stored sizes delivered as [128, 128]
- `52.58 s` ✅ PASS · follows:patch: Options/RetinexFormer_LOL_v1.yml: datasets.train.gt_size changed to 64: the delivery follows

# What DDC did, step by step: DeblurDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/MIMO-UNet --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/mimounet/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/mimounet/results/rerun_1.17.1/wizard --follow-config -- python main.py --model_name MIMO-UNet --mode train --data_dir dataset/GOPRO`, from `/path/to/MIMO-UNet`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 29.6 s: DDC wrote 30 fixture(s), called your loader's `build` 17 time(s) and `sample` 95 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 |  |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `main.py --model_name MIMO-UNet --mode train --data_dir dataset/GOPRO` in /path/to/MIMO-UNet and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.56 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.56 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/MIMO-UNet/dataset/GOPRO/train/sharp (gt), /path/to/MIMO-UNet/dataset/GOPRO/train/blur (lq)
- `1.06 s` 📝 the project created its training DataLoader: dataset DeblurDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.09 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.45 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmprpn0e9a0/s/GT/clip_000`
- `1.80 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmprpn0e9a0/s/LQ/clip_000`
- `2.47 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.66 s)
- `2.48 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
- `2.48 s` 🔎 input: one frame [256, 256, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `2.48 s` 🔎 GT: one frame [256, 256, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.48 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.49 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmprpn0e9a0/o/GT/clip_000`
- `2.50 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmprpn0e9a0/o/LQ/clip_000`
- `2.59 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.10 s)
- `2.70 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.10 s)
- `2.70 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.11 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`, `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×4, `PIL.Image.open` ×4, `data/data_load.py:DeblurDataset.__len__` ×2, `data/data_load.py:DeblurDataset.__getitem__` ×2, `data/data_augment.py:PairCompose.__call__` ×2, `data/data_augment.py:PairRandomCrop.__call__` ×2, `torchvision.transforms.transforms.get_params` ×2, `torchvision.transforms.functional.crop` ×2 … (12 functions)
- `2.70 s` 🔎 draw 1: 25 calls recorded, 12 different functions
- `2.71 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000001.png`, `train/sharp/00000001.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `2.71 s` 🔎 draw 2: 16 calls recorded, 12 different functions
- `2.71 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000002.png`, `train/sharp/00000002.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.hflip` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1 … (13 functions)
- `2.71 s` 🔎 draw 3: 18 calls recorded, 13 different functions
- `2.71 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000003.png`, `train/sharp/00000003.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.hflip` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1 … (13 functions)
- `2.71 s` 🔎 draw 4: 18 calls recorded, 13 different functions
- `2.71 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000004.png`, `train/sharp/00000004.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `2.71 s` 🔎 draw 5: 16 calls recorded, 12 different functions
- `2.72 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000005.png`, `train/sharp/00000005.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.hflip` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1 … (13 functions)
- `2.72 s` 🔎 draw 6: 18 calls recorded, 13 different functions
- `2.72 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000006.png`, `train/sharp/00000006.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `2.72 s` 🔎 draw 7: 16 calls recorded, 12 different functions
- `2.72 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000007.png`, `train/sharp/00000007.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.hflip` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1 … (13 functions)
- `2.72 s` 🔎 draw 8: 18 calls recorded, 13 different functions
- `2.73 s` ⬅️ DDC called sample(loader, 8) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000008.png`, `train/sharp/00000008.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.hflip` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1 … (13 functions)
- `2.73 s` 🔎 draw 9: 18 calls recorded, 13 different functions
- `2.73 s` ⬅️ DDC called sample(loader, 9) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000009.png`, `train/sharp/00000009.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `2.73 s` 🔎 draw 10: 16 calls recorded, 12 different functions
- `2.73 s` ⬅️ DDC called sample(loader, 10) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000010.png`, `train/sharp/00000010.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `2.73 s` 🔎 draw 11: 16 calls recorded, 12 different functions
- `2.74 s` ⬅️ DDC called sample(loader, 11) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000011.png`, `train/sharp/00000011.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `2.74 s` 🔎 draw 12: 16 calls recorded, 12 different functions
- `2.74 s` 📝 profile, operators: each of 1 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.74 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.13 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmprpn0e9a0/c/w169_6/GT/clip_000`
- `3.53 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmprpn0e9a0/c/w169_6/LQ/clip_000`
- `4.29 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.76 s)
- `4.31 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `4.60 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmprpn0e9a0/c/w169_12/GT/clip_000`
- `4.90 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmprpn0e9a0/c/w169_12/LQ/clip_000`
- `5.46 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.56 s)
- `5.47 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `5.47 s` 🔎 source 480×854, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `5.48 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `5.49 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000001.png`, `train/sharp/00000001.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `5.50 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000002.png`, `train/sharp/00000002.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `5.51 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000003.png`, `train/sharp/00000003.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `5.53 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000004.png`, `train/sharp/00000004.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `5.54 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000005.png`, `train/sharp/00000005.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `5.55 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000006.png`, `train/sharp/00000006.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `5.56 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000007.png`, `train/sharp/00000007.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `5.85 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmprpn0e9a0/c/w43_6/GT/clip_000`
- `6.14 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmprpn0e9a0/c/w43_6/LQ/clip_000`
- `6.73 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.59 s)
- `6.74 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `6.94 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmprpn0e9a0/c/w43_12/GT/clip_000`
- `7.14 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmprpn0e9a0/c/w43_12/LQ/clip_000`
- `7.57 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.43 s)
- `7.58 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `7.58 s` 🔎 source 480×640, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `7.59 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `7.60 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000001.png`, `train/sharp/00000001.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `7.61 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000002.png`, `train/sharp/00000002.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `7.61 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000003.png`, `train/sharp/00000003.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `7.62 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000004.png`, `train/sharp/00000004.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `7.63 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000005.png`, `train/sharp/00000005.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `7.64 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000006.png`, `train/sharp/00000006.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `7.65 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000007.png`, `train/sharp/00000007.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `7.89 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmprpn0e9a0/c/w11_6/GT/clip_000`
- `8.14 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmprpn0e9a0/c/w11_6/LQ/clip_000`
- `8.60 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.46 s)
- `8.61 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `8.76 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmprpn0e9a0/c/w11_12/GT/clip_000`
- `8.91 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmprpn0e9a0/c/w11_12/LQ/clip_000`
- `9.25 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.34 s)
- `9.26 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `9.26 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `9.27 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `9.27 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000001.png`, `train/sharp/00000001.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `9.28 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000002.png`, `train/sharp/00000002.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `9.28 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000003.png`, `train/sharp/00000003.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `9.29 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000004.png`, `train/sharp/00000004.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `9.30 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000005.png`, `train/sharp/00000005.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `9.30 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000006.png`, `train/sharp/00000006.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `9.31 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000007.png`, `train/sharp/00000007.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `9.63 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmprpn0e9a0/c/w34_6/GT/clip_000`
- `9.94 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmprpn0e9a0/c/w34_6/LQ/clip_000`
- `10.53 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.59 s)
- `10.54 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `10.75 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmprpn0e9a0/c/w34_12/GT/clip_000`
- `10.95 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmprpn0e9a0/c/w34_12/LQ/clip_000`
- `11.38 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.43 s)
- `11.39 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `11.39 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `11.40 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `11.41 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000001.png`, `train/sharp/00000001.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `11.42 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000002.png`, `train/sharp/00000002.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `11.42 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000003.png`, `train/sharp/00000003.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `11.43 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000004.png`, `train/sharp/00000004.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `11.44 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000005.png`, `train/sharp/00000005.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `11.45 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000006.png`, `train/sharp/00000006.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `11.46 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000007.png`, `train/sharp/00000007.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `11.88 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmprpn0e9a0/c/w916_6/GT/clip_000`
- `12.29 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmprpn0e9a0/c/w916_6/LQ/clip_000`
- `13.04 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.75 s)
- `13.06 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `13.34 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmprpn0e9a0/c/w916_12/GT/clip_000`
- `13.61 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmprpn0e9a0/c/w916_12/LQ/clip_000`
- `14.16 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.55 s)
- `14.17 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.17 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `14.18 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.19 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000001.png`, `train/sharp/00000001.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.20 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000002.png`, `train/sharp/00000002.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.21 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000003.png`, `train/sharp/00000003.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.22 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000004.png`, `train/sharp/00000004.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.23 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000005.png`, `train/sharp/00000005.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.24 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000006.png`, `train/sharp/00000006.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.25 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/blur/00000007.png`, `train/sharp/00000007.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.35 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `14.35 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.35 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmprpn0e9a0/w/GT/clip_000`
- `14.35 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmprpn0e9a0/w/LQ/clip_000`
- `14.45 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.10 s)
- `14.46 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.46 s` 🔎 draw 1: DDC read the frame numbers [0] in the delivered frames
- `14.46 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000001.png`, `train/sharp/00000001.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.46 s` 🔎 draw 2: DDC read the frame numbers [1] in the delivered frames
- `14.46 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000002.png`, `train/sharp/00000002.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.47 s` 🔎 draw 3: DDC read the frame numbers [2] in the delivered frames
- `14.47 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000003.png`, `train/sharp/00000003.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.47 s` 🔎 draw 4: DDC read the frame numbers [3] in the delivered frames
- `14.47 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000004.png`, `train/sharp/00000004.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.47 s` 🔎 draw 5: DDC read the frame numbers [4] in the delivered frames
- `14.47 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000005.png`, `train/sharp/00000005.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.48 s` 🔎 draw 6: DDC read the frame numbers [5] in the delivered frames
- `14.48 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000006.png`, `train/sharp/00000006.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.48 s` 🔎 draw 7: DDC read the frame numbers [6] in the delivered frames
- `14.48 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000007.png`, `train/sharp/00000007.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.49 s` 🔎 draw 8: DDC read the frame numbers [7] in the delivered frames
- `14.49 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `14.49 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.49 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmprpn0e9a0/i/GT/clip_000`
- `14.51 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmprpn0e9a0/i/LQ/clip_000`
- `14.62 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → DeblurDataset with 16 item(s) (0.12 s)
- `14.62 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.63 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.63 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000001.png`, `train/sharp/00000001.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.63 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.63 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000002.png`, `train/sharp/00000002.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.63 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.63 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000003.png`, `train/sharp/00000003.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.63 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.63 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000004.png`, `train/sharp/00000004.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.63 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.64 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000005.png`, `train/sharp/00000005.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.64 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.64 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000006.png`, `train/sharp/00000006.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.64 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.64 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000007.png`, `train/sharp/00000007.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.64 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `14.64 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `14.64 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmprpn0e9a0/r/GT/clip_000`
- `14.65 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmprpn0e9a0/r/LQ/clip_000`
- `14.65 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.75 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.10 s)
- `14.75 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.75 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000001.png`, `train/sharp/00000001.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.75 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000002.png`, `train/sharp/00000002.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.76 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000003.png`, `train/sharp/00000003.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.76 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000004.png`, `train/sharp/00000004.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.76 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000005.png`, `train/sharp/00000005.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.76 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000006.png`, `train/sharp/00000006.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.77 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000007.png`, `train/sharp/00000007.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.77 s` 🔎 run 1: fingerprint of the 8 items delivered: 182d04b6a2d1e805
- `14.77 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.86 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DeblurDataset with 16 item(s) (0.10 s)
- `14.86 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000000.png`, `train/sharp/00000000.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.87 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000001.png`, `train/sharp/00000001.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.87 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000002.png`, `train/sharp/00000002.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.87 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000003.png`, `train/sharp/00000003.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.87 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000004.png`, `train/sharp/00000004.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.88 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000005.png`, `train/sharp/00000005.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.88 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000006.png`, `train/sharp/00000006.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.88 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT (3, 256, 256) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/blur/00000007.png`, `train/sharp/00000007.png`
  - operations recorded: `posixpath.join` ×2, `PIL.Image.open` ×2, `torchvision.transforms.functional.crop` ×2, `torchvision.transforms.functional.to_tensor` ×2, `data/data_load.py:DeblurDataset.__len__` ×1, `data/data_load.py:DeblurDataset.__getitem__` ×1, `data/data_augment.py:PairCompose.__call__` ×1, `data/data_augment.py:PairRandomCrop.__call__` ×1 … (12 functions)
- `14.88 s` 🔎 run 2: fingerprint of the 8 items delivered: 182d04b6a2d1e805
- `14.88 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. .


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `30.13 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.


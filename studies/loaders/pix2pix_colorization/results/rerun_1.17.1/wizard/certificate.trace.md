# What DDC did, step by step: ColorizationDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zpix2pix --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/pix2pix_colorization/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/pix2pix_colorization/results/rerun_1.17.1/wizard --follow-config -- python train.py --dataroot ./datasets/colorization --name color_pix2pix --model colorization`, from `/path/to/zpix2pix`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 31.4 s: DDC wrote 34 fixture(s), called your loader's `build` 18 time(s) and `sample` 97 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 4 | [Profile · content scale](#step-4) | 24 | 12 | 52 |  |
| 5 | [Profile · frame window](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 |  |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `train.py --dataroot ./datasets/colorization --name color_pix2pix --model colorization` in /path/to/zpix2pix and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.56 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.56 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zpix2pix/datasets/colorization (gt)
- `0.85 s` 📝 the project created its training DataLoader: dataset ColorizationDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `0.89 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.25 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpos1ejyix/s/GT/clip_000`
- `1.60 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpos1ejyix/s/LQ/clip_000`
- `2.26 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.66 s)
- `2.28 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-0.6147, 0.8178]; GT (2, 256, 256) float32 in [-0.9166, 0.8318] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
- `2.28 s` 🔎 input: one frame [256, 256, 1], 1 frame(s), values from -0.615 to 0.818, 1 channel(s)
- `2.28 s` 🔎 GT: one frame [256, 256, 2], 1 frame(s), values from -0.917 to 0.832, 2 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.28 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.29 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpos1ejyix/o/GT/clip_000`
- `2.29 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpos1ejyix/o/LQ/clip_000`
- `2.38 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.08 s)
- `2.39 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.39 s` 🔎 draw 1: 8 calls recorded, 7 different functions
- `2.39 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000001.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.39 s` 🔎 draw 2: 8 calls recorded, 7 different functions
- `2.40 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000002.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.40 s` 🔎 draw 3: 8 calls recorded, 7 different functions
- `2.41 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000003.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.41 s` 🔎 draw 4: 8 calls recorded, 7 different functions
- `2.41 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000004.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.41 s` 🔎 draw 5: 8 calls recorded, 7 different functions
- `2.42 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000005.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.42 s` 🔎 draw 6: 8 calls recorded, 7 different functions
- `2.43 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000006.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.43 s` 🔎 draw 7: 8 calls recorded, 7 different functions
- `2.43 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000007.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.43 s` 🔎 draw 8: 8 calls recorded, 7 different functions
- `2.44 s` ⬅️ DDC called sample(loader, 8) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000008.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.44 s` 🔎 draw 9: 8 calls recorded, 7 different functions
- `2.45 s` ⬅️ DDC called sample(loader, 9) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000009.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.45 s` 🔎 draw 10: 8 calls recorded, 7 different functions
- `2.45 s` ⬅️ DDC called sample(loader, 10) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000010.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.45 s` 🔎 draw 11: 8 calls recorded, 7 different functions
- `2.46 s` ⬅️ DDC called sample(loader, 11) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000011.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `2.46 s` 🔎 draw 12: 8 calls recorded, 7 different functions
- `2.46 s` 📝 profile, operators: each of 1 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.46 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.85 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpos1ejyix/c/w169_6/GT/clip_000`
- `3.25 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpos1ejyix/c/w169_6/LQ/clip_000`
- `4.00 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.75 s)
- `4.01 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-0.9486, 0.9661]; GT (2, 256, 256) float32 in [-0.75, 0.7457] (0.02 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `4.31 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpos1ejyix/c/w169_12/GT/clip_000`
- `4.60 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpos1ejyix/c/w169_12/LQ/clip_000`
- `5.15 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.55 s)
- `5.16 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `5.37 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpos1ejyix/c/w169_24/GT/clip_000`
- `5.58 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpos1ejyix/c/w169_24/LQ/clip_000`
- `6.02 s` ➡️ DDC called build(gt_root=…/w169_24/GT, lq_root=…/w169_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.44 s)
- `6.03 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `6.03 s` 🔎 source 480×854, bars every 24/40 px: delivered 256×256, periods measured 8.0/23.4 px → scale across ×0.33, down ×0.58
- `6.04 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `6.05 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000001.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `6.06 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000002.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `6.07 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000003.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `6.08 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000004.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `6.09 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000005.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `6.10 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000006.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `6.11 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000007.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `6.41 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpos1ejyix/c/w43_6/GT/clip_000`
- `6.70 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpos1ejyix/c/w43_6/LQ/clip_000`
- `7.26 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.56 s)
- `7.28 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7848] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `7.49 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpos1ejyix/c/w43_12/GT/clip_000`
- `7.71 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpos1ejyix/c/w43_12/LQ/clip_000`
- `8.13 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.42 s)
- `8.14 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `8.30 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpos1ejyix/c/w43_24/GT/clip_000`
- `8.45 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpos1ejyix/c/w43_24/LQ/clip_000`
- `8.78 s` ➡️ DDC called build(gt_root=…/w43_24/GT, lq_root=…/w43_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.34 s)
- `8.79 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `8.79 s` 🔎 source 480×640, bars every 24/40 px: delivered 256×256, periods measured 10.7/23.4 px → scale across ×0.44, down ×0.58
- `8.80 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `8.81 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000001.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `8.82 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000002.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `8.83 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000003.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `8.84 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000004.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `8.85 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000005.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `8.86 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000006.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `8.86 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000007.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `9.10 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpos1ejyix/c/w11_6/GT/clip_000`
- `9.33 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpos1ejyix/c/w11_6/LQ/clip_000`
- `9.77 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.44 s)
- `9.78 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8593, 0.7844] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `9.93 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpos1ejyix/c/w11_12/GT/clip_000`
- `10.08 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpos1ejyix/c/w11_12/LQ/clip_000`
- `10.41 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.33 s)
- `10.42 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `10.42 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 7.1/12.0 px → scale across ×0.59, down ×0.60
- `10.43 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `10.44 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000001.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `10.44 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000002.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `10.45 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000003.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `10.46 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000004.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `10.47 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000005.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `10.48 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000006.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `10.49 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000007.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `10.80 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpos1ejyix/c/w34_6/GT/clip_000`
- `11.12 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpos1ejyix/c/w34_6/LQ/clip_000`
- `11.69 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.57 s)
- `11.70 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8593, 0.7802] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `11.90 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpos1ejyix/c/w34_12/GT/clip_000`
- `12.11 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpos1ejyix/c/w34_12/LQ/clip_000`
- `12.52 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.41 s)
- `12.53 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `12.53 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 7.1/8.9 px → scale across ×0.59, down ×0.44
- `12.54 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `12.55 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000001.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `12.56 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000002.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `12.57 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000003.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `12.59 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000004.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `12.60 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000005.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `12.61 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000006.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `12.62 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000007.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `13.03 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpos1ejyix/c/w916_6/GT/clip_000`
- `13.44 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpos1ejyix/c/w916_6/LQ/clip_000`
- `14.18 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.74 s)
- `14.20 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 0.8882]; GT (2, 256, 256) float32 in [-0.8648, 0.7639] (0.02 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `14.47 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpos1ejyix/c/w916_12/GT/clip_000`
- `14.74 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpos1ejyix/c/w916_12/LQ/clip_000`
- `15.28 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.53 s)
- `15.29 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.29 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 7.1/6.7 px → scale across ×0.59, down ×0.34
- `15.30 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.31 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000001.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.32 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000002.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.34 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000003.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.35 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000004.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.36 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000005.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.37 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000006.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.39 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000007.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.45 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 43.2% at source aspect 0.562, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `15.45 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `15.45 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpos1ejyix/w/GT/clip_000`
- `15.46 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpos1ejyix/w/LQ/clip_000`
- `15.54 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.09 s)
- `15.54 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.55 s` 🔎 draw 1: DDC read the frame numbers [128] in the delivered frames
- `15.55 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000001.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.55 s` 🔎 draw 2: DDC read the frame numbers [128] in the delivered frames
- `15.55 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000002.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.55 s` 🔎 draw 3: DDC read the frame numbers [128] in the delivered frames
- `15.56 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000003.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.56 s` 🔎 draw 4: DDC read the frame numbers [128] in the delivered frames
- `15.56 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000004.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.56 s` 🔎 draw 5: DDC read the frame numbers [128] in the delivered frames
- `15.56 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000005.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.56 s` 🔎 draw 6: DDC read the frame numbers [128] in the delivered frames
- `15.57 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000006.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.57 s` 🔎 draw 7: DDC read the frame numbers [128] in the delivered frames
- `15.57 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000007.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.57 s` 🔎 draw 8: DDC read the frame numbers [128] in the delivered frames
- `15.57 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `15.57 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `15.58 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpos1ejyix/i/GT/clip_000`
- `15.59 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpos1ejyix/i/LQ/clip_000`
- `15.68 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ColorizationDataset with 16 item(s) (0.09 s)
- `15.69 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.69 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `15.69 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000001.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.69 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `15.70 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000002.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.70 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `15.70 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000003.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.70 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `15.71 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000004.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.71 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `15.71 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000005.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.71 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `15.72 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000006.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.72 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `15.72 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
  - your loader opened (served from the fixture): `colorization/train/00000007.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.72 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `15.73 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `15.73 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpos1ejyix/r/GT/clip_000`
- `15.73 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpos1ejyix/r/LQ/clip_000`
- `15.73 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `15.81 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.07 s)
- `15.81 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.81 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000001.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.81 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000002.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.82 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000003.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.82 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000004.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.82 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000005.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.83 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000006.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.83 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000007.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.83 s` 🔎 run 1: fingerprint of the 8 items delivered: a36b7e403e5f3978
- `15.83 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `15.90 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 16 item(s) (0.07 s)
- `15.91 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000000.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.91 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000001.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.91 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000002.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.92 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000003.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.92 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000004.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.92 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000005.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.93 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000006.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.93 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
  - your loader opened (served from the fixture): `colorization/train/00000007.jpg`
  - operations recorded: `torchvision.transforms.transforms.__call__` ×2, `data/colorization_dataset.py:ColorizationDataset.__len__` ×1, `data/colorization_dataset.py:ColorizationDataset.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.convert` ×1, `numpy.array` ×1, `numpy.ndarray.astype` ×1
- `15.93 s` 🔎 run 2: fingerprint of the 8 items delivered: a36b7e403e5f3978
- `15.93 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. .


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `31.99 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.


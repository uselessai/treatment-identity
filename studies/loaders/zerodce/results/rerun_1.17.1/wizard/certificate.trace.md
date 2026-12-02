# What DDC did, step by step: lowlight_loader

Run with `python -m treatment_identity.wizard --cwd /path/to/zZero-DCE/Zero-DCE_code --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/zerodce/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/zerodce/results/rerun_1.17.1/wizard --follow-config -- python lowlight_train.py --lowlight_images_path data/train_data/`, from `/path/to/zZero-DCE/Zero-DCE_code`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 32.4 s: DDC wrote 36 fixture(s), called your loader's `build` 19 time(s) and `sample` 98 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 4 | [Profile · content scale](#step-4) | 26 | 13 | 53 |  |
| 5 | [Profile · frame window](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 |  |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `lowlight_train.py --lowlight_images_path data/train_data/` in /path/to/zZero-DCE/Zero-DCE_code and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.56 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.56 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zZero-DCE/Zero-DCE_code/data/train_data (lq)
- `0.85 s` 📝 the project created its training DataLoader: dataset lowlight_loader; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `0.85 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.21 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpx33zc0o3/s/GT/clip_000`
- `1.57 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpx33zc0o3/s/LQ/clip_000`
- `2.21 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.65 s)
- `2.22 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0.0431, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
- `2.23 s` 🔎 input: one frame [256, 256, 3], 1 frame(s), values from 0.043 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.23 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.23 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpx33zc0o3/o/GT/clip_000`
- `2.24 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpx33zc0o3/o/LQ/clip_000`
- `2.32 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.08 s)
- `2.32 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.32 s` 🔎 draw 1: 8 calls recorded, 8 different functions
- `2.32 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000003.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.32 s` 🔎 draw 2: 8 calls recorded, 8 different functions
- `2.33 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000005.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.33 s` 🔎 draw 3: 8 calls recorded, 8 different functions
- `2.33 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000007.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.33 s` 🔎 draw 4: 8 calls recorded, 8 different functions
- `2.33 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000014.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.33 s` 🔎 draw 5: 8 calls recorded, 8 different functions
- `2.33 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000015.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.33 s` 🔎 draw 6: 8 calls recorded, 8 different functions
- `2.33 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000011.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.33 s` 🔎 draw 7: 8 calls recorded, 8 different functions
- `2.33 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000006.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.33 s` 🔎 draw 8: 8 calls recorded, 8 different functions
- `2.34 s` ⬅️ DDC called sample(loader, 8) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000013.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.34 s` 🔎 draw 9: 8 calls recorded, 8 different functions
- `2.34 s` ⬅️ DDC called sample(loader, 9) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000012.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.34 s` 🔎 draw 10: 8 calls recorded, 8 different functions
- `2.34 s` ⬅️ DDC called sample(loader, 10) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000001.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.34 s` 🔎 draw 11: 8 calls recorded, 8 different functions
- `2.34 s` ⬅️ DDC called sample(loader, 11) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000000.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `2.34 s` 🔎 draw 12: 8 calls recorded, 8 different functions
- `2.34 s` 📝 profile, operators: each of 1 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.34 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.73 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpx33zc0o3/c/w169_6/GT/clip_000`
- `3.12 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpx33zc0o3/c/w169_6/LQ/clip_000`
- `3.86 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.74 s)
- `3.87 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `4.17 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpx33zc0o3/c/w169_12/GT/clip_000`
- `4.46 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpx33zc0o3/c/w169_12/LQ/clip_000`
- `5.00 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.54 s)
- `5.01 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `5.21 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpx33zc0o3/c/w169_24/GT/clip_000`
- `5.42 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpx33zc0o3/c/w169_24/LQ/clip_000`
- `5.86 s` ➡️ DDC called build(gt_root=…/w169_24/GT, lq_root=…/w169_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.44 s)
- `5.86 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `5.87 s` 🔎 source 480×854, bars every 24/40 px: delivered 256×256, periods measured 7.2/21.3 px → scale across ×0.30, down ×0.53
- `5.87 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `5.88 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000003.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `5.88 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000005.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `5.89 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000007.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `5.90 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000014.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `5.91 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000015.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `5.91 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000011.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `5.92 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000006.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `6.21 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpx33zc0o3/c/w43_6/GT/clip_000`
- `6.50 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpx33zc0o3/c/w43_6/LQ/clip_000`
- `7.06 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.56 s)
- `7.07 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `7.29 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpx33zc0o3/c/w43_12/GT/clip_000`
- `7.50 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpx33zc0o3/c/w43_12/LQ/clip_000`
- `7.93 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.42 s)
- `7.93 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `8.09 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpx33zc0o3/c/w43_24/GT/clip_000`
- `8.24 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpx33zc0o3/c/w43_24/LQ/clip_000`
- `8.57 s` ➡️ DDC called build(gt_root=…/w43_24/GT, lq_root=…/w43_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.33 s)
- `8.57 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `8.58 s` 🔎 source 480×640, bars every 24/40 px: delivered 256×256, periods measured 9.5/21.3 px → scale across ×0.40, down ×0.53
- `8.58 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `8.59 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000003.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `8.59 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000005.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `8.60 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000007.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `8.60 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000014.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `8.61 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000015.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `8.61 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000011.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `8.62 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000006.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `8.85 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpx33zc0o3/c/w11_6/GT/clip_000`
- `9.09 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpx33zc0o3/c/w11_6/LQ/clip_000`
- `9.52 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.43 s)
- `9.52 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `9.67 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpx33zc0o3/c/w11_12/GT/clip_000`
- `9.82 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpx33zc0o3/c/w11_12/LQ/clip_000`
- `10.14 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.32 s)
- `10.15 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `10.15 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 6.4/10.7 px → scale across ×0.53, down ×0.53
- `10.15 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `10.16 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000003.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `10.16 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000005.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `10.17 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000007.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `10.17 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000014.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `10.18 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000015.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `10.18 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000011.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `10.19 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000006.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `10.49 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpx33zc0o3/c/w34_6/GT/clip_000`
- `10.80 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpx33zc0o3/c/w34_6/LQ/clip_000`
- `11.36 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.56 s)
- `11.37 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `11.57 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpx33zc0o3/c/w34_12/GT/clip_000`
- `11.77 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpx33zc0o3/c/w34_12/LQ/clip_000`
- `12.18 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.41 s)
- `12.19 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `12.19 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 6.4/8.0 px → scale across ×0.53, down ×0.40
- `12.20 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `12.20 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000003.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `12.21 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000005.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `12.21 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000007.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `12.22 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000014.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `12.23 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000015.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `12.23 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000011.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `12.24 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000006.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `12.65 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpx33zc0o3/c/w916_6/GT/clip_000`
- `13.07 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpx33zc0o3/c/w916_6/LQ/clip_000`
- `13.80 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.73 s)
- `13.81 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `14.09 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpx33zc0o3/c/w916_12/GT/clip_000`
- `14.36 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpx33zc0o3/c/w916_12/LQ/clip_000`
- `14.88 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.53 s)
- `14.89 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `15.10 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpx33zc0o3/c/w916_24/GT/clip_000`
- `15.31 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpx33zc0o3/c/w916_24/LQ/clip_000`
- `15.73 s` ➡️ DDC called build(gt_root=…/w916_24/GT, lq_root=…/w916_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.43 s)
- `15.74 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `15.74 s` 🔎 source 854×480, bars every 24/40 px: delivered 256×256, periods measured 12.8/12.1 px → scale across ×0.53, down ×0.30
- `15.75 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `15.76 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000003.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `15.76 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000005.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `15.77 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000007.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `15.78 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000014.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `15.79 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000015.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `15.79 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000011.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `15.80 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
  - your loader opened (served from the fixture): `data/train_data/00000006.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `15.92 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `15.92 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `15.92 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpx33zc0o3/w/GT/clip_000`
- `15.92 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpx33zc0o3/w/LQ/clip_000`
- `16.00 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.07 s)
- `16.00 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.00 s` 🔎 draw 1: DDC read the frame numbers [8] in the delivered frames
- `16.00 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000003.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.00 s` 🔎 draw 2: DDC read the frame numbers [3] in the delivered frames
- `16.00 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000005.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.01 s` 🔎 draw 3: DDC read the frame numbers [5] in the delivered frames
- `16.01 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000007.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.01 s` 🔎 draw 4: DDC read the frame numbers [7] in the delivered frames
- `16.01 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000014.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.01 s` 🔎 draw 5: DDC read the frame numbers [14] in the delivered frames
- `16.01 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000015.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.02 s` 🔎 draw 6: DDC read the frame numbers [15] in the delivered frames
- `16.02 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000011.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.02 s` 🔎 draw 7: DDC read the frame numbers [11] in the delivered frames
- `16.02 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000006.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.02 s` 🔎 draw 8: DDC read the frame numbers [6] in the delivered frames
- `16.02 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `16.02 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.03 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpx33zc0o3/i/GT/clip_000`
- `16.04 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpx33zc0o3/i/LQ/clip_000`
- `16.12 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → lowlight_loader with 16 item(s) (0.08 s)
- `16.12 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.12 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `16.13 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000003.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.13 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `16.13 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000005.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.13 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `16.13 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000007.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.13 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `16.13 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000014.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.13 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `16.13 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000015.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.13 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `16.13 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000011.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.13 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `16.14 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000006.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.14 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `16.14 s` 📝 profile, input_source: zero-reference: no target exists for the comparison

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `16.14 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpx33zc0o3/r/GT/clip_000`
- `16.14 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpx33zc0o3/r/LQ/clip_000`
- `16.14 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.21 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.07 s)
- `16.21 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.21 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000003.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.21 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000005.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.22 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000007.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.22 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000014.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.22 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000015.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.22 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000011.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.22 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000006.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.22 s` 🔎 run 1: fingerprint of the 8 items delivered: 799b8977992a9575
- `16.22 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.29 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 16 item(s) (0.07 s)
- `16.29 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000008.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.29 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000003.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.29 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000005.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.29 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000007.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.30 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000014.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.30 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000015.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.30 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000011.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.30 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
  - your loader opened (served from the fixture): `data/train_data/00000006.jpg`
  - operations recorded: `dataloader.py:lowlight_loader.__len__` ×1, `dataloader.py:lowlight_loader.__getitem__` ×1, `PIL.Image.open` ×1, `PIL.Image.resize` ×1, `numpy.asarray` ×1, `torch.from_numpy` ×1, `torch.Tensor.float` ×1, `torch.Tensor.permute` ×1
- `16.30 s` 🔎 run 2: fingerprint of the 8 items delivered: 799b8977992a9575
- `16.30 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. .


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `32.96 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.


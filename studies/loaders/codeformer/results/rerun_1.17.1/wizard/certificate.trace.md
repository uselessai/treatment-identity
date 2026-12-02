# What DDC did, step by step: FFHQBlindDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/CodeFormer --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/codeformer/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/codeformer/results/rerun_1.17.1/wizard --follow-config -- python basicsr/train.py -opt options/VQGAN_512_ds32_nearest_stage1.yml`, from `/path/to/CodeFormer`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 40.3 s: DDC wrote 22 fixture(s), called your loader's `build` 12 time(s) and `sample` 91 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 4 | [Profile · content scale](#step-4) | 12 | 6 | 46 |  |
| 5 | [Profile · frame window](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ❌ FAIL `requirement:patch`, ⏭️ SKIP `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `basicsr/train.py -opt options/VQGAN_512_ds32_nearest_stage1.yml` in /path/to/CodeFormer and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.60 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.60 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/CodeFormer/datasets/ffhq/ffhq_512 (gt)
- `1.68 s` 📝 the project created its training DataLoader: dataset FFHQBlindDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.77 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.13 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpoyydo0pd/s/GT/clip_000`
- `2.49 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpoyydo0pd/s/LQ/clip_000`
- `3.16 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.67 s)
- `3.17 s` ⬅️ DDC called sample(loader, 0) → input (3, 512, 512) float32 in [-1, 1]; GT (3, 512, 512) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
- `3.18 s` 🔎 input: one frame [512, 512, 3], 1 frame(s), values from -1.0 to 1.0, 3 channel(s)
- `3.18 s` 🔎 GT: one frame [512, 512, 3], 1 frame(s), values from -1.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `3.18 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.19 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpoyydo0pd/o/GT/clip_000`
- `3.20 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpoyydo0pd/o/LQ/clip_000`
- `3.30 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.10 s)
- `3.30 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.30 s` 🔎 draw 1: 26 calls recorded, 21 different functions
- `3.30 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.30 s` 🔎 draw 2: 26 calls recorded, 21 different functions
- `3.30 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.30 s` 🔎 draw 3: 26 calls recorded, 21 different functions
- `3.30 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.30 s` 🔎 draw 4: 26 calls recorded, 21 different functions
- `3.30 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.30 s` 🔎 draw 5: 26 calls recorded, 21 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.31 s` 🔎 draw 6: 26 calls recorded, 21 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.31 s` 🔎 draw 7: 26 calls recorded, 21 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.31 s` 🔎 draw 8: 26 calls recorded, 21 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 8) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000007.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.31 s` 🔎 draw 9: 26 calls recorded, 21 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 9) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000006.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.31 s` 🔎 draw 10: 26 calls recorded, 21 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 10) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000005.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.31 s` 🔎 draw 11: 26 calls recorded, 21 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 11) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000004.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `3.31 s` 🔎 draw 12: 26 calls recorded, 21 different functions
- `3.31 s` 📝 profile, operators: each of 4 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `3.31 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.71 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpoyydo0pd/c/w169_6/GT/clip_000`
- `4.10 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpoyydo0pd/c/w169_6/LQ/clip_000`
- `4.87 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.77 s)
- `4.89 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 854) float32 in [-1, 1]; GT (3, 480, 854) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `4.89 s` 🔎 source 480×854, bars every 6/10 px: delivered 480×854, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `4.91 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 854) float32 in [-1, 1]; GT (3, 480, 854) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `4.92 s` ⬅️ DDC called sample(loader, 1) → input (3, 480, 854) float32 in [-1, 1]; GT (3, 480, 854) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `4.94 s` ⬅️ DDC called sample(loader, 2) → input (3, 480, 854) float32 in [-1, 1]; GT (3, 480, 854) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `4.95 s` ⬅️ DDC called sample(loader, 3) → input (3, 480, 854) float32 in [-1, 1]; GT (3, 480, 854) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `4.97 s` ⬅️ DDC called sample(loader, 4) → input (3, 480, 854) float32 in [-1, 1]; GT (3, 480, 854) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `4.99 s` ⬅️ DDC called sample(loader, 5) → input (3, 480, 854) float32 in [-1, 1]; GT (3, 480, 854) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `5.00 s` ⬅️ DDC called sample(loader, 6) → input (3, 480, 854) float32 in [-1, 1]; GT (3, 480, 854) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `5.02 s` ⬅️ DDC called sample(loader, 7) → input (3, 480, 854) float32 in [-1, 1]; GT (3, 480, 854) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `5.33 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpoyydo0pd/c/w43_6/GT/clip_000`
- `5.63 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpoyydo0pd/c/w43_6/LQ/clip_000`
- `6.23 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.59 s)
- `6.24 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `6.44 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpoyydo0pd/c/w43_12/GT/clip_000`
- `6.64 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpoyydo0pd/c/w43_12/LQ/clip_000`
- `7.08 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.43 s)
- `7.08 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `7.09 s` 🔎 source 480×640, bars every 12/20 px: delivered 480×640, periods measured 12.1/20.0 px → scale across ×1.00, down ×1.00
- `7.10 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `7.11 s` ⬅️ DDC called sample(loader, 1) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `7.12 s` ⬅️ DDC called sample(loader, 2) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `7.13 s` ⬅️ DDC called sample(loader, 3) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `7.14 s` ⬅️ DDC called sample(loader, 4) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `7.14 s` ⬅️ DDC called sample(loader, 5) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `7.16 s` ⬅️ DDC called sample(loader, 6) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `7.17 s` ⬅️ DDC called sample(loader, 7) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `7.40 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpoyydo0pd/c/w11_6/GT/clip_000`
- `7.63 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpoyydo0pd/c/w11_6/LQ/clip_000`
- `8.09 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.46 s)
- `8.10 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 480) float32 in [-1, 1]; GT (3, 480, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `8.10 s` 🔎 source 480×480, bars every 6/10 px: delivered 480×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `8.11 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 480) float32 in [-1, 1]; GT (3, 480, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `8.12 s` ⬅️ DDC called sample(loader, 1) → input (3, 480, 480) float32 in [-1, 1]; GT (3, 480, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `8.13 s` ⬅️ DDC called sample(loader, 2) → input (3, 480, 480) float32 in [-1, 1]; GT (3, 480, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `8.14 s` ⬅️ DDC called sample(loader, 3) → input (3, 480, 480) float32 in [-1, 1]; GT (3, 480, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `8.14 s` ⬅️ DDC called sample(loader, 4) → input (3, 480, 480) float32 in [-1, 1]; GT (3, 480, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `8.15 s` ⬅️ DDC called sample(loader, 5) → input (3, 480, 480) float32 in [-1, 1]; GT (3, 480, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `8.16 s` ⬅️ DDC called sample(loader, 6) → input (3, 480, 480) float32 in [-1, 1]; GT (3, 480, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `8.17 s` ⬅️ DDC called sample(loader, 7) → input (3, 480, 480) float32 in [-1, 1]; GT (3, 480, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `8.48 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpoyydo0pd/c/w34_6/GT/clip_000`
- `8.79 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpoyydo0pd/c/w34_6/LQ/clip_000`
- `9.37 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.58 s)
- `9.39 s` ⬅️ DDC called sample(loader, 0) → input (3, 640, 480) float32 in [-1, 1]; GT (3, 640, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `9.39 s` 🔎 source 640×480, bars every 6/10 px: delivered 640×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `9.40 s` ⬅️ DDC called sample(loader, 0) → input (3, 640, 480) float32 in [-1, 1]; GT (3, 640, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `9.41 s` ⬅️ DDC called sample(loader, 1) → input (3, 640, 480) float32 in [-1, 1]; GT (3, 640, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `9.42 s` ⬅️ DDC called sample(loader, 2) → input (3, 640, 480) float32 in [-1, 1]; GT (3, 640, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `9.44 s` ⬅️ DDC called sample(loader, 3) → input (3, 640, 480) float32 in [-1, 1]; GT (3, 640, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `9.45 s` ⬅️ DDC called sample(loader, 4) → input (3, 640, 480) float32 in [-1, 1]; GT (3, 640, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `9.46 s` ⬅️ DDC called sample(loader, 5) → input (3, 640, 480) float32 in [-1, 1]; GT (3, 640, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `9.47 s` ⬅️ DDC called sample(loader, 6) → input (3, 640, 480) float32 in [-1, 1]; GT (3, 640, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `9.48 s` ⬅️ DDC called sample(loader, 7) → input (3, 640, 480) float32 in [-1, 1]; GT (3, 640, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `9.91 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpoyydo0pd/c/w916_6/GT/clip_000`
- `10.33 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpoyydo0pd/c/w916_6/LQ/clip_000`
- `11.10 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.77 s)
- `11.12 s` ⬅️ DDC called sample(loader, 0) → input (3, 854, 480) float32 in [-1, 1]; GT (3, 854, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `11.12 s` 🔎 source 854×480, bars every 6/10 px: delivered 854×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `11.14 s` ⬅️ DDC called sample(loader, 0) → input (3, 854, 480) float32 in [-1, 1]; GT (3, 854, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `11.15 s` ⬅️ DDC called sample(loader, 1) → input (3, 854, 480) float32 in [-1, 1]; GT (3, 854, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `11.17 s` ⬅️ DDC called sample(loader, 2) → input (3, 854, 480) float32 in [-1, 1]; GT (3, 854, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `11.19 s` ⬅️ DDC called sample(loader, 3) → input (3, 854, 480) float32 in [-1, 1]; GT (3, 854, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `11.20 s` ⬅️ DDC called sample(loader, 4) → input (3, 854, 480) float32 in [-1, 1]; GT (3, 854, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `11.22 s` ⬅️ DDC called sample(loader, 5) → input (3, 854, 480) float32 in [-1, 1]; GT (3, 854, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `11.23 s` ⬅️ DDC called sample(loader, 6) → input (3, 854, 480) float32 in [-1, 1]; GT (3, 854, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `11.25 s` ⬅️ DDC called sample(loader, 7) → input (3, 854, 480) float32 in [-1, 1]; GT (3, 854, 480) float32 in [-1, 1] (0.01 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.01 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `12.01 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `12.01 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpoyydo0pd/w/GT/clip_000`
- `12.01 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpoyydo0pd/w/LQ/clip_000`
- `12.11 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.10 s)
- `12.11 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.11 s` 🔎 draw 1: DDC read the frame numbers [15] in the delivered frames
- `12.11 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.11 s` 🔎 draw 2: DDC read the frame numbers [14] in the delivered frames
- `12.11 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.11 s` 🔎 draw 3: DDC read the frame numbers [13] in the delivered frames
- `12.11 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.11 s` 🔎 draw 4: DDC read the frame numbers [12] in the delivered frames
- `12.11 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.11 s` 🔎 draw 5: DDC read the frame numbers [11] in the delivered frames
- `12.11 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.11 s` 🔎 draw 6: DDC read the frame numbers [10] in the delivered frames
- `12.11 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.11 s` 🔎 draw 7: DDC read the frame numbers [9] in the delivered frames
- `12.12 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.12 s` 🔎 draw 8: DDC read the frame numbers [8] in the delivered frames
- `12.12 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `12.12 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `12.12 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpoyydo0pd/i/GT/clip_000`
- `12.13 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpoyydo0pd/i/LQ/clip_000`
- `12.24 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → FFHQBlindDataset with 16 item(s) (0.11 s)
- `12.24 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.24 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `12.24 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.24 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `12.24 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.24 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `12.24 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.24 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `12.25 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.25 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `12.25 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.25 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `12.25 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.25 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `12.25 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0.0039, 0.0039]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.25 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `12.25 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `12.25 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpoyydo0pd/r/GT/clip_000`
- `12.26 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpoyydo0pd/r/LQ/clip_000`
- `12.26 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `12.35 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.09 s)
- `12.35 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.35 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.35 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.35 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.35 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.35 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.35 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.35 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.35 s` 🔎 run 1: fingerprint of the 8 items delivered: 588e95845f3dcbf1
- `12.35 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `12.44 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQBlindDataset with 16 item(s) (0.09 s)
- `12.44 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.44 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.44 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.44 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.45 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.45 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.45 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.45 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [-1, 1]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `torchvision.transforms.functional.normalize` ×2, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` ×1, `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` ×1, `posixpath.basename` ×1 … (21 functions)
- `12.45 s` 🔎 run 2: fingerprint of the 8 items delivered: 588e95845f3dcbf1
- `12.45 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. patch = 512 (from options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `24.57 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `25.96 s` 📝 DDC ran the wizard again, in a separate process, with options/VQGAN_512_ds32_nearest_stage1.yml:datasets.train.gt_size = 256: failed: AssertionError: Wrong setting.
- `27.36 s` 📝 DDC ran the wizard again, in a separate process, with options/VQGAN_512_ds32_nearest_stage1.yml:datasets.train.gt_size = 384: failed: AssertionError: Wrong setting.
- `39.50 s` 📝 DDC ran the wizard again, in a separate process, with options/VQGAN_512_ds32_nearest_stage1.yml:datasets.train.use_hflip = False: finished
- `40.90 s` 📝 DDC ran the wizard again, in a separate process, with options/VQGAN_512_ds32_nearest_stage1.yml:datasets.train.use_corrupt = True: failed: KeyError: 'blur_kernel_size'

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `40.92 s` ❌ FAIL · requirement:patch: patch: declared 512 (options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size); stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [854, 480] delivered [854, 480]
- `40.92 s` ⏭️ SKIP · follows:patch: options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size changed to 384: the run failed: AssertionError: Wrong setting.

# What DDC did, step by step: LabDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zDDColor --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/ddcolor_lab/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/ddcolor_lab/results/rerun_1.17.1/wizard --follow-config -- python basicsr/train.py -opt options/train/train_ddcolor.yml`, from `/path/to/zDDColor`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 118.7 s: DDC wrote 36 fixture(s), called your loader's `build` 19 time(s) and `sample` 98 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:scale`, ✅ PASS `requirement:patch`, ✅ PASS `requirement:rotation`, ✅ PASS `follows:patch`, ❌ FAIL `follows:rotation` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `basicsr/train.py -opt options/train/train_ddcolor.yml` in /path/to/zDDColor and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.60 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.60 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zDDColor/.ddc_wizard_imagenet (gt)
- `1.04 s` 📝 the project created its training DataLoader: dataset LabDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.07 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.43 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpk1pkgzbg/s/GT/clip_000`
- `1.78 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpk1pkgzbg/s/LQ/clip_000`
- `2.46 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.67 s)
- `2.47 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [36.6312, 78.1985]; GT (2, 256, 256) float32 in [-100.564, 90.5788] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
- `2.47 s` 🔎 input: one frame [256, 256, 1], 1 frame(s), values from 36.631 to 78.198, 1 channel(s)
- `2.47 s` 🔎 GT: one frame [256, 256, 2], 1 frame(s), values from -100.564 to 90.579, 2 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.47 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.47 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpk1pkgzbg/o/GT/clip_000`
- `2.48 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpk1pkgzbg/o/LQ/clip_000`
- `2.58 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.10 s)
- `2.58 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.58 s` 🔎 draw 1: 21 calls recorded, 16 different functions
- `2.59 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000001.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.59 s` 🔎 draw 2: 21 calls recorded, 16 different functions
- `2.59 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000002.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.59 s` 🔎 draw 3: 21 calls recorded, 16 different functions
- `2.60 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000003.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.60 s` 🔎 draw 4: 21 calls recorded, 16 different functions
- `2.60 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000004.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.60 s` 🔎 draw 5: 21 calls recorded, 16 different functions
- `2.60 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000005.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.60 s` 🔎 draw 6: 21 calls recorded, 16 different functions
- `2.61 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000006.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.61 s` 🔎 draw 7: 21 calls recorded, 16 different functions
- `2.61 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000007.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.61 s` 🔎 draw 8: 21 calls recorded, 16 different functions
- `2.62 s` ⬅️ DDC called sample(loader, 8) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000008.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.62 s` 🔎 draw 9: 21 calls recorded, 16 different functions
- `2.62 s` ⬅️ DDC called sample(loader, 9) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000009.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.62 s` 🔎 draw 10: 21 calls recorded, 16 different functions
- `2.62 s` ⬅️ DDC called sample(loader, 10) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000010.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.62 s` 🔎 draw 11: 21 calls recorded, 16 different functions
- `2.63 s` ⬅️ DDC called sample(loader, 11) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000011.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `2.63 s` 🔎 draw 12: 21 calls recorded, 16 different functions
- `2.63 s` 📝 profile, operators: each of 3 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.63 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.02 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpk1pkgzbg/c/w169_6/GT/clip_000`
- `3.41 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpk1pkgzbg/c/w169_6/LQ/clip_000`
- `4.17 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.76 s)
- `4.18 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `4.48 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpk1pkgzbg/c/w169_12/GT/clip_000`
- `4.78 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpk1pkgzbg/c/w169_12/LQ/clip_000`
- `5.34 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.56 s)
- `5.35 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `5.56 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpk1pkgzbg/c/w169_24/GT/clip_000`
- `5.77 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpk1pkgzbg/c/w169_24/LQ/clip_000`
- `6.23 s` ➡️ DDC called build(gt_root=…/w169_24/GT, lq_root=…/w169_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.46 s)
- `6.24 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `6.24 s` 🔎 source 480×854, bars every 24/40 px: delivered 256×256, periods measured 7.2/21.3 px → scale across ×0.30, down ×0.53
- `6.25 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `6.25 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000001.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `6.26 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000002.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `6.27 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000003.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `6.27 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000004.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `6.28 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000005.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `6.29 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000006.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `6.29 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000007.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `6.59 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpk1pkgzbg/c/w43_6/GT/clip_000`
- `6.88 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpk1pkgzbg/c/w43_6/LQ/clip_000`
- `7.46 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.58 s)
- `7.47 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `7.69 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpk1pkgzbg/c/w43_12/GT/clip_000`
- `7.91 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpk1pkgzbg/c/w43_12/LQ/clip_000`
- `8.35 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.44 s)
- `8.36 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `8.52 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpk1pkgzbg/c/w43_24/GT/clip_000`
- `8.67 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpk1pkgzbg/c/w43_24/LQ/clip_000`
- `9.04 s` ➡️ DDC called build(gt_root=…/w43_24/GT, lq_root=…/w43_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.37 s)
- `9.04 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `9.04 s` 🔎 source 480×640, bars every 24/40 px: delivered 256×256, periods measured 9.5/21.3 px → scale across ×0.40, down ×0.53
- `9.05 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `9.06 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000001.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `9.06 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000002.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `9.07 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000003.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `9.07 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000004.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `9.08 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000005.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `9.09 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000006.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `9.09 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000007.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `9.33 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpk1pkgzbg/c/w11_6/GT/clip_000`
- `9.56 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpk1pkgzbg/c/w11_6/LQ/clip_000`
- `10.02 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.46 s)
- `10.03 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `10.18 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpk1pkgzbg/c/w11_12/GT/clip_000`
- `10.33 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpk1pkgzbg/c/w11_12/LQ/clip_000`
- `10.68 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.34 s)
- `10.68 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `10.69 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 6.4/10.7 px → scale across ×0.53, down ×0.53
- `10.69 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `10.70 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000001.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `10.70 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000002.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `10.71 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000003.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `10.71 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000004.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `10.72 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000005.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `10.73 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000006.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `10.73 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000007.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `11.05 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpk1pkgzbg/c/w34_6/GT/clip_000`
- `11.37 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpk1pkgzbg/c/w34_6/LQ/clip_000`
- `11.96 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.59 s)
- `11.96 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `12.17 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpk1pkgzbg/c/w34_12/GT/clip_000`
- `12.37 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpk1pkgzbg/c/w34_12/LQ/clip_000`
- `12.80 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.43 s)
- `12.81 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `12.81 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 6.4/8.0 px → scale across ×0.53, down ×0.40
- `12.82 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `12.83 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000001.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `12.84 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000002.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `12.84 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000003.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `12.85 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000004.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `12.86 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000005.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `12.86 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000006.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `12.87 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000007.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `13.29 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpk1pkgzbg/c/w916_6/GT/clip_000`
- `13.71 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpk1pkgzbg/c/w916_6/LQ/clip_000`
- `14.46 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.75 s)
- `14.47 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `14.75 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpk1pkgzbg/c/w916_12/GT/clip_000`
- `15.02 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpk1pkgzbg/c/w916_12/LQ/clip_000`
- `15.57 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.55 s)
- `15.58 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `15.79 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpk1pkgzbg/c/w916_24/GT/clip_000`
- `15.99 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpk1pkgzbg/c/w916_24/LQ/clip_000`
- `16.44 s` ➡️ DDC called build(gt_root=…/w916_24/GT, lq_root=…/w916_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.45 s)
- `16.45 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.45 s` 🔎 source 854×480, bars every 24/40 px: delivered 256×256, periods measured 12.8/12.1 px → scale across ×0.53, down ×0.30
- `16.46 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.46 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000001.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.47 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000002.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.48 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000003.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.48 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000004.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.49 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000005.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.50 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000006.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.51 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0, 100]; GT (2, 256, 256) float32 in [-93.4962, 85.7803] (0.01 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000007.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.61 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `16.61 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.61 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpk1pkgzbg/w/GT/clip_000`
- `16.62 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpk1pkgzbg/w/LQ/clip_000`
- `16.71 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.09 s)
- `16.71 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 88.8679]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.71 s` 🔎 draw 1: DDC read the frame numbers [128] in the delivered frames
- `16.72 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0, 88.9121]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000001.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.72 s` 🔎 draw 2: DDC read the frame numbers [128] in the delivered frames
- `16.72 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0, 88.9563]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000002.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.72 s` 🔎 draw 3: DDC read the frame numbers [128] in the delivered frames
- `16.72 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0, 89.0005]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000003.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.72 s` 🔎 draw 4: DDC read the frame numbers [128] in the delivered frames
- `16.72 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0, 89.0447]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000004.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.73 s` 🔎 draw 5: DDC read the frame numbers [128] in the delivered frames
- `16.73 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0, 89.0889]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000005.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.73 s` 🔎 draw 6: DDC read the frame numbers [128] in the delivered frames
- `16.73 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0, 89.1331]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000006.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.73 s` 🔎 draw 7: DDC read the frame numbers [128] in the delivered frames
- `16.73 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0, 89.1773]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000007.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.73 s` 🔎 draw 8: DDC read the frame numbers [128] in the delivered frames
- `16.73 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `16.73 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.74 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpk1pkgzbg/i/GT/clip_000`
- `16.75 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpk1pkgzbg/i/LQ/clip_000`
- `16.86 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → LabDataset with 16 item(s) (0.10 s)
- `16.86 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.86 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.86 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000001.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.86 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.86 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000002.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.86 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.87 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000003.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.87 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.87 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000004.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.87 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.88 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000005.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.88 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.88 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000006.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.88 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.88 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [53.585, 53.585]; GT (2, 256, 256) float32 in [-0.0015, 0.0028] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000007.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.88 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.88 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `16.89 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpk1pkgzbg/r/GT/clip_000`
- `16.89 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpk1pkgzbg/r/LQ/clip_000`
- `16.89 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.98 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.09 s)
- `16.98 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 88.8679]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.98 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0, 88.9121]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000001.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.98 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0, 88.9563]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000002.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.98 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0, 89.0005]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000003.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.99 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0, 89.0447]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000004.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.99 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0, 89.0889]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000005.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.99 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0, 89.1331]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000006.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.99 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0, 89.1773]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000007.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `16.99 s` 🔎 run 1: fingerprint of the 8 items delivered: e462f44b4f17f8ca
- `16.99 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `17.08 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 16 item(s) (0.09 s)
- `17.08 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0, 88.8679]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000000.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `17.09 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0, 88.9121]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000001.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `17.09 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0, 88.9563]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000002.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `17.09 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0, 89.0005]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000003.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `17.09 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0, 89.0447]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000004.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `17.09 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0, 89.0889]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000005.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `17.10 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0, 89.1331]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000006.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `17.10 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0, 89.1773]; GT (2, 256, 256) float32 in [-0.0022, 0.0042] (0.00 s)
  - your loader opened (served from the fixture): `zDDColor/.ddc_wizard_imagenet/00000007.png`
  - operations recorded: `numpy.round` ×2, `basicsr/utils/img_util.py:_totensor` ×2, `numpy.ndarray.transpose` ×2, `torch.from_numpy` ×2, `torch.Tensor.float` ×2, `basicsr/data/lab_dataset.py:LabDataset.__len__` ×1, `basicsr/data/lab_dataset.py:LabDataset.__getitem__` ×1, `basicsr/utils/file_client.py:FileClient.get` ×1 … (16 functions)
- `17.10 s` 🔎 run 2: fingerprint of the 8 items delivered: e462f44b4f17f8ca
- `17.10 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 1 (from options/train/train_ddcolor.yml: scale); patch = 256 (from options/train/train_ddcolor.yml: datasets.train.gt_size); rotation = 'none' (from options/train/train_ddcolor.yml: datasets.train.use_rot).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `34.48 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `54.85 s` 📝 DDC ran the wizard again, in a separate process, with options/train/train_ddcolor.yml:datasets.train.gt_size = 128: finished
- `72.89 s` 📝 DDC ran the wizard again, in a separate process, with options/train/train_ddcolor.yml:datasets.train.use_rot = True: finished
- `90.14 s` 📝 DDC ran the wizard again, in a separate process, with options/train/train_ddcolor.yml:datasets.train.use_hflip = False: finished
- `101.70 s` 📝 DDC ran the wizard again, in a separate process, with options/train/train_ddcolor.yml:datasets.train.do_cutmix = True: finished
- `119.27 s` 📝 DDC ran the wizard again, in a separate process, with options/train/train_ddcolor.yml:datasets.train.do_fmix = True: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `119.29 s` ✅ PASS · requirement:scale: scale: declared 1 (options/train/train_ddcolor.yml: scale); target [256, 256], input [256, 256]
- `119.29 s` ✅ PASS · requirement:patch: patch: declared 256 (options/train/train_ddcolor.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
- `119.29 s` ✅ PASS · requirement:rotation: rotation: declared 'none' (options/train/train_ddcolor.yml: datasets.train.use_rot); 0 of 5 probes rotated
- `119.29 s` ✅ PASS · follows:patch: options/train/train_ddcolor.yml: datasets.train.gt_size changed to 128: the delivery follows
- `119.29 s` ❌ FAIL · follows:rotation: options/train/train_ddcolor.yml: datasets.train.use_rot changed to True: the delivery does not follow (observed '0 of 5 probes rotated')

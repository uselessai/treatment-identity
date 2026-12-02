# What DDC did, step by step: FFHQDegradationDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zGFPGAN --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/gfpgan/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/gfpgan/results/rerun_1.17.1/wizard --follow-config --contract /home/laura/02ImproveData/github/treatment-identity/studies/loaders/gfpgan/contract.yml -- python gfpgan/train.py -opt options/train_gfpgan_v1.yml`, from `/path/to/zGFPGAN`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 53.5 s: DDC wrote 22 fixture(s), called your loader's `build` 12 time(s) and `sample` 91 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ❌ FAIL `requirement:patch`, ❌ FAIL `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `gfpgan/train.py -opt options/.ddc_wizard_train_gfpgan_v1.yml` in /path/to/zGFPGAN and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.64 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.64 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zGFPGAN/datasets/faces/validation/reference (gt), /path/to/zGFPGAN/datasets/faces/validation/input (lq), /path/to/zGFPGAN/datasets/ffhq/ffhq_512 (gt)
- `1.22 s` 📝 the project created its training DataLoader: dataset FFHQDegradationDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.53 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.90 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpomt4_i3d/s/GT/clip_000`
- `2.27 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpomt4_i3d/s/LQ/clip_000`
- `2.96 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.69 s)
- `2.99 s` ⬅️ DDC called sample(loader, 0) → input (3, 512, 512) float32 in [-0.6706, 0.702]; GT (3, 512, 512) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
- `2.99 s` 🔎 input: one frame [512, 512, 3], 1 frame(s), values from -0.671 to 0.702, 3 channel(s)
- `2.99 s` 🔎 GT: one frame [512, 512, 3], 1 frame(s), values from -1.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.99 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.00 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpomt4_i3d/o/GT/clip_000`
- `3.01 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpomt4_i3d/o/LQ/clip_000`
- `3.11 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.11 s)
- `3.15 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [-0.1451, 0.1686]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1, `basicsr.data.transforms.augment` ×1, `basicsr.data.degradations.random_mixed_kernels` ×1 … (13 functions)
- `3.15 s` 🔎 draw 1: 17 calls recorded, 13 different functions
- `3.15 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [-0.1608, 0.1843]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1, `basicsr.data.transforms.augment` ×1, `basicsr.data.degradations.random_mixed_kernels` ×1 … (16 functions)
- `3.15 s` 🔎 draw 2: 21 calls recorded, 16 different functions
- `3.15 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [-0.1843, 0.2235]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1, `basicsr.data.transforms.augment` ×1, `basicsr.data.degradations.random_mixed_kernels` ×1 … (13 functions)
- `3.15 s` 🔎 draw 3: 17 calls recorded, 13 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [-0.5137, -0.3961]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.15 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (25 functions)
- `3.31 s` 🔎 draw 4: 39 calls recorded, 25 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [-0.1294, 0.0196]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1, `basicsr.data.transforms.augment` ×1, `basicsr.data.degradations.random_mixed_kernels` ×1 … (16 functions)
- `3.31 s` 🔎 draw 5: 21 calls recorded, 16 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [-0.1608, 0.1608]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1, `basicsr.data.transforms.augment` ×1, `basicsr.data.degradations.random_mixed_kernels` ×1 … (13 functions)
- `3.31 s` 🔎 draw 6: 17 calls recorded, 13 different functions
- `3.31 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [-0.0824, 0.0745]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1, `basicsr.data.transforms.augment` ×1, `basicsr.data.degradations.random_mixed_kernels` ×1 … (13 functions)
- `3.31 s` 🔎 draw 7: 17 calls recorded, 13 different functions
- `3.32 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [-0.0353, 0.0824]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1, `basicsr.data.transforms.augment` ×1, `basicsr.data.degradations.random_mixed_kernels` ×1 … (13 functions)
- `3.32 s` 🔎 draw 8: 17 calls recorded, 13 different functions
- `3.32 s` ⬅️ DDC called sample(loader, 8) → input (3, 128, 128) float32 in [-0.3961, 0.2549]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1, `basicsr.data.transforms.augment` ×1, `basicsr.data.degradations.random_mixed_kernels` ×1 … (16 functions)
- `3.32 s` 🔎 draw 9: 21 calls recorded, 16 different functions
- `3.32 s` ⬅️ DDC called sample(loader, 9) → input (3, 128, 128) float32 in [-0.0824, 0.1059]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1, `basicsr.data.transforms.augment` ×1, `basicsr.data.degradations.random_mixed_kernels` ×1 … (13 functions)
- `3.32 s` 🔎 draw 10: 17 calls recorded, 13 different functions
- `3.32 s` ⬅️ DDC called sample(loader, 10) → input (3, 128, 128) float32 in [-0.0824, 0.0588]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1, `basicsr.data.transforms.augment` ×1, `basicsr.data.degradations.random_mixed_kernels` ×1 … (16 functions)
- `3.32 s` 🔎 draw 11: 21 calls recorded, 16 different functions
- `3.33 s` ⬅️ DDC called sample(loader, 11) → input (3, 128, 128) float32 in [-0.5059, -0.451]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `3.33 s` 🔎 draw 12: 35 calls recorded, 22 different functions
- `3.33 s` 📝 profile, operators: the calls made by 1 of 3 functions ran in different orders: gfpgan/data/ffhq_degradation_dataset.py:color_jitter_pt

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `3.33 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.73 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpomt4_i3d/c/w169_6/GT/clip_000`
- `4.14 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpomt4_i3d/c/w169_6/LQ/clip_000`
- `4.94 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.80 s)
- `4.97 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 854) float32 in [-0.8745, 0.1216]; GT (3, 480, 854) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `4.97 s` 🔎 source 480×854, bars every 6/10 px: delivered 480×854, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `5.00 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 854) float32 in [-0.9843, 0.3804]; GT (3, 480, 854) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `5.08 s` ⬅️ DDC called sample(loader, 1) → input (3, 480, 854) float32 in [-0.6863, -0.3882]; GT (3, 480, 854) float32 in [-1, 1] (0.07 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `5.11 s` ⬅️ DDC called sample(loader, 2) → input (3, 480, 854) float32 in [-0.8196, 0.2549]; GT (3, 480, 854) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `5.14 s` ⬅️ DDC called sample(loader, 3) → input (3, 480, 854) float32 in [-0.8039, 0.3333]; GT (3, 480, 854) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `5.17 s` ⬅️ DDC called sample(loader, 4) → input (3, 480, 854) float32 in [-0.7804, 0.302]; GT (3, 480, 854) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `5.20 s` ⬅️ DDC called sample(loader, 5) → input (3, 480, 854) float32 in [-0.9686, 0.2078]; GT (3, 480, 854) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `5.23 s` ⬅️ DDC called sample(loader, 6) → input (3, 480, 854) float32 in [-0.8588, 0.2863]; GT (3, 480, 854) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `5.26 s` ⬅️ DDC called sample(loader, 7) → input (3, 480, 854) float32 in [-0.5529, 0.0902]; GT (3, 480, 854) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `5.57 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpomt4_i3d/c/w43_6/GT/clip_000`
- `5.87 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpomt4_i3d/c/w43_6/LQ/clip_000`
- `6.47 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.60 s)
- `6.51 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 640) float32 in [-0.7569, 0.0824]; GT (3, 480, 640) float32 in [-1, 1] (0.04 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `6.72 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpomt4_i3d/c/w43_12/GT/clip_000`
- `6.93 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpomt4_i3d/c/w43_12/LQ/clip_000`
- `7.37 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.45 s)
- `7.41 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 640) float32 in [-0.8039, -0.2784]; GT (3, 480, 640) float32 in [-1, 1] (0.04 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `7.42 s` 🔎 source 480×640, bars every 12/20 px: delivered 480×640, periods measured 12.1/20.0 px → scale across ×1.00, down ×1.00
- `7.44 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 640) float32 in [-0.9451, 0.4745]; GT (3, 480, 640) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `7.46 s` ⬅️ DDC called sample(loader, 1) → input (3, 480, 640) float32 in [-1, 1]; GT (3, 480, 640) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `7.50 s` ⬅️ DDC called sample(loader, 2) → input (3, 480, 640) float32 in [-1, 0.2]; GT (3, 480, 640) float32 in [-1, 1] (0.04 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `7.54 s` ⬅️ DDC called sample(loader, 3) → input (3, 480, 640) float32 in [-0.6235, 0.451]; GT (3, 480, 640) float32 in [-1, 1] (0.04 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `7.57 s` ⬅️ DDC called sample(loader, 4) → input (3, 480, 640) float32 in [-0.9608, 0.6863]; GT (3, 480, 640) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `7.59 s` ⬅️ DDC called sample(loader, 5) → input (3, 480, 640) float32 in [-1, 0.9922]; GT (3, 480, 640) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `7.61 s` ⬅️ DDC called sample(loader, 6) → input (3, 480, 640) float32 in [-1, 0.9843]; GT (3, 480, 640) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `7.63 s` ⬅️ DDC called sample(loader, 7) → input (3, 480, 640) float32 in [-1, 0.6314]; GT (3, 480, 640) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `7.87 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpomt4_i3d/c/w11_6/GT/clip_000`
- `8.12 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpomt4_i3d/c/w11_6/LQ/clip_000`
- `8.59 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.47 s)
- `8.61 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 480) float32 in [-0.7255, 0.2784]; GT (3, 480, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `8.61 s` 🔎 source 480×480, bars every 6/10 px: delivered 480×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `8.63 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 480) float32 in [-0.8275, 0.3255]; GT (3, 480, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `8.65 s` ⬅️ DDC called sample(loader, 1) → input (3, 480, 480) float32 in [-0.7333, 0.3255]; GT (3, 480, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `8.71 s` ⬅️ DDC called sample(loader, 2) → input (3, 480, 480) float32 in [-0.9451, -0.0824]; GT (3, 480, 480) float32 in [-1, 1] (0.06 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `8.73 s` ⬅️ DDC called sample(loader, 3) → input (3, 480, 480) float32 in [-0.7725, 0.1608]; GT (3, 480, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `8.74 s` ⬅️ DDC called sample(loader, 4) → input (3, 480, 480) float32 in [-1, 1]; GT (3, 480, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `8.77 s` ⬅️ DDC called sample(loader, 5) → input (3, 480, 480) float32 in [-0.4667, 0.2157]; GT (3, 480, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `8.80 s` ⬅️ DDC called sample(loader, 6) → input (3, 480, 480) float32 in [-0.8745, 0.1294]; GT (3, 480, 480) float32 in [-1, 1] (0.04 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `8.82 s` ⬅️ DDC called sample(loader, 7) → input (3, 480, 480) float32 in [-0.702, 0.2706]; GT (3, 480, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `9.14 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpomt4_i3d/c/w34_6/GT/clip_000`
- `9.46 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpomt4_i3d/c/w34_6/LQ/clip_000`
- `10.06 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.60 s)
- `10.11 s` ⬅️ DDC called sample(loader, 0) → input (3, 640, 480) float32 in [-0.8745, 0.0353]; GT (3, 640, 480) float32 in [-1, 1] (0.04 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `10.11 s` 🔎 source 640×480, bars every 6/10 px: delivered 640×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `10.15 s` ⬅️ DDC called sample(loader, 0) → input (3, 640, 480) float32 in [-0.6235, 0.3333]; GT (3, 640, 480) float32 in [-1, 1] (0.05 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `10.18 s` ⬅️ DDC called sample(loader, 1) → input (3, 640, 480) float32 in [-0.8824, 0.349]; GT (3, 640, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `10.21 s` ⬅️ DDC called sample(loader, 2) → input (3, 640, 480) float32 in [-0.7412, 0.1294]; GT (3, 640, 480) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `10.25 s` ⬅️ DDC called sample(loader, 3) → input (3, 640, 480) float32 in [-0.6157, 0.4118]; GT (3, 640, 480) float32 in [-1, 1] (0.04 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `10.27 s` ⬅️ DDC called sample(loader, 4) → input (3, 640, 480) float32 in [-1, 1]; GT (3, 640, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `10.33 s` ⬅️ DDC called sample(loader, 5) → input (3, 640, 480) float32 in [-0.8039, -0.0588]; GT (3, 640, 480) float32 in [-1, 1] (0.06 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `10.35 s` ⬅️ DDC called sample(loader, 6) → input (3, 640, 480) float32 in [-0.9451, 0.1765]; GT (3, 640, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `10.37 s` ⬅️ DDC called sample(loader, 7) → input (3, 640, 480) float32 in [-0.8588, 0.3569]; GT (3, 640, 480) float32 in [-1, 1] (0.02 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `10.80 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpomt4_i3d/c/w916_6/GT/clip_000`
- `11.24 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpomt4_i3d/c/w916_6/LQ/clip_000`
- `12.03 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.79 s)
- `12.06 s` ⬅️ DDC called sample(loader, 0) → input (3, 854, 480) float32 in [-0.4902, 0.2]; GT (3, 854, 480) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `12.06 s` 🔎 source 854×480, bars every 6/10 px: delivered 854×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `12.09 s` ⬅️ DDC called sample(loader, 0) → input (3, 854, 480) float32 in [-0.5059, 0.1608]; GT (3, 854, 480) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `12.16 s` ⬅️ DDC called sample(loader, 1) → input (3, 854, 480) float32 in [-0.9765, 0.8039]; GT (3, 854, 480) float32 in [-1, 1] (0.07 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `12.19 s` ⬅️ DDC called sample(loader, 2) → input (3, 854, 480) float32 in [-0.5686, 0.2314]; GT (3, 854, 480) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `12.22 s` ⬅️ DDC called sample(loader, 3) → input (3, 854, 480) float32 in [-0.6784, 0.3098]; GT (3, 854, 480) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `12.25 s` ⬅️ DDC called sample(loader, 4) → input (3, 854, 480) float32 in [-0.4824, 0.2235]; GT (3, 854, 480) float32 in [-1, 1] (0.03 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `12.29 s` ⬅️ DDC called sample(loader, 5) → input (3, 854, 480) float32 in [-0.4588, 0.1451]; GT (3, 854, 480) float32 in [-1, 1] (0.04 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `12.32 s` ⬅️ DDC called sample(loader, 6) → input (3, 854, 480) float32 in [-0.4824, 0.4039]; GT (3, 854, 480) float32 in [-1, 1] (0.04 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `12.39 s` ⬅️ DDC called sample(loader, 7) → input (3, 854, 480) float32 in [-0.6392, 0.5216]; GT (3, 854, 480) float32 in [-1, 1] (0.07 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.20 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `13.20 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.20 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpomt4_i3d/w/GT/clip_000`
- `13.21 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpomt4_i3d/w/LQ/clip_000`
- `13.31 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.10 s)
- `13.31 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [-0.9294, -0.8275]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.31 s` 🔎 draw 1: DDC read the frame numbers [15] in the delivered frames
- `13.31 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [-0.9686, -0.9059]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.31 s` 🔎 draw 2: DDC read the frame numbers [14] in the delivered frames
- `13.31 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [-1, -0.7725]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.31 s` 🔎 draw 3: DDC read the frame numbers [13] in the delivered frames
- `13.31 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [-0.9451, -0.7569]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.31 s` 🔎 draw 4: DDC read the frame numbers [12] in the delivered frames
- `13.31 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [-0.9686, -0.8431]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.31 s` 🔎 draw 5: DDC read the frame numbers [11] in the delivered frames
- `13.31 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [-0.9451, -0.8745]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.32 s` 🔎 draw 6: DDC read the frame numbers [10] in the delivered frames
- `13.32 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [-0.9686, -0.8353]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.32 s` 🔎 draw 7: DDC read the frame numbers [9] in the delivered frames
- `13.32 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [-1, -0.8824]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.32 s` 🔎 draw 8: DDC read the frame numbers [8] in the delivered frames
- `13.32 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `13.32 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.33 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpomt4_i3d/i/GT/clip_000`
- `13.34 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpomt4_i3d/i/LQ/clip_000`
- `13.45 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → FFHQDegradationDataset with 16 item(s) (0.11 s)
- `13.45 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [-0.1451, 0.1686]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.45 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.45 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [-0.1608, 0.1843]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.45 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.46 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [-0.1843, 0.2235]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.46 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.46 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [-0.5137, -0.3961]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.46 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.46 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [-0.1294, 0.0196]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.46 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.46 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [-0.1608, 0.1608]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.46 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.46 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [-0.0824, 0.0745]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.46 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.46 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [-0.0353, 0.0824]; GT (3, 128, 128) float32 in [0.0039, 0.0039] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.46 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.46 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `13.47 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpomt4_i3d/r/GT/clip_000`
- `13.47 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpomt4_i3d/r/LQ/clip_000`
- `13.47 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.57 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.10 s)
- `13.57 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [-0.9294, -0.8275]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.57 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [-0.9686, -0.9059]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.57 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [-1, -0.7725]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.57 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [-0.9451, -0.7569]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.57 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [-0.9686, -0.8431]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.58 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [-0.9451, -0.8745]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.58 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [-0.9686, -0.8353]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.58 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [-1, -0.8824]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.58 s` 🔎 run 1: fingerprint of the 8 items delivered: 3ada09e6bcc4244c
- `13.58 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.68 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 16 item(s) (0.10 s)
- `13.68 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [-0.9294, -0.8275]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000015.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.68 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [-0.9686, -0.9059]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000014.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.68 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [-1, -0.7725]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000013.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.68 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [-0.9451, -0.7569]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000012.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.68 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [-0.9686, -0.8431]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.68 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [-0.9451, -0.8745]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.68 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [-0.9686, -0.8353]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.68 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [-1, -0.8824]; GT (3, 64, 64) float32 in [-1, 1] (0.00 s)
  - your loader opened (served from the fixture): `ffhq/ffhq_512/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `torch.tensor` ×4, `torch.Tensor.uniform_` ×4, `torch.Tensor.item` ×4, `torchvision.transforms.functional.normalize` ×2, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` ×1, `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1 … (22 functions)
- `13.68 s` 🔎 run 2: fingerprint of the 8 items delivered: 3ada09e6bcc4244c
- `13.68 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. patch = 512 (from /home/laura/02ImproveData/github/treatment-identity/studies/loaders/gfpgan/contract.yml).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `26.81 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `40.87 s` 📝 DDC ran the wizard again, in a separate process, with options/train_gfpgan_v1.yml:datasets.train.out_size = 256: finished
- `54.14 s` 📝 DDC ran the wizard again, in a separate process, with options/train_gfpgan_v1.yml:datasets.train.use_hflip = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `54.16 s` ❌ FAIL · requirement:patch: patch: declared 512 (/home/laura/02ImproveData/github/treatment-identity/studies/loaders/gfpgan/contract.yml); stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [854, 480] delivered [854, 480]
- `54.16 s` ❌ FAIL · follows:patch: options/train_gfpgan_v1.yml: datasets.train.out_size changed to 256: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [512, 512]}, {'stored': [480, 854], 'delivered': [480, 854]}, {'stored': [480, 640], 'delivered': [480, 640]}, {'stored': [480, 480], 'delivered': [480, 480]}, {'stored': [640, 480], 'delivered': [640, 480]}, {'stored': [854, 480], 'delivered': [854, 480]}])

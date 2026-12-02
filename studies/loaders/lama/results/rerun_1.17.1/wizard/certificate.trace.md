# What DDC did, step by step: InpaintingTrainDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zLaMa --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/lama/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/lama/results/rerun_1.17.1/wizard --follow-config --contract /home/laura/02ImproveData/github/treatment-identity/studies/loaders/lama/contract.yml -- python bin/train.py -cn lama-fourier-celeba location=celeba_example location.data_root_dir=/path/to/zLaMa/celeba-hq-dataset/ location.out_root_dir=/path/to/zLaMa/experiments/ location.tb_dir=/path/to/zLaMa/tb_logs/ location.pretrained_models=/path/to/zLaMa/ trainer.kwargs.gpus=0 trainer.kwargs.accelerator=null trainer.kwargs.num_sanity_val_steps=0`, from `/path/to/zLaMa`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 56.2 s: DDC wrote 22 fixture(s), called your loader's `build` 12 time(s) and `sample` 91 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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

DDC runs `bin/train.py -cn lama-fourier-celeba location=celeba_example location.data_root_dir=/path/to/zLaMa/celeba-hq-dataset/ location.out_root_dir=/path/to/zLaMa/experiments/ location.tb_dir=/path/to/zLaMa/tb_logs/ location.pretrained_models=/path/to/zLaMa/ trainer.kwargs.gpus=0 trainer.kwargs.accelerator=null trainer.kwargs.num_sanity_val_steps=0` in /path/to/zLaMa and stops it when the project creates the DataLoader of its training set, before any training step.

- `4.15 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `4.15 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zLaMa/celeba-hq-dataset/train_256 (gt), /path/to/zLaMa/celeba-hq-dataset/val_256 (gt)

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `21.04 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `21.39 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpe8wz9gnf/s/GT/clip_000`
- `21.73 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpe8wz9gnf/s/LQ/clip_000`
- `22.38 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.64 s)
- `22.39 s` ⬅️ DDC called sample(loader, 0) → input (3, 512, 512) float32 in [0, 1]; GT (3, 512, 512) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
- `22.39 s` 🔎 input: one frame [512, 512, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `22.39 s` 🔎 GT: one frame [512, 512, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `22.39 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `22.40 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpe8wz9gnf/o/GT/clip_000`
- `22.41 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpe8wz9gnf/o/LQ/clip_000`
- `22.50 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.09 s)
- `22.50 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×9, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1, `numpy.issubdtype` ×1 … (11 functions)
- `22.50 s` 🔎 draw 1: 19 calls recorded, 11 different functions
- `22.50 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000014.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×5, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1, `numpy.issubdtype` ×1 … (11 functions)
- `22.50 s` 🔎 draw 2: 15 calls recorded, 11 different functions
- `22.50 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000013.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×13, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1, `numpy.issubdtype` ×1 … (11 functions)
- `22.50 s` 🔎 draw 3: 23 calls recorded, 11 different functions
- `22.50 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000012.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×17, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1, `numpy.issubdtype` ×1 … (11 functions)
- `22.50 s` 🔎 draw 4: 27 calls recorded, 11 different functions
- `22.50 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000011.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×58, `numpy.core.overrides.clip` ×28, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `22.50 s` 🔎 draw 5: 97 calls recorded, 13 different functions
- `22.51 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000010.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×79, `numpy.core.overrides.clip` ×40, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `22.51 s` 🔎 draw 6: 130 calls recorded, 13 different functions
- `22.51 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000009.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×5, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1, `numpy.issubdtype` ×1 … (11 functions)
- `22.51 s` 🔎 draw 7: 15 calls recorded, 11 different functions
- `22.51 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000008.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×9, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1, `numpy.issubdtype` ×1 … (11 functions)
- `22.51 s` 🔎 draw 8: 19 calls recorded, 11 different functions
- `22.51 s` ⬅️ DDC called sample(loader, 8) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000007.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×31, `numpy.core.overrides.clip` ×16, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `22.51 s` 🔎 draw 9: 58 calls recorded, 13 different functions
- `22.51 s` ⬅️ DDC called sample(loader, 9) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000006.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×17, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1, `numpy.issubdtype` ×1 … (11 functions)
- `22.51 s` 🔎 draw 10: 27 calls recorded, 11 different functions
- `22.51 s` ⬅️ DDC called sample(loader, 10) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000005.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×17, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1, `numpy.issubdtype` ×1 … (11 functions)
- `22.51 s` 🔎 draw 11: 27 calls recorded, 11 different functions
- `22.52 s` ⬅️ DDC called sample(loader, 11) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000004.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `22.52 s` 🔎 draw 12: 20 calls recorded, 13 different functions
- `22.52 s` 📝 profile, operators: each of 3 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `22.52 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `22.91 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpe8wz9gnf/c/w169_6/GT/clip_000`
- `23.30 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpe8wz9gnf/c/w169_6/LQ/clip_000`
- `24.04 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.73 s)
- `24.05 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 854) float32 in [0, 1]; GT (3, 480, 854) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `24.05 s` 🔎 source 480×854, bars every 6/10 px: delivered 480×854, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `24.06 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 854) float32 in [0, 1]; GT (3, 480, 854) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `24.07 s` ⬅️ DDC called sample(loader, 1) → input (3, 480, 854) float32 in [0, 1]; GT (3, 480, 854) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000014.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `24.09 s` ⬅️ DDC called sample(loader, 2) → input (3, 480, 854) float32 in [0, 1]; GT (3, 480, 854) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000013.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `24.10 s` ⬅️ DDC called sample(loader, 3) → input (3, 480, 854) float32 in [0, 1]; GT (3, 480, 854) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000012.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `24.11 s` ⬅️ DDC called sample(loader, 4) → input (3, 480, 854) float32 in [0, 1]; GT (3, 480, 854) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000011.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `24.12 s` ⬅️ DDC called sample(loader, 5) → input (3, 480, 854) float32 in [0, 1]; GT (3, 480, 854) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000010.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `24.13 s` ⬅️ DDC called sample(loader, 6) → input (3, 480, 854) float32 in [0, 1]; GT (3, 480, 854) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000009.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `24.14 s` ⬅️ DDC called sample(loader, 7) → input (3, 480, 854) float32 in [0, 1]; GT (3, 480, 854) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000008.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `24.44 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpe8wz9gnf/c/w43_6/GT/clip_000`
- `24.73 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpe8wz9gnf/c/w43_6/LQ/clip_000`
- `25.31 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.57 s)
- `25.32 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 640) float32 in [0, 1]; GT (3, 480, 640) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `25.52 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpe8wz9gnf/c/w43_12/GT/clip_000`
- `25.72 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpe8wz9gnf/c/w43_12/LQ/clip_000`
- `26.14 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.42 s)
- `26.15 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 640) float32 in [0, 1]; GT (3, 480, 640) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `26.15 s` 🔎 source 480×640, bars every 12/20 px: delivered 480×640, periods measured 12.1/20.0 px → scale across ×1.00, down ×1.00
- `26.16 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 640) float32 in [0, 1]; GT (3, 480, 640) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `26.16 s` ⬅️ DDC called sample(loader, 1) → input (3, 480, 640) float32 in [0, 1]; GT (3, 480, 640) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000014.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `26.17 s` ⬅️ DDC called sample(loader, 2) → input (3, 480, 640) float32 in [0, 1]; GT (3, 480, 640) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000013.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `26.18 s` ⬅️ DDC called sample(loader, 3) → input (3, 480, 640) float32 in [0, 1]; GT (3, 480, 640) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000012.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `26.18 s` ⬅️ DDC called sample(loader, 4) → input (3, 480, 640) float32 in [0, 1]; GT (3, 480, 640) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000011.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `26.19 s` ⬅️ DDC called sample(loader, 5) → input (3, 480, 640) float32 in [0, 1]; GT (3, 480, 640) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000010.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `26.20 s` ⬅️ DDC called sample(loader, 6) → input (3, 480, 640) float32 in [0, 1]; GT (3, 480, 640) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000009.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `26.20 s` ⬅️ DDC called sample(loader, 7) → input (3, 480, 640) float32 in [0, 1]; GT (3, 480, 640) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000008.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `26.44 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpe8wz9gnf/c/w11_6/GT/clip_000`
- `26.66 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpe8wz9gnf/c/w11_6/LQ/clip_000`
- `27.11 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.45 s)
- `27.12 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 480) float32 in [0, 1]; GT (3, 480, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `27.12 s` 🔎 source 480×480, bars every 6/10 px: delivered 480×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `27.13 s` ⬅️ DDC called sample(loader, 0) → input (3, 480, 480) float32 in [0, 1]; GT (3, 480, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `27.13 s` ⬅️ DDC called sample(loader, 1) → input (3, 480, 480) float32 in [0, 1]; GT (3, 480, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000014.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `27.14 s` ⬅️ DDC called sample(loader, 2) → input (3, 480, 480) float32 in [0, 1]; GT (3, 480, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000013.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `27.15 s` ⬅️ DDC called sample(loader, 3) → input (3, 480, 480) float32 in [0, 1]; GT (3, 480, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000012.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `27.15 s` ⬅️ DDC called sample(loader, 4) → input (3, 480, 480) float32 in [0, 1]; GT (3, 480, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000011.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `27.16 s` ⬅️ DDC called sample(loader, 5) → input (3, 480, 480) float32 in [0, 1]; GT (3, 480, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000010.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `27.17 s` ⬅️ DDC called sample(loader, 6) → input (3, 480, 480) float32 in [0, 1]; GT (3, 480, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000009.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `27.17 s` ⬅️ DDC called sample(loader, 7) → input (3, 480, 480) float32 in [0, 1]; GT (3, 480, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000008.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `27.48 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpe8wz9gnf/c/w34_6/GT/clip_000`
- `27.79 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpe8wz9gnf/c/w34_6/LQ/clip_000`
- `28.37 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.57 s)
- `28.37 s` ⬅️ DDC called sample(loader, 0) → input (3, 640, 480) float32 in [0, 1]; GT (3, 640, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `28.38 s` 🔎 source 640×480, bars every 6/10 px: delivered 640×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `28.39 s` ⬅️ DDC called sample(loader, 0) → input (3, 640, 480) float32 in [0, 1]; GT (3, 640, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `28.39 s` ⬅️ DDC called sample(loader, 1) → input (3, 640, 480) float32 in [0, 1]; GT (3, 640, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000014.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `28.40 s` ⬅️ DDC called sample(loader, 2) → input (3, 640, 480) float32 in [0, 1]; GT (3, 640, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000013.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `28.41 s` ⬅️ DDC called sample(loader, 3) → input (3, 640, 480) float32 in [0, 1]; GT (3, 640, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000012.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `28.42 s` ⬅️ DDC called sample(loader, 4) → input (3, 640, 480) float32 in [0, 1]; GT (3, 640, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000011.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `28.43 s` ⬅️ DDC called sample(loader, 5) → input (3, 640, 480) float32 in [0, 1]; GT (3, 640, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000010.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `28.44 s` ⬅️ DDC called sample(loader, 6) → input (3, 640, 480) float32 in [0, 1]; GT (3, 640, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000009.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `28.44 s` ⬅️ DDC called sample(loader, 7) → input (3, 640, 480) float32 in [0, 1]; GT (3, 640, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000008.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `28.88 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpe8wz9gnf/c/w916_6/GT/clip_000`
- `29.31 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpe8wz9gnf/c/w916_6/LQ/clip_000`
- `30.07 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.76 s)
- `30.08 s` ⬅️ DDC called sample(loader, 0) → input (3, 854, 480) float32 in [0, 1]; GT (3, 854, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `30.08 s` 🔎 source 854×480, bars every 6/10 px: delivered 854×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `30.09 s` ⬅️ DDC called sample(loader, 0) → input (3, 854, 480) float32 in [0, 1]; GT (3, 854, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `30.11 s` ⬅️ DDC called sample(loader, 1) → input (3, 854, 480) float32 in [0, 1]; GT (3, 854, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000014.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `30.12 s` ⬅️ DDC called sample(loader, 2) → input (3, 854, 480) float32 in [0, 1]; GT (3, 854, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000013.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `30.13 s` ⬅️ DDC called sample(loader, 3) → input (3, 854, 480) float32 in [0, 1]; GT (3, 854, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000012.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `30.14 s` ⬅️ DDC called sample(loader, 4) → input (3, 854, 480) float32 in [0, 1]; GT (3, 854, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000011.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `30.15 s` ⬅️ DDC called sample(loader, 5) → input (3, 854, 480) float32 in [0, 1]; GT (3, 854, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000010.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `30.16 s` ⬅️ DDC called sample(loader, 6) → input (3, 854, 480) float32 in [0, 1]; GT (3, 854, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000009.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `30.17 s` ⬅️ DDC called sample(loader, 7) → input (3, 854, 480) float32 in [0, 1]; GT (3, 854, 480) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000008.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.01 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `31.01 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `31.02 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpe8wz9gnf/w/GT/clip_000`
- `31.02 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpe8wz9gnf/w/LQ/clip_000`
- `31.11 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.09 s)
- `31.11 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.11 s` 🔎 draw 1: DDC read the frame numbers [15] in the delivered frames
- `31.11 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 0.0549]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000014.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.11 s` 🔎 draw 2: DDC read the frame numbers [14] in the delivered frames
- `31.11 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 0]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000013.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.11 s` 🔎 draw 3: DDC read the frame numbers [13] in the delivered frames
- `31.11 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000012.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.11 s` 🔎 draw 4: DDC read the frame numbers [12] in the delivered frames
- `31.11 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000011.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.11 s` 🔎 draw 5: DDC read the frame numbers [11] in the delivered frames
- `31.11 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000010.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.11 s` 🔎 draw 6: DDC read the frame numbers [10] in the delivered frames
- `31.11 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 0]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000009.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.11 s` 🔎 draw 7: DDC read the frame numbers [9] in the delivered frames
- `31.11 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000008.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.11 s` 🔎 draw 8: DDC read the frame numbers [8] in the delivered frames
- `31.11 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `31.11 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `31.12 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpe8wz9gnf/i/GT/clip_000`
- `31.13 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpe8wz9gnf/i/LQ/clip_000`
- `31.23 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → InpaintingTrainDataset with 16 item(s) (0.10 s)
- `31.23 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.23 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `31.23 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000014.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.23 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `31.23 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000013.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.23 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `31.23 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000012.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.23 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `31.23 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000011.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.23 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `31.23 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000010.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.23 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `31.23 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000009.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.23 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `31.23 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 0.502]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000008.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.23 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `31.23 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `31.23 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpe8wz9gnf/r/GT/clip_000`
- `31.24 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpe8wz9gnf/r/LQ/clip_000`
- `31.24 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `31.32 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.08 s)
- `31.32 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.32 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 0.0549]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000014.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.32 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 0]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000013.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.32 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000012.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.32 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000011.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.32 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000010.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.32 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 0]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000009.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.32 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000008.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.32 s` 🔎 run 1: fingerprint of the 8 items delivered: cc5fcc844e9b1e31
- `31.32 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `31.40 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 16 item(s) (0.08 s)
- `31.41 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000015.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.41 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 0.0549]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000014.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.41 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 0]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000013.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.41 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000012.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.41 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000011.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.41 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000010.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.41 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 0]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000009.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.41 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `celeba-hq-dataset/train_256/00000008.jpg`
  - operations recorded: `numpy.random.mtrand.RandomState.randint` ×7, `numpy.core.overrides.clip` ×2, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__len__` ×1, `saicinpainting/training/data/datasets.py:InpaintingTrainDataset.__getitem__` ×1, `albumentations.core.composition.__call__` ×1, `numpy.core.overrides.transpose` ×1, `saicinpainting/training/data/masks.py:MixedMaskGenerator.__call__` ×1, `numpy.random.mtrand.RandomState.choice` ×1 … (13 functions)
- `31.41 s` 🔎 run 2: fingerprint of the 8 items delivered: cc5fcc844e9b1e31
- `31.41 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. patch = 256 (from /home/laura/02ImproveData/github/treatment-identity/studies/loaders/lama/contract.yml).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `46.06 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `60.27 s` 📝 DDC ran the wizard again, in a separate process, with configs/training/data/abl-04-256-mh-dist-celeba.yaml:train.out_size = 128: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `60.38 s` ❌ FAIL · requirement:patch: patch: declared 256 (/home/laura/02ImproveData/github/treatment-identity/studies/loaders/lama/contract.yml); stored stream fixture delivered [512, 512]; stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [854, 480] delivered [854, 480]
- `60.38 s` ❌ FAIL · follows:patch: configs/training/data/abl-04-256-mh-dist-celeba.yaml: train.out_size changed to 128: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [512, 512]}, {'stored': [480, 854], 'delivered': [480, 854]}, {'stored': [480, 640], 'delivered': [480, 640]}, {'stored': [480, 480], 'delivered': [480, 480]}, {'stored': [640, 480], 'delivered': [640, 480]}, {'stored': [854, 480], 'delivered': [854, 480]}])

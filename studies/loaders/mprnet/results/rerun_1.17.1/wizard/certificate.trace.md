# What DDC did, step by step: DataLoaderTrain

Run with `python -m treatment_identity.wizard --cwd /path/to/zMPRNet/Denoising --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/mprnet/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/mprnet/results/rerun_1.17.1/wizard --follow-config -- python train.py`, from `/path/to/zMPRNet/Denoising`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 42.6 s: DDC wrote 20 fixture(s), called your loader's `build` 11 time(s) and `sample` 90 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:patch`, ✅ PASS `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `train.py` in /path/to/zMPRNet/Denoising and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.58 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.58 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zMPRNet/Denoising/Datasets/SIDD/train/target (gt), /path/to/zMPRNet/Denoising/Datasets/SIDD/train/input (lq), /path/to/zMPRNet/Denoising/Datasets/SIDD/val (gt)
- `1.38 s` 📝 the project created its training DataLoader: dataset DataLoaderTrain; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.39 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.73 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmps299io_l/s/GT/clip_000`
- `2.08 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmps299io_l/s/LQ/clip_000`
- `2.72 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 16 item(s) (0.64 s)
- `2.73 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
- `2.73 s` 🔎 input: one frame [128, 128, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `2.73 s` 🔎 GT: one frame [128, 128, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.73 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.74 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmps299io_l/o/GT/clip_000`
- `2.75 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmps299io_l/o/LQ/clip_000`
- `2.83 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 16 item(s) (0.08 s)
- `2.83 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1, `posixpath.split` ×1, `posixpath.splitext` ×1
- `2.83 s` 🔎 draw 1: 12 calls recorded, 8 different functions
- `2.84 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000001.png`, `train/target/00000001.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `2.84 s` 🔎 draw 2: 16 calls recorded, 10 different functions
- `2.84 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000002.png`, `train/target/00000002.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1, `posixpath.split` ×1 … (9 functions)
- `2.84 s` 🔎 draw 3: 14 calls recorded, 9 different functions
- `2.84 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000003.png`, `train/target/00000003.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1, `posixpath.split` ×1 … (9 functions)
- `2.84 s` 🔎 draw 4: 14 calls recorded, 9 different functions
- `2.84 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000004.png`, `train/target/00000004.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1, `posixpath.split` ×1 … (9 functions)
- `2.84 s` 🔎 draw 5: 14 calls recorded, 9 different functions
- `2.85 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000005.png`, `train/target/00000005.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1, `posixpath.split` ×1 … (9 functions)
- `2.85 s` 🔎 draw 6: 14 calls recorded, 9 different functions
- `2.85 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000006.png`, `train/target/00000006.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `2.85 s` 🔎 draw 7: 16 calls recorded, 10 different functions
- `2.85 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000007.png`, `train/target/00000007.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `2.85 s` 🔎 draw 8: 16 calls recorded, 10 different functions
- `2.85 s` ⬅️ DDC called sample(loader, 8) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000008.png`, `train/target/00000008.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1, `posixpath.split` ×1, `posixpath.splitext` ×1
- `2.85 s` 🔎 draw 9: 12 calls recorded, 8 different functions
- `2.85 s` ⬅️ DDC called sample(loader, 9) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000009.png`, `train/target/00000009.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1, `posixpath.split` ×1, `posixpath.splitext` ×1
- `2.85 s` 🔎 draw 10: 12 calls recorded, 8 different functions
- `2.85 s` ⬅️ DDC called sample(loader, 10) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000010.png`, `train/target/00000010.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1, `posixpath.split` ×1, `posixpath.splitext` ×1
- `2.85 s` 🔎 draw 11: 12 calls recorded, 8 different functions
- `2.86 s` ⬅️ DDC called sample(loader, 11) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000011.png`, `train/target/00000011.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `2.86 s` 🔎 draw 12: 16 calls recorded, 10 different functions
- `2.86 s` 📝 profile, operators: each of 1 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.86 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.27 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmps299io_l/c/w169_6/GT/clip_000`
- `3.68 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmps299io_l/c/w169_6/LQ/clip_000`
- `4.44 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 16 item(s) (0.76 s)
- `4.46 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `4.46 s` 🔎 source 480×854, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `4.47 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `4.49 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000001.png`, `train/target/00000001.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `4.51 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000002.png`, `train/target/00000002.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `4.53 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000003.png`, `train/target/00000003.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `4.55 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000004.png`, `train/target/00000004.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `4.57 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000005.png`, `train/target/00000005.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `4.59 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000006.png`, `train/target/00000006.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `4.61 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000007.png`, `train/target/00000007.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `4.92 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmps299io_l/c/w43_6/GT/clip_000`
- `5.23 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmps299io_l/c/w43_6/LQ/clip_000`
- `5.79 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 16 item(s) (0.57 s)
- `5.81 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `5.81 s` 🔎 source 480×640, bars every 6/10 px: delivered 128×128, periods measured 9.9/6.1 px → scale across ×1.64, down ×0.61
- `5.82 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `5.83 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000001.png`, `train/target/00000001.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `5.84 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000002.png`, `train/target/00000002.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `5.86 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000003.png`, `train/target/00000003.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `5.87 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000004.png`, `train/target/00000004.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `5.88 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000005.png`, `train/target/00000005.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `5.89 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000006.png`, `train/target/00000006.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `5.91 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000007.png`, `train/target/00000007.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `6.14 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmps299io_l/c/w11_6/GT/clip_000`
- `6.38 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmps299io_l/c/w11_6/LQ/clip_000`
- `6.82 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 16 item(s) (0.43 s)
- `6.83 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `6.83 s` 🔎 source 480×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `6.83 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `6.84 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000001.png`, `train/target/00000001.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `6.85 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000002.png`, `train/target/00000002.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `6.86 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000003.png`, `train/target/00000003.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `6.87 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000004.png`, `train/target/00000004.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `6.88 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000005.png`, `train/target/00000005.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `6.89 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000006.png`, `train/target/00000006.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `6.90 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000007.png`, `train/target/00000007.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `7.21 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmps299io_l/c/w34_6/GT/clip_000`
- `7.51 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmps299io_l/c/w34_6/LQ/clip_000`
- `8.07 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 16 item(s) (0.56 s)
- `8.08 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `8.08 s` 🔎 source 640×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `8.10 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `8.11 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000001.png`, `train/target/00000001.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `8.12 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000002.png`, `train/target/00000002.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `8.13 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000003.png`, `train/target/00000003.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `8.15 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000004.png`, `train/target/00000004.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `8.16 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000005.png`, `train/target/00000005.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `8.17 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000006.png`, `train/target/00000006.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `8.19 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `train/input/00000007.png`, `train/target/00000007.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `8.61 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmps299io_l/c/w916_6/GT/clip_000`
- `9.03 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmps299io_l/c/w916_6/LQ/clip_000`
- `9.77 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 16 item(s) (0.74 s)
- `9.79 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `9.79 s` 🔎 source 854×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `9.80 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `9.82 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000001.png`, `train/target/00000001.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `9.84 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000002.png`, `train/target/00000002.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `9.85 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000003.png`, `train/target/00000003.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `9.87 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000004.png`, `train/target/00000004.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `9.89 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000005.png`, `train/target/00000005.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `9.90 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000006.png`, `train/target/00000006.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `9.92 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
  - your loader opened (served from the fixture): `train/input/00000007.png`, `train/target/00000007.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `9.95 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 1 of 5 probes arrive rotated (by 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `9.95 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.95 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmps299io_l/w/GT/clip_000`
- `9.96 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmps299io_l/w/LQ/clip_000`
- `10.03 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 16 item(s) (0.08 s)
- `10.03 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.04 s` 🔎 draw 1: DDC read the frame numbers [0] in the delivered frames
- `10.04 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000001.png`, `train/target/00000001.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.04 s` 🔎 draw 2: DDC read the frame numbers [1] in the delivered frames
- `10.04 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000002.png`, `train/target/00000002.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.04 s` 🔎 draw 3: DDC read the frame numbers [2] in the delivered frames
- `10.04 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000003.png`, `train/target/00000003.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.04 s` 🔎 draw 4: DDC read the frame numbers [3] in the delivered frames
- `10.04 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000004.png`, `train/target/00000004.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.04 s` 🔎 draw 5: DDC read the frame numbers [4] in the delivered frames
- `10.04 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000005.png`, `train/target/00000005.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.04 s` 🔎 draw 6: DDC read the frame numbers [5] in the delivered frames
- `10.04 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000006.png`, `train/target/00000006.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.04 s` 🔎 draw 7: DDC read the frame numbers [6] in the delivered frames
- `10.04 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000007.png`, `train/target/00000007.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.04 s` 🔎 draw 8: DDC read the frame numbers [7] in the delivered frames
- `10.04 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `10.04 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.05 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmps299io_l/i/GT/clip_000`
- `10.06 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmps299io_l/i/LQ/clip_000`
- `10.15 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → DataLoaderTrain with 16 item(s) (0.08 s)
- `10.15 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.15 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.15 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000001.png`, `train/target/00000001.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.15 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.15 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000002.png`, `train/target/00000002.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.15 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.15 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000003.png`, `train/target/00000003.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.15 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.15 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000004.png`, `train/target/00000004.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.15 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.15 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000005.png`, `train/target/00000005.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.15 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.15 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000006.png`, `train/target/00000006.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.15 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.15 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000007.png`, `train/target/00000007.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.15 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.15 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `10.16 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmps299io_l/r/GT/clip_000`
- `10.16 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmps299io_l/r/LQ/clip_000`
- `10.16 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.23 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 16 item(s) (0.07 s)
- `10.23 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.23 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000001.png`, `train/target/00000001.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.23 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000002.png`, `train/target/00000002.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.23 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000003.png`, `train/target/00000003.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.24 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000004.png`, `train/target/00000004.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.24 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000005.png`, `train/target/00000005.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.24 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000006.png`, `train/target/00000006.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.24 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000007.png`, `train/target/00000007.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.24 s` 🔎 run 1: fingerprint of the 8 items delivered: 83605b94a766ec8b
- `10.24 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.31 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 16 item(s) (0.07 s)
- `10.31 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000000.png`, `train/target/00000000.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.31 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000001.png`, `train/target/00000001.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.31 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000002.png`, `train/target/00000002.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.31 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000003.png`, `train/target/00000003.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.31 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000004.png`, `train/target/00000004.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.31 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000005.png`, `train/target/00000005.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.31 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000006.png`, `train/target/00000006.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.32 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `train/input/00000007.png`, `train/target/00000007.png`
  - operations recorded: `random.randint` ×3, `PIL.Image.open` ×2, `torchvision.transforms.functional.to_tensor` ×2, `torch.Tensor.flip` ×2, `torch.rot90` ×2, `dataset_RGB.py:DataLoaderTrain.__len__` ×1, `dataset_RGB.py:DataLoaderTrain.__getitem__` ×1, `PIL.Image.size` ×1 … (10 functions)
- `10.32 s` 🔎 run 2: fingerprint of the 8 items delivered: 83605b94a766ec8b
- `10.32 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. patch = 128 (from training.yml: TRAINING.TRAIN_PS).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `20.40 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `41.98 s` 📝 DDC ran the wizard again, in a separate process, with training.yml:TRAINING.TRAIN_PS = 64: finished
- `43.16 s` 📝 DDC ran the wizard again, in a separate process, with training.yml:TRAINING.RESUME = True: failed: IndexError: list index out of range

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `43.18 s` ✅ PASS · requirement:patch: patch: declared 128 (training.yml: TRAINING.TRAIN_PS); all 6 stored sizes delivered as [128, 128]
- `43.18 s` ✅ PASS · follows:patch: training.yml: TRAINING.TRAIN_PS changed to 64: the delivery follows

# What DDC did, step by step: TrainDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/zDiffuEraser/repo --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/diffueraser/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/diffueraser/results/rerun_1.17.1/wizard --follow-config -- python train_DiffuEraser_stage1.py --base_model_name_or_path=../weights/stable-diffusion-v1-5 --brushnet_model_name_or_path=../weights/diffuEraser/brushnet --vae_path=../weights/sd-vae-ft-mse --train_data_dir=data/train '--csv_file=['"'"'data/train/dataset1/metadata.csv'"'"']' --resolution=512 --nframes=10 --mixed_precision=no --train_batch_size=1 --dataloader_num_workers=2 --learning_rate=1e-05 --resume_from_checkpoint=latest --validation_steps=2000 --output_dir=diffuEraser-model-stage1 --logging_dir=logs-stage1`, from `/path/to/zDiffuEraser/repo`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 135.6 s: DDC wrote 20 fixture(s), called your loader's `build` 11 time(s) and `sample` 90 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:short_side`, ✅ PASS `requirement:frames`, ✅ PASS `follows:short_side`, ✅ PASS `follows:frames` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `train_DiffuEraser_stage1.py --base_model_name_or_path=../weights/stable-diffusion-v1-5 --brushnet_model_name_or_path=../weights/diffuEraser/brushnet --vae_path=../weights/sd-vae-ft-mse --train_data_dir=data/train --csv_file=['data/train/dataset1/metadata.csv'] --resolution=512 --nframes=10 --mixed_precision=no --train_batch_size=1 --dataloader_num_workers=2 --learning_rate=1e-05 --resume_from_checkpoint=latest --validation_steps=2000 --output_dir=diffuEraser-model-stage1 --logging_dir=logs-stage1` in /path/to/zDiffuEraser/repo and stops it when the project creates the DataLoader of its training set, before any training step.

- `8.76 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `8.76 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/zDiffuEraser/repo/data/train (gt)
- `46.90 s` 📝 the project created its training DataLoader: dataset TrainDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `47.24 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `47.65 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp0m1vh9k4/s/GT/clip_000`
- `48.02 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp0m1vh9k4/s/LQ/clip_000`
- `48.71 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 3 item(s) (0.69 s)
- `48.83 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 512) float32 in [-1, 1]; GT (10, 3, 512, 512) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
- `48.84 s` 🔎 input: one frame [512, 512, 3], 10 frame(s), values from -1.0 to 1.0, 3 channel(s)
- `48.85 s` 🔎 GT: one frame [512, 512, 3], 10 frame(s), values from -1.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `48.85 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `48.85 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp0m1vh9k4/o/GT/clip_000`
- `48.87 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp0m1vh9k4/o/LQ/clip_000`
- `48.96 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 3 item(s) (0.10 s)
- `49.08 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.12 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `49.08 s` 🔎 draw 1: 219 calls recorded, 40 different functions
- `49.19 s` ⬅️ DDC called sample(loader, 1) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.11 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `49.19 s` 🔎 draw 2: 219 calls recorded, 40 different functions
- `49.30 s` ⬅️ DDC called sample(loader, 2) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.11 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×42, `PIL.Image.size` ×31, `numpy.ndarray.astype` ×31, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.array` ×21, `numpy.random.mtrand.RandomState.normal` ×18 … (44 functions)
- `49.30 s` 🔎 draw 3: 345 calls recorded, 44 different functions
- `49.40 s` ⬅️ DDC called sample(loader, 3) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.11 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `49.40 s` 🔎 draw 4: 219 calls recorded, 40 different functions
- `49.51 s` ⬅️ DDC called sample(loader, 4) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `49.51 s` 🔎 draw 5: 219 calls recorded, 40 different functions
- `49.62 s` ⬅️ DDC called sample(loader, 5) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.11 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×42, `PIL.Image.size` ×31, `numpy.ndarray.astype` ×31, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.array` ×21, `numpy.random.mtrand.RandomState.normal` ×20 … (44 functions)
- `49.62 s` 🔎 draw 6: 351 calls recorded, 44 different functions
- `49.72 s` ⬅️ DDC called sample(loader, 6) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.11 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×42, `PIL.Image.size` ×31, `numpy.ndarray.astype` ×31, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.array` ×21, `numpy.random.mtrand.RandomState.normal` ×18 … (44 functions)
- `49.72 s` 🔎 draw 7: 345 calls recorded, 44 different functions
- `49.83 s` ⬅️ DDC called sample(loader, 7) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×42, `PIL.Image.size` ×31, `numpy.ndarray.astype` ×31, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.array` ×21, `numpy.random.mtrand.RandomState.normal` ×20 … (44 functions)
- `49.83 s` 🔎 draw 8: 351 calls recorded, 44 different functions
- `49.93 s` ⬅️ DDC called sample(loader, 8) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `49.93 s` 🔎 draw 9: 219 calls recorded, 40 different functions
- `50.03 s` ⬅️ DDC called sample(loader, 9) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `50.03 s` 🔎 draw 10: 219 calls recorded, 40 different functions
- `50.13 s` ⬅️ DDC called sample(loader, 10) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×42, `PIL.Image.size` ×31, `numpy.ndarray.astype` ×31, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.array` ×21, `numpy.random.mtrand.RandomState.normal` ×19 … (44 functions)
- `50.13 s` 🔎 draw 11: 348 calls recorded, 44 different functions
- `50.23 s` ⬅️ DDC called sample(loader, 11) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `50.23 s` 🔎 draw 12: 219 calls recorded, 40 different functions
- `50.24 s` 📝 profile, operators: each of 7 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `50.24 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `50.67 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp0m1vh9k4/c/w169_6/GT/clip_000`
- `51.11 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp0m1vh9k4/c/w169_6/LQ/clip_000`
- `51.86 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 3 item(s) (0.75 s)
- `52.13 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 910) float32 in [-1, 1]; GT (10, 3, 512, 910) float32 in [-1, 1] (0.28 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `52.16 s` 🔎 source 480×854, bars every 6/10 px: delivered 512×910, periods measured 6.4/10.7 px → scale across ×1.07, down ×1.07
- `52.43 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 910) float32 in [-1, 1]; GT (10, 3, 512, 910) float32 in [-1, 1] (0.27 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `52.70 s` ⬅️ DDC called sample(loader, 1) → input (10, 3, 512, 910) float32 in [-1, 1]; GT (10, 3, 512, 910) float32 in [-1, 1] (0.28 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `52.98 s` ⬅️ DDC called sample(loader, 2) → input (10, 3, 512, 910) float32 in [-1, 1]; GT (10, 3, 512, 910) float32 in [-1, 1] (0.28 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `53.26 s` ⬅️ DDC called sample(loader, 3) → input (10, 3, 512, 910) float32 in [-1, 1]; GT (10, 3, 512, 910) float32 in [-1, 1] (0.28 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `53.53 s` ⬅️ DDC called sample(loader, 4) → input (10, 3, 512, 910) float32 in [-1, 1]; GT (10, 3, 512, 910) float32 in [-1, 1] (0.27 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `53.81 s` ⬅️ DDC called sample(loader, 5) → input (10, 3, 512, 910) float32 in [-1, 1]; GT (10, 3, 512, 910) float32 in [-1, 1] (0.27 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `54.07 s` ⬅️ DDC called sample(loader, 6) → input (10, 3, 512, 910) float32 in [-1, 1]; GT (10, 3, 512, 910) float32 in [-1, 1] (0.26 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `54.33 s` ⬅️ DDC called sample(loader, 7) → input (10, 3, 512, 910) float32 in [-1, 1]; GT (10, 3, 512, 910) float32 in [-1, 1] (0.26 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `54.66 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp0m1vh9k4/c/w43_6/GT/clip_000`
- `55.00 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp0m1vh9k4/c/w43_6/LQ/clip_000`
- `55.58 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 3 item(s) (0.58 s)
- `55.75 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 682) float32 in [-1, 1]; GT (10, 3, 512, 682) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `55.76 s` 🔎 source 480×640, bars every 6/10 px: delivered 512×682, periods measured 6.4/10.7 px → scale across ×1.06, down ×1.07
- `55.94 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 682) float32 in [-1, 1]; GT (10, 3, 512, 682) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `56.11 s` ⬅️ DDC called sample(loader, 1) → input (10, 3, 512, 682) float32 in [-1, 1]; GT (10, 3, 512, 682) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `56.28 s` ⬅️ DDC called sample(loader, 2) → input (10, 3, 512, 682) float32 in [-1, 1]; GT (10, 3, 512, 682) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `56.45 s` ⬅️ DDC called sample(loader, 3) → input (10, 3, 512, 682) float32 in [-1, 1]; GT (10, 3, 512, 682) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `56.63 s` ⬅️ DDC called sample(loader, 4) → input (10, 3, 512, 682) float32 in [-1, 1]; GT (10, 3, 512, 682) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `56.80 s` ⬅️ DDC called sample(loader, 5) → input (10, 3, 512, 682) float32 in [-1, 1]; GT (10, 3, 512, 682) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `56.98 s` ⬅️ DDC called sample(loader, 6) → input (10, 3, 512, 682) float32 in [-1, 1]; GT (10, 3, 512, 682) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `57.16 s` ⬅️ DDC called sample(loader, 7) → input (10, 3, 512, 682) float32 in [-1, 1]; GT (10, 3, 512, 682) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `57.41 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp0m1vh9k4/c/w11_6/GT/clip_000`
- `57.67 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp0m1vh9k4/c/w11_6/LQ/clip_000`
- `58.12 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 3 item(s) (0.45 s)
- `58.25 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 512) float32 in [-1, 1]; GT (10, 3, 512, 512) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `58.27 s` 🔎 source 480×480, bars every 6/10 px: delivered 512×512, periods measured 6.4/10.7 px → scale across ×1.07, down ×1.07
- `58.40 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 512) float32 in [-1, 1]; GT (10, 3, 512, 512) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `58.53 s` ⬅️ DDC called sample(loader, 1) → input (10, 3, 512, 512) float32 in [-1, 1]; GT (10, 3, 512, 512) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `58.66 s` ⬅️ DDC called sample(loader, 2) → input (10, 3, 512, 512) float32 in [-1, 1]; GT (10, 3, 512, 512) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `58.79 s` ⬅️ DDC called sample(loader, 3) → input (10, 3, 512, 512) float32 in [-1, 1]; GT (10, 3, 512, 512) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `58.92 s` ⬅️ DDC called sample(loader, 4) → input (10, 3, 512, 512) float32 in [-1, 1]; GT (10, 3, 512, 512) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `59.06 s` ⬅️ DDC called sample(loader, 5) → input (10, 3, 512, 512) float32 in [-1, 1]; GT (10, 3, 512, 512) float32 in [-1, 1] (0.14 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `59.21 s` ⬅️ DDC called sample(loader, 6) → input (10, 3, 512, 512) float32 in [-1, 1]; GT (10, 3, 512, 512) float32 in [-1, 1] (0.16 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `59.38 s` ⬅️ DDC called sample(loader, 7) → input (10, 3, 512, 512) float32 in [-1, 1]; GT (10, 3, 512, 512) float32 in [-1, 1] (0.16 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `59.72 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp0m1vh9k4/c/w34_6/GT/clip_000`
- `60.06 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp0m1vh9k4/c/w34_6/LQ/clip_000`
- `60.64 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 3 item(s) (0.58 s)
- `60.82 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 682, 512) float32 in [-1, 1]; GT (10, 3, 682, 512) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `60.83 s` 🔎 source 640×480, bars every 6/10 px: delivered 682×512, periods measured 6.4/10.7 px → scale across ×1.07, down ×1.07
- `61.00 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 682, 512) float32 in [-1, 1]; GT (10, 3, 682, 512) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `61.18 s` ⬅️ DDC called sample(loader, 1) → input (10, 3, 682, 512) float32 in [-1, 1]; GT (10, 3, 682, 512) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `61.36 s` ⬅️ DDC called sample(loader, 2) → input (10, 3, 682, 512) float32 in [-1, 1]; GT (10, 3, 682, 512) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `61.54 s` ⬅️ DDC called sample(loader, 3) → input (10, 3, 682, 512) float32 in [-1, 1]; GT (10, 3, 682, 512) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `61.72 s` ⬅️ DDC called sample(loader, 4) → input (10, 3, 682, 512) float32 in [-1, 1]; GT (10, 3, 682, 512) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `61.90 s` ⬅️ DDC called sample(loader, 5) → input (10, 3, 682, 512) float32 in [-1, 1]; GT (10, 3, 682, 512) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `62.08 s` ⬅️ DDC called sample(loader, 6) → input (10, 3, 682, 512) float32 in [-1, 1]; GT (10, 3, 682, 512) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `62.25 s` ⬅️ DDC called sample(loader, 7) → input (10, 3, 682, 512) float32 in [-1, 1]; GT (10, 3, 682, 512) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `62.70 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp0m1vh9k4/c/w916_6/GT/clip_000`
- `63.15 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp0m1vh9k4/c/w916_6/LQ/clip_000`
- `63.89 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 3 item(s) (0.74 s)
- `64.14 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 910, 512) float32 in [-1, 1]; GT (10, 3, 910, 512) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `64.17 s` 🔎 source 854×480, bars every 6/10 px: delivered 910×512, periods measured 6.4/10.7 px → scale across ×1.07, down ×1.07
- `64.42 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 910, 512) float32 in [-1, 1]; GT (10, 3, 910, 512) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `64.67 s` ⬅️ DDC called sample(loader, 1) → input (10, 3, 910, 512) float32 in [-1, 1]; GT (10, 3, 910, 512) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `64.93 s` ⬅️ DDC called sample(loader, 2) → input (10, 3, 910, 512) float32 in [-1, 1]; GT (10, 3, 910, 512) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `65.18 s` ⬅️ DDC called sample(loader, 3) → input (10, 3, 910, 512) float32 in [-1, 1]; GT (10, 3, 910, 512) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `65.43 s` ⬅️ DDC called sample(loader, 4) → input (10, 3, 910, 512) float32 in [-1, 1]; GT (10, 3, 910, 512) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `65.68 s` ⬅️ DDC called sample(loader, 5) → input (10, 3, 910, 512) float32 in [-1, 1]; GT (10, 3, 910, 512) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `65.94 s` ⬅️ DDC called sample(loader, 6) → input (10, 3, 910, 512) float32 in [-1, 1]; GT (10, 3, 910, 512) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `66.19 s` ⬅️ DDC called sample(loader, 7) → input (10, 3, 910, 512) float32 in [-1, 1]; GT (10, 3, 910, 512) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `68.11 s` 📝 profile, content: the content is rescaled by 1.066 and keeps its proportions

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `68.11 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `68.12 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp0m1vh9k4/w/GT/clip_000`
- `68.12 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp0m1vh9k4/w/LQ/clip_000`
- `68.21 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 3 item(s) (0.09 s)
- `68.28 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 512) float32 in [-1, 0.9294]; GT (10, 3, 512, 512) float32 in [-1, 0.9294] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `68.41 s` 🔎 draw 1: DDC read the frame numbers [108, 109, 110, 111, 112, 113, 114, 115, 116, 117] in the delivered frames
- `68.48 s` ⬅️ DDC called sample(loader, 1) → input (10, 3, 512, 512) float32 in [-1, 0.9059]; GT (10, 3, 512, 512) float32 in [-1, 0.9059] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `68.61 s` 🔎 draw 2: DDC read the frame numbers [70, 69, 68, 67, 66, 65, 64, 63, 62, 61] in the delivered frames
- `68.69 s` ⬅️ DDC called sample(loader, 2) → input (10, 3, 512, 512) float32 in [-1, 0.9373]; GT (10, 3, 512, 512) float32 in [-1, 0.9373] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `68.81 s` 🔎 draw 3: DDC read the frame numbers [116, 117, 118, 119, 120, 121, 122, 123, 124, 125] in the delivered frames
- `68.89 s` ⬅️ DDC called sample(loader, 3) → input (10, 3, 512, 512) float32 in [-1, 0.8824]; GT (10, 3, 512, 512) float32 in [-1, 0.8824] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `69.02 s` 🔎 draw 4: DDC read the frame numbers [12, 13, 14, 15, 16, 17, 18, 19, 20, 21] in the delivered frames
- `69.09 s` ⬅️ DDC called sample(loader, 4) → input (10, 3, 512, 512) float32 in [-1, 0.9294]; GT (10, 3, 512, 512) float32 in [-1, 0.9294] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `69.22 s` 🔎 draw 5: DDC read the frame numbers [103, 104, 105, 106, 107, 108, 109, 110, 111, 112] in the delivered frames
- `69.29 s` ⬅️ DDC called sample(loader, 5) → input (10, 3, 512, 512) float32 in [-1, 0.9137]; GT (10, 3, 512, 512) float32 in [-1, 0.9137] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `69.42 s` 🔎 draw 6: DDC read the frame numbers [72, 71, 70, 69, 68, 67, 66, 65, 64, 63] in the delivered frames
- `69.49 s` ⬅️ DDC called sample(loader, 6) → input (10, 3, 512, 512) float32 in [-1, 0.8902]; GT (10, 3, 512, 512) float32 in [-1, 0.8902] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `69.62 s` 🔎 draw 7: DDC read the frame numbers [27, 26, 25, 24, 23, 22, 21, 20, 19, 18] in the delivered frames
- `69.69 s` ⬅️ DDC called sample(loader, 7) → input (10, 3, 512, 512) float32 in [-1, 0.898]; GT (10, 3, 512, 512) float32 in [-1, 0.898] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `69.82 s` 🔎 draw 8: DDC read the frame numbers [46, 45, 44, 43, 42, 41, 40, 39, 38, 37] in the delivered frames
- `69.82 s` 📝 profile, window: 10 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `69.82 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `69.83 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp0m1vh9k4/i/GT/clip_000`
- `69.84 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp0m1vh9k4/i/LQ/clip_000`
- `69.94 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → TrainDataset with 3 item(s) (0.10 s)
- `70.02 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `70.05 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `70.13 s` ⬅️ DDC called sample(loader, 1) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `70.16 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `70.23 s` ⬅️ DDC called sample(loader, 2) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `70.26 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `70.34 s` ⬅️ DDC called sample(loader, 3) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `70.37 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `70.45 s` ⬅️ DDC called sample(loader, 4) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `70.48 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `70.56 s` ⬅️ DDC called sample(loader, 5) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `70.59 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `70.67 s` ⬅️ DDC called sample(loader, 6) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `70.69 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `70.77 s` ⬅️ DDC called sample(loader, 7) → input (10, 3, 512, 512) float32 in [-1, 0.0039]; GT (10, 3, 512, 512) float32 in [0.0039, 0.0039] (0.08 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `70.80 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `70.80 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `70.81 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp0m1vh9k4/r/GT/clip_000`
- `70.81 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp0m1vh9k4/r/LQ/clip_000`
- `70.81 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `70.89 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 3 item(s) (0.09 s)
- `70.97 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 512) float32 in [-1, 0.9294]; GT (10, 3, 512, 512) float32 in [-1, 0.9294] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `71.07 s` ⬅️ DDC called sample(loader, 1) → input (10, 3, 512, 512) float32 in [-1, 0.9059]; GT (10, 3, 512, 512) float32 in [-1, 0.9059] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `71.17 s` ⬅️ DDC called sample(loader, 2) → input (10, 3, 512, 512) float32 in [-1, 0.9373]; GT (10, 3, 512, 512) float32 in [-1, 0.9373] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `71.28 s` ⬅️ DDC called sample(loader, 3) → input (10, 3, 512, 512) float32 in [-1, 0.8824]; GT (10, 3, 512, 512) float32 in [-1, 0.8824] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `71.38 s` ⬅️ DDC called sample(loader, 4) → input (10, 3, 512, 512) float32 in [-1, 0.9294]; GT (10, 3, 512, 512) float32 in [-1, 0.9294] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `71.48 s` ⬅️ DDC called sample(loader, 5) → input (10, 3, 512, 512) float32 in [-1, 0.9137]; GT (10, 3, 512, 512) float32 in [-1, 0.9137] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `71.59 s` ⬅️ DDC called sample(loader, 6) → input (10, 3, 512, 512) float32 in [-1, 0.8902]; GT (10, 3, 512, 512) float32 in [-1, 0.8902] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `71.69 s` ⬅️ DDC called sample(loader, 7) → input (10, 3, 512, 512) float32 in [-1, 0.898]; GT (10, 3, 512, 512) float32 in [-1, 0.898] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `71.72 s` 🔎 run 1: fingerprint of the 8 items delivered: 5445f98a61532ff6
- `71.72 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `71.80 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 3 item(s) (0.09 s)
- `71.88 s` ⬅️ DDC called sample(loader, 0) → input (10, 3, 512, 512) float32 in [-1, 0.9294]; GT (10, 3, 512, 512) float32 in [-1, 0.9294] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `71.98 s` ⬅️ DDC called sample(loader, 1) → input (10, 3, 512, 512) float32 in [-1, 0.9059]; GT (10, 3, 512, 512) float32 in [-1, 0.9059] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `72.08 s` ⬅️ DDC called sample(loader, 2) → input (10, 3, 512, 512) float32 in [-1, 0.9373]; GT (10, 3, 512, 512) float32 in [-1, 0.9373] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `72.19 s` ⬅️ DDC called sample(loader, 3) → input (10, 3, 512, 512) float32 in [-1, 0.8824]; GT (10, 3, 512, 512) float32 in [-1, 0.8824] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `72.29 s` ⬅️ DDC called sample(loader, 4) → input (10, 3, 512, 512) float32 in [-1, 0.9294]; GT (10, 3, 512, 512) float32 in [-1, 0.9294] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `72.39 s` ⬅️ DDC called sample(loader, 5) → input (10, 3, 512, 512) float32 in [-1, 0.9137]; GT (10, 3, 512, 512) float32 in [-1, 0.9137] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video3.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `72.50 s` ⬅️ DDC called sample(loader, 6) → input (10, 3, 512, 512) float32 in [-1, 0.8902]; GT (10, 3, 512, 512) float32 in [-1, 0.8902] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video1.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `72.60 s` ⬅️ DDC called sample(loader, 7) → input (10, 3, 512, 512) float32 in [-1, 0.898]; GT (10, 3, 512, 512) float32 in [-1, 0.898] (0.07 s)
  - your loader opened (served from the fixture): `dataset1/video/video2.mp4`
  - operations recorded: `PIL.Image.fromarray` ×33, `dataset/load_dataset.py:TrainDataset._aug` ×30, `torch.set_rng_state` ×30, `torchvision.transforms.transforms.__call__` ×30, `numpy.ndarray.astype` ×22, `numpy.array` ×21, `random.randint` ×7, `PIL.Image.size` ×4 … (40 functions)
- `72.63 s` 🔎 run 2: fingerprint of the 8 items delivered: 5445f98a61532ff6
- `72.63 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. short_side = 512 (from command line: resolution); frames = 10 (from command line: nframes).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `101.29 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `124.28 s` 📝 DDC ran the wizard again, in a separate process, with --resolution = 256: finished
- `144.27 s` 📝 DDC ran the wizard again, in a separate process, with --nframes = 5: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `144.39 s` ✅ PASS · requirement:short_side: short_side: declared 512 (command line: resolution); all 6 stored sizes delivered with shorter side 512
- `144.39 s` ✅ PASS · requirement:frames: frames: declared 10 (command line: nframes); 10 frame(s) per item
- `144.39 s` ✅ PASS · follows:short_side: command line: resolution changed to 256: the delivery follows
- `144.39 s` ✅ PASS · follows:frames: command line: nframes changed to 5: the delivery follows

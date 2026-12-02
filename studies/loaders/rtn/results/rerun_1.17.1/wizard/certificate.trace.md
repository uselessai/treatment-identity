# What DDC did, step by step: Film_dataset_1

Run with `python -m treatment_identity.wizard --cwd /path/to/Bringing-Old-Films-Back-to-Life --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/results/rerun_1.17.1/wizard --follow-config --contract /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml -- python VP_code/main_gan.py --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 --nodes 1 --gpus 1 --discriminator_name discriminator_v2 --which_gan hinge`, from `/path/to/Bringing-Old-Films-Back-to-Life`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 521.6 s: DDC wrote 30 fixture(s), called your loader's `build` 17 time(s) and `sample` 95 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:frames`, ✅ PASS `requirement:scale`, ✅ PASS `requirement:rotation`, ✅ PASS `requirement:patch`, ❌ FAIL `requirement:window`, ❌ FAIL `requirement:operator_order`, ✅ PASS `follows:frames`, ✅ PASS `follows:rotation`, ✅ PASS `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `VP_code/main_gan.py --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 --nodes 1 --gpus 1 --discriminator_name discriminator_v2 --which_gan hinge` in /path/to/Bringing-Old-Films-Back-to-Life and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.72 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.72 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/Bringing-Old-Films-Back-to-Life/datasets/REDS/train_sharp (gt), /path/to/Bringing-Old-Films-Back-to-Life/datasets/old_film_val (gt)
- `1.60 s` 📝 the project created its training DataLoader: dataset Film_dataset_1; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.95 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.30 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp587i6gpg/s/GT/clip_000`
- `2.65 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp587i6gpg/s/LQ/clip_000`
- `3.32 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.66 s)
- `3.72 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-0.9608, 0.9373]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.40 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
- `3.72 s` 🔎 input: one frame [256, 256, 3], 7 frame(s), values from -0.475 to 0.239, 3 channel(s), channels identical
- `3.72 s` 🔎 GT: one frame [256, 256, 3], 7 frame(s), values from -1.0 to 1.0, 3 channel(s), channels identical

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `3.72 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.73 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp587i6gpg/o/GT/clip_000`
- `3.74 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp587i6gpg/o/LQ/clip_000`
- `3.84 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.10 s)
- `3.98 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.14 s)
- `5.17 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-0.7882, 0.9451]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (1.33 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (14 files)
  - operations recorded: `numpy.ndarray.astype` ×105, `numpy.array` ×84, `numpy.clip` ×77, `PIL.Image.convert` ×70, `random.randint` ×45, `PIL.Image.fromarray` ×42, `random.uniform` ×41, `PIL.Image.size` ×33 … (80 functions)
- `5.17 s` 🔎 draw 1: 1051 calls recorded, 80 different functions
- `5.80 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, 0.3804]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.63 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `numpy.array` ×84, `numpy.clip` ×77, `PIL.Image.convert` ×70, `random.randint` ×46, `PIL.Image.fromarray` ×42, `random.uniform` ×39, `PIL.Image.size` ×33 … (81 functions)
- `5.80 s` 🔎 draw 2: 1027 calls recorded, 81 different functions
- `6.10 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-0.7412, 0.0745]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.30 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `numpy.array` ×90, `numpy.clip` ×77, `PIL.Image.convert` ×64, `PIL.Image.fromarray` ×48, `random.Random.random` ×28, `random.uniform` ×28, `numpy.ndarray.transpose` ×28 … (73 functions)
- `6.10 s` 🔎 draw 3: 916 calls recorded, 73 different functions
- `6.56 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-0.5843, 1]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.46 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `random.randint` ×42, `PIL.Image.fromarray` ×42, `random.uniform` ×36, `PIL.Image.size` ×31 … (82 functions)
- `6.56 s` 🔎 draw 4: 941 calls recorded, 82 different functions
- `6.92 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-0.9294, 0.9373]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.36 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `numpy.array` ×84, `numpy.clip` ×77, `PIL.Image.convert` ×70, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×37, `PIL.Image.size` ×31 … (80 functions)
- `6.92 s` 🔎 draw 5: 1015 calls recorded, 80 different functions
- `7.55 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-0.8118, 0.9686]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.64 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `numpy.array` ×84, `numpy.clip` ×77, `PIL.Image.convert` ×70, `PIL.Image.fromarray` ×42, `random.randint` ×36, `random.uniform` ×36, `PIL.Image.size` ×29 … (81 functions)
- `7.55 s` 🔎 draw 6: 997 calls recorded, 81 different functions
- `7.94 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.39 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `random.randint` ×45, `PIL.Image.fromarray` ×42, `random.uniform` ×39, `PIL.Image.size` ×33 … (81 functions)
- `7.94 s` 🔎 draw 7: 963 calls recorded, 81 different functions
- `8.37 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-0.9529, 1]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.43 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `random.randint` ×46, `PIL.Image.fromarray` ×42, `random.uniform` ×39, `PIL.Image.size` ×33 … (82 functions)
- `8.37 s` 🔎 draw 8: 979 calls recorded, 82 different functions
- `9.12 s` ⬅️ DDC called sample(loader, 8) → input (7, 3, 256, 256) float32 in [-1, 0.7569]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.74 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `numpy.array` ×84, `numpy.clip` ×77, `PIL.Image.convert` ×70, `random.randint` ×46, `PIL.Image.fromarray` ×42, `random.uniform` ×41, `PIL.Image.size` ×33 … (81 functions)
- `9.12 s` 🔎 draw 9: 1032 calls recorded, 81 different functions
- `9.52 s` ⬅️ DDC called sample(loader, 9) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.40 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `random.randint` ×45, `PIL.Image.fromarray` ×42, `random.uniform` ×38, `PIL.Image.size` ×33 … (82 functions)
- `9.52 s` 🔎 draw 10: 961 calls recorded, 82 different functions
- `9.71 s` ⬅️ DDC called sample(loader, 10) → input (7, 3, 256, 256) float32 in [-0.5686, 0.1686]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.19 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×64, `numpy.clip` ×63, `numpy.array` ×62, `PIL.Image.fromarray` ×48, `random.uniform` ×28, `numpy.ndarray.transpose` ×28, `PIL.Image.size` ×22 … (73 functions)
- `9.71 s` 🔎 draw 11: 852 calls recorded, 73 different functions
- `9.98 s` ⬅️ DDC called sample(loader, 11) → input (7, 3, 256, 256) float32 in [-1, 0.898]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.27 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `9.98 s` 🔎 draw 12: 937 calls recorded, 82 different functions
- `9.99 s` 📝 profile, operators: each of 28 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `9.99 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.39 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp587i6gpg/c/w169_6/GT/clip_000`
- `10.80 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp587i6gpg/c/w169_6/LQ/clip_000`
- `11.63 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.82 s)
- `12.05 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.9529]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.42 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `12.32 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp587i6gpg/c/w169_12/GT/clip_000`
- `12.59 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp587i6gpg/c/w169_12/LQ/clip_000`
- `13.17 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.58 s)
- `13.46 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.29 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `13.46 s` 🔎 source 480×854, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.65, down ×0.61
- `14.09 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.9216]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.63 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `14.49 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.40 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `15.02 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.53 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `15.42 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-0.9529, 0.9059]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.40 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `15.71 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 0.8824]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.30 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `16.27 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-0.9843, 0.9608]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.55 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `16.66 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.39 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `17.13 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 0.8118]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.47 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `17.42 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp587i6gpg/c/w43_6/GT/clip_000`
- `17.70 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp587i6gpg/c/w43_6/LQ/clip_000`
- `18.31 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.60 s)
- `18.64 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.8588]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.33 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `18.84 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp587i6gpg/c/w43_12/GT/clip_000`
- `19.04 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp587i6gpg/c/w43_12/LQ/clip_000`
- `19.49 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.45 s)
- `19.79 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.30 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `19.79 s` 🔎 source 480×640, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `20.16 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.37 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `20.75 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, 0.8824]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.59 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `21.04 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.29 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `21.61 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.57 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `21.90 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.29 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `22.42 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.52 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `22.75 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.34 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `23.05 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 0.8196]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.30 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `23.28 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp587i6gpg/c/w11_6/GT/clip_000`
- `23.52 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp587i6gpg/c/w11_6/LQ/clip_000`
- `24.00 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.48 s)
- `24.50 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.5608]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.50 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `24.65 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp587i6gpg/c/w11_12/GT/clip_000`
- `24.80 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp587i6gpg/c/w11_12/LQ/clip_000`
- `25.17 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.37 s)
- `25.84 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.8667]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.68 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `25.84 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `26.16 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.31 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `26.44 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.28 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `26.79 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.35 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `27.06 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-0.9922, 0.9686]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.27 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `27.39 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.33 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `27.80 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.41 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `28.11 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.32 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `28.33 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 0.8745]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `28.63 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp587i6gpg/c/w34_6/GT/clip_000`
- `28.94 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp587i6gpg/c/w34_6/LQ/clip_000`
- `29.56 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.61 s)
- `29.82 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-0.7569, 0.6784]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.27 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `30.02 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp587i6gpg/c/w34_12/GT/clip_000`
- `30.22 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp587i6gpg/c/w34_12/LQ/clip_000`
- `30.68 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.46 s)
- `30.93 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `30.94 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `31.24 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.30 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `31.49 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `32.15 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.66 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `32.45 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.30 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `32.82 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.37 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `33.42 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 0.9529]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.60 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `33.79 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.37 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `34.17 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.39 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `34.58 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp587i6gpg/c/w916_6/GT/clip_000`
- `34.99 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp587i6gpg/c/w916_6/LQ/clip_000`
- `35.80 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.81 s)
- `36.30 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-0.7804, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.51 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `36.57 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp587i6gpg/c/w916_12/GT/clip_000`
- `36.83 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp587i6gpg/c/w916_12/LQ/clip_000`
- `37.42 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.59 s)
- `37.76 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.34 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `37.76 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `38.32 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.56 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `38.89 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-0.9922, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.57 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `39.36 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.46 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `39.79 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-0.9765, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.44 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `40.45 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.66 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `40.77 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.31 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `41.11 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 0.9765]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.34 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `41.43 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 1]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.33 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `41.58 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 4 of 5 probes arrive rotated (by 90, 90, 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `41.58 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `41.59 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp587i6gpg/w/GT/clip_000`
- `41.59 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp587i6gpg/w/LQ/clip_000`
- `41.72 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.13 s)
- `42.09 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.4902]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.37 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `42.11 s` 🔎 draw 1: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6] in the delivered frames
- `42.36 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, -0.3333]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `42.38 s` 🔎 draw 2: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6] in the delivered frames
- `42.52 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-1, 0.1294]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.14 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `42.53 s` 🔎 draw 3: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6] in the delivered frames
- `43.09 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-1, 0.4667]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.55 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `43.11 s` 🔎 draw 4: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6] in the delivered frames
- `43.63 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 0.2706]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.52 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `43.64 s` 🔎 draw 5: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6] in the delivered frames
- `43.92 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 0.8824]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.27 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `43.93 s` 🔎 draw 6: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6] in the delivered frames
- `44.43 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 0.7882]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.49 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `44.45 s` 🔎 draw 7: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6] in the delivered frames
- `44.80 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 0.8824]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.36 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `44.82 s` 🔎 draw 8: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6] in the delivered frames
- `44.82 s` 📝 profile, window: 7 frame(s) per item; the same window in all 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `44.82 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `44.83 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp587i6gpg/i/GT/clip_000`
- `44.84 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp587i6gpg/i/LQ/clip_000`
- `44.99 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → Film_dataset_1 with 400 item(s) (0.15 s)
- `45.38 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.9843]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.39 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `45.38 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `45.60 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, 0.7804]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.22 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `45.61 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `45.73 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-0.5686, 0.2549]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `45.73 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `46.26 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-0.9451, 1]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.53 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `46.26 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `46.76 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-0.3569, 1]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.50 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `46.76 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `47.02 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-0.8902, 1]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.26 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `47.02 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `47.47 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-0.9529, 0.8431]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.45 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `47.48 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `47.68 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-0.9529, 1]; GT (7, 3, 256, 256) float32 in [0.0039, 0.0039] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `47.69 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `47.69 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `47.69 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp587i6gpg/r/GT/clip_000`
- `47.69 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp587i6gpg/r/LQ/clip_000`
- `47.69 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `47.82 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.13 s)
- `48.20 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.4902]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.37 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `48.42 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, -0.1529]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.22 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `48.55 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-1, 0.2078]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `49.09 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-1, 0.2863]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.53 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `49.59 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 0.2]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.50 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `49.85 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 0.9451]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.26 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `50.32 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 0.7882]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.46 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `50.53 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 0.8824]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `50.54 s` 🔎 run 1: fingerprint of the 8 items delivered: c78797fb3b0e45dc
- `50.54 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `50.67 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.13 s)
- `51.04 s` ⬅️ DDC called sample(loader, 0) → input (7, 3, 256, 256) float32 in [-1, 0.3882]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.37 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `51.27 s` ⬅️ DDC called sample(loader, 1) → input (7, 3, 256, 256) float32 in [-1, -0.0824]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.23 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `51.40 s` ⬅️ DDC called sample(loader, 2) → input (7, 3, 256, 256) float32 in [-1, 0.2314]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `51.93 s` ⬅️ DDC called sample(loader, 3) → input (7, 3, 256, 256) float32 in [-1, 0.2627]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.53 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `52.44 s` ⬅️ DDC called sample(loader, 4) → input (7, 3, 256, 256) float32 in [-1, 0.3255]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.50 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `52.70 s` ⬅️ DDC called sample(loader, 5) → input (7, 3, 256, 256) float32 in [-1, 0.9451]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.26 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `53.16 s` ⬅️ DDC called sample(loader, 6) → input (7, 3, 256, 256) float32 in [-1, 0.898]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.45 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `53.37 s` ⬅️ DDC called sample(loader, 7) → input (7, 3, 256, 256) float32 in [-1, 0.8824]; GT (7, 3, 256, 256) float32 in [-1, 1] (0.20 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.ndarray.astype` ×98, `PIL.Image.convert` ×70, `numpy.clip` ×63, `numpy.array` ×56, `PIL.Image.fromarray` ×42, `random.uniform` ×37, `random.randint` ×36, `PIL.Image.size` ×29 … (82 functions)
- `53.37 s` 🔎 run 2: fingerprint of the 8 items delivered: 4ddcdf2acc6f2b42
- `53.37 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back different: something in the loader draws at random outside the generators DDC fixes
- `53.40 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back different: something in the loader draws at random outside the generators DDC fixes; probable cause: albumentations, which keeps a random generator of its own, called by the loader

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. frames = 7 (from configs/RNN_Swin_4.yaml: datasets.train.num_frame); scale = 1 (from configs/RNN_Swin_4.yaml: datasets.train.scale); rotation = 'allowed' (from configs/RNN_Swin_4.yaml: datasets.train.use_rot); patch = [256, 256] (from configs/RNN_Swin_4.yaml: datasets.train.gt_size); window = 'moves' (from /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml); operator_order = 'random' (from /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `103.26 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `134.02 s` 📝 DDC ran the wizard again, in a separate process, with configs/RNN_Swin_4.yaml:datasets.train.num_frame = 3: finished
- `185.49 s` 📝 DDC ran the wizard again, in a separate process, with configs/RNN_Swin_4.yaml:datasets.train.use_rot = False: finished
- `215.19 s` 📝 DDC ran the wizard again, in a separate process, with configs/RNN_Swin_4.yaml:datasets.train.gt_size = [128, 128]: finished
- `369.72 s` 📝 DDC ran the wizard again, in a separate process, with configs/RNN_Swin_4.yaml:datasets.train.is_train = False: finished
- `422.15 s` 📝 DDC ran the wizard again, in a separate process, with configs/RNN_Swin_4.yaml:datasets.train.random_reverse = True: finished
- `472.62 s` 📝 DDC ran the wizard again, in a separate process, with configs/RNN_Swin_4.yaml:datasets.train.use_flip = False: finished
- `522.26 s` 📝 DDC ran the wizard again, in a separate process, with configs/RNN_Swin_4.yaml:datasets.train.normalizing = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `522.28 s` ✅ PASS · requirement:frames: frames: declared 7 (configs/RNN_Swin_4.yaml: datasets.train.num_frame); 7 frame(s) per item
- `522.28 s` ✅ PASS · requirement:scale: scale: declared 1 (configs/RNN_Swin_4.yaml: datasets.train.scale); target [256, 256], input [256, 256]
- `522.28 s` ✅ PASS · requirement:rotation: rotation: declared 'allowed' (configs/RNN_Swin_4.yaml: datasets.train.use_rot); 4 of 5 probes rotated
- `522.28 s` ✅ PASS · requirement:patch: patch: declared [256, 256] (configs/RNN_Swin_4.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
- `522.28 s` ❌ FAIL · requirement:window: window: declared 'moves' (/home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml); 7 frame(s) per item; the same window in all 8 draws
- `522.28 s` ❌ FAIL · requirement:operator_order: operator_order: declared 'random' (/home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml); each of 28 functions made its calls in the same order in every draw
- `522.28 s` ✅ PASS · follows:frames: configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows
- `522.28 s` ✅ PASS · follows:rotation: configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows
- `522.28 s` ✅ PASS · follows:patch: configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows

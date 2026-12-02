# What DDC did, step by step: Film_dataset_1

Run with `python -m treatment_identity.wizard --cwd /path/to/RRTN-old-film-restoration --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rrtn/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rrtn/results/rerun_1.17.1/wizard --follow-config --contract /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rrtn/contract.yml -- python VP_code/main_gan.py --name rrtn --num_recursion 1 --epoch 30 --gpus 1`, from `/path/to/RRTN-old-film-restoration`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 359.0 s: DDC wrote 20 fixture(s), called your loader's `build` 12 time(s) and `sample` 90 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 5 | [Profile · frame window](#step-5) | 2 | 2 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:frames`, ✅ PASS `requirement:scale`, ✅ PASS `requirement:rotation`, ✅ PASS `requirement:patch`, ✅ PASS `requirement:window`, ❌ FAIL `requirement:operator_order`, ✅ PASS `follows:frames`, ✅ PASS `follows:rotation`, ✅ PASS `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `VP_code/main_gan.py --name rrtn --num_recursion 1 --epoch 30 --gpus 1` in /path/to/RRTN-old-film-restoration and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.61 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.61 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/RRTN-old-film-restoration/datasets/REDS/train_sharp (gt), /path/to/RRTN-old-film-restoration/datasets/old_film_val (gt)
- `1.33 s` 📝 the project created its training DataLoader: dataset Film_dataset_1; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.45 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.81 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp64g0_kvq/s/GT/clip_000`
- `2.16 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp64g0_kvq/s/LQ/clip_000`
- `2.83 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.66 s)
- `3.04 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-1, 0.9059]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.22 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png`, `train_sharp/000/00000057.png`, `train_sharp/000/00000058.png` … (7 files)
- `3.04 s` 🔎 input: one frame [128, 128, 1], 7 frame(s), values from -0.427 to 0.302, 1 channel(s)
- `3.04 s` 🔎 GT: one frame [128, 128, 1], 7 frame(s), values from -1.0 to 1.0, 1 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `3.04 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.05 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp64g0_kvq/o/GT/clip_000`
- `3.06 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp64g0_kvq/o/LQ/clip_000`
- `3.16 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.10 s)
- `3.34 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-1, 0.9843]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.19 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png`, `train_sharp/000/00000057.png`, `train_sharp/000/00000058.png` … (7 files)
  - operations recorded: `numpy.clip` ×77, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `numpy.array` ×56, `random.randint` ×46, `PIL.Image.fromarray` ×42, `random.uniform` ×39, `PIL.Image.size` ×33 … (82 functions)
- `3.34 s` 🔎 draw 1: 943 calls recorded, 82 different functions
- `3.48 s` ⬅️ DDC called sample(loader, 1) → input (7, 1, 128, 128) float32 in [-0.9922, 0.4118]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.14 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×77, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `numpy.array` ×56, `random.randint` ×46, `PIL.Image.fromarray` ×42, `random.uniform` ×39, `PIL.Image.size` ×33 … (81 functions)
- `3.48 s` 🔎 draw 2: 957 calls recorded, 81 different functions
- `4.04 s` ⬅️ DDC called sample(loader, 2) → input (7, 1, 128, 128) float32 in [-0.7961, 1]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.55 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000051.png`, `train_sharp/000/00000052.png`, `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `random.randint` ×47, `PIL.Image.fromarray` ×42, `random.uniform` ×40, `PIL.Image.size` ×33 … (81 functions)
- `4.04 s` 🔎 draw 3: 1024 calls recorded, 81 different functions
- `4.16 s` ⬅️ DDC called sample(loader, 3) → input (7, 1, 128, 128) float32 in [-0.5686, 0.051]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.13 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.clip` ×77, `numpy.ndarray.astype` ×77, `numpy.array` ×62, `PIL.Image.convert` ×50, `PIL.Image.fromarray` ×48, `random.uniform` ×28, `numpy.ndarray.transpose` ×28, `PIL.Image.size` ×22 … (73 functions)
- `4.16 s` 🔎 draw 4: 831 calls recorded, 73 different functions
- `4.37 s` ⬅️ DDC called sample(loader, 4) → input (7, 1, 128, 128) float32 in [-0.3882, 0.1843]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×90, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×50, `PIL.Image.fromarray` ×48, `random.Random.random` ×28, `random.uniform` ×28, `numpy.ndarray.transpose` ×28 … (73 functions)
- `4.37 s` 🔎 draw 5: 894 calls recorded, 73 different functions
- `4.59 s` ⬅️ DDC called sample(loader, 5) → input (7, 1, 128, 128) float32 in [-0.9451, 1]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.22 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `random.randint` ×48, `PIL.Image.fromarray` ×42, `random.uniform` ×40, `PIL.Image.size` ×33 … (81 functions)
- `4.59 s` 🔎 draw 6: 1013 calls recorded, 81 different functions
- `4.81 s` ⬅️ DDC called sample(loader, 6) → input (7, 1, 128, 128) float32 in [-0.4196, 0.9765]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.22 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `random.randint` ×49, `PIL.Image.fromarray` ×42, `random.uniform` ×40, `PIL.Image.size` ×35 … (80 functions)
- `4.81 s` 🔎 draw 7: 1024 calls recorded, 80 different functions
- `4.98 s` ⬅️ DDC called sample(loader, 7) → input (7, 1, 128, 128) float32 in [-0.1608, 0.9765]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.17 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×90, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×50, `PIL.Image.fromarray` ×48, `random.Random.random` ×28, `random.uniform` ×28, `numpy.ndarray.transpose` ×28 … (73 functions)
- `4.98 s` 🔎 draw 8: 894 calls recorded, 73 different functions
- `5.17 s` ⬅️ DDC called sample(loader, 8) → input (7, 1, 128, 128) float32 in [-0.349, 0.8588]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.19 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.clip` ×77, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `numpy.array` ×56, `random.randint` ×42, `PIL.Image.fromarray` ×42, `random.uniform` ×36, `PIL.Image.size` ×31 … (81 functions)
- `5.17 s` 🔎 draw 9: 935 calls recorded, 81 different functions
- `5.40 s` ⬅️ DDC called sample(loader, 9) → input (7, 1, 128, 128) float32 in [-1, 0.7647]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.23 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png` … (7 files)
  - operations recorded: `numpy.clip` ×77, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `numpy.array` ×56, `random.randint` ×45, `PIL.Image.fromarray` ×42, `random.uniform` ×39, `PIL.Image.size` ×33 … (82 functions)
- `5.40 s` 🔎 draw 10: 956 calls recorded, 82 different functions
- `5.60 s` ⬅️ DDC called sample(loader, 10) → input (7, 1, 128, 128) float32 in [-0.8353, 0.9529]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `random.randint` ×51, `PIL.Image.fromarray` ×42, `random.uniform` ×40, `PIL.Image.size` ×35 … (80 functions)
- `5.60 s` 🔎 draw 11: 1028 calls recorded, 80 different functions
- `6.03 s` ⬅️ DDC called sample(loader, 11) → input (7, 1, 128, 128) float32 in [-0.9059, 0.6157]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.42 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png`, `train_sharp/000/00000013.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `6.03 s` 🔎 draw 12: 982 calls recorded, 81 different functions
- `6.03 s` 📝 profile, operators: each of 28 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `6.03 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `6.42 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp64g0_kvq/c/w169_6/GT/clip_000`
- `6.82 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp64g0_kvq/c/w169_6/LQ/clip_000`
- `7.58 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.76 s)
- `7.78 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-1, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png`, `train_sharp/000/00000057.png`, `train_sharp/000/00000058.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `7.78 s` 🔎 source 480×854, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `7.95 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-1, 0.8039]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `8.05 s` ⬅️ DDC called sample(loader, 1) → input (7, 1, 128, 128) float32 in [-1, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000012.png`, `train_sharp/000/00000013.png`, `train_sharp/000/00000014.png`, `train_sharp/000/00000015.png`, `train_sharp/000/00000016.png`, `train_sharp/000/00000017.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `8.46 s` ⬅️ DDC called sample(loader, 2) → input (7, 1, 128, 128) float32 in [-1, 0.7647]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.41 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png`, `train_sharp/000/00000011.png`, `train_sharp/000/00000012.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `8.78 s` ⬅️ DDC called sample(loader, 3) → input (7, 1, 128, 128) float32 in [-0.9451, 0.3804]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.32 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `8.99 s` ⬅️ DDC called sample(loader, 4) → input (7, 1, 128, 128) float32 in [-0.9922, 0.3804]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `9.22 s` ⬅️ DDC called sample(loader, 5) → input (7, 1, 128, 128) float32 in [-1, 0.8353]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.23 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `9.41 s` ⬅️ DDC called sample(loader, 6) → input (7, 1, 128, 128) float32 in [-0.9137, 0.7098]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.19 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `9.74 s` ⬅️ DDC called sample(loader, 7) → input (7, 1, 128, 128) float32 in [-0.8588, 0.9529]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.33 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `10.05 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp64g0_kvq/c/w43_6/GT/clip_000`
- `10.36 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp64g0_kvq/c/w43_6/LQ/clip_000`
- `10.95 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.59 s)
- `11.13 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-0.5529, 0.7098]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000043.png`, `train_sharp/000/00000044.png`, `train_sharp/000/00000045.png`, `train_sharp/000/00000046.png`, `train_sharp/000/00000047.png`, `train_sharp/000/00000048.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `11.13 s` 🔎 source 480×640, bars every 6/10 px: delivered 128×128, periods measured 9.9/6.1 px → scale across ×1.64, down ×0.61
- `11.36 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-0.702, 0.9451]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.23 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000040.png`, `train_sharp/000/00000041.png`, `train_sharp/000/00000042.png`, `train_sharp/000/00000043.png`, `train_sharp/000/00000044.png`, `train_sharp/000/00000045.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `11.57 s` ⬅️ DDC called sample(loader, 1) → input (7, 1, 128, 128) float32 in [-0.9294, 0.451]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000068.png`, `train_sharp/000/00000069.png`, `train_sharp/000/00000070.png`, `train_sharp/000/00000071.png`, `train_sharp/000/00000072.png`, `train_sharp/000/00000073.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `11.80 s` ⬅️ DDC called sample(loader, 2) → input (7, 1, 128, 128) float32 in [-0.7412, 0.0667]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.23 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000044.png`, `train_sharp/000/00000045.png`, `train_sharp/000/00000046.png`, `train_sharp/000/00000047.png`, `train_sharp/000/00000048.png`, `train_sharp/000/00000049.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `12.06 s` ⬅️ DDC called sample(loader, 3) → input (7, 1, 128, 128) float32 in [-0.9373, -0.051]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.26 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `12.31 s` ⬅️ DDC called sample(loader, 4) → input (7, 1, 128, 128) float32 in [-1, 0.7961]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `12.50 s` ⬅️ DDC called sample(loader, 5) → input (7, 1, 128, 128) float32 in [-0.9765, 0.851]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.19 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `12.77 s` ⬅️ DDC called sample(loader, 6) → input (7, 1, 128, 128) float32 in [-1, 0.8275]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.27 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `12.89 s` ⬅️ DDC called sample(loader, 7) → input (7, 1, 128, 128) float32 in [-0.8196, 0.7961]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `13.13 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp64g0_kvq/c/w11_6/GT/clip_000`
- `13.36 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp64g0_kvq/c/w11_6/LQ/clip_000`
- `13.83 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.47 s)
- `14.18 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-0.9922, 0.9373]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.35 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000086.png`, `train_sharp/000/00000087.png`, `train_sharp/000/00000088.png`, `train_sharp/000/00000089.png`, `train_sharp/000/00000090.png`, `train_sharp/000/00000091.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `14.18 s` 🔎 source 480×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `14.30 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-1, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `14.55 s` ⬅️ DDC called sample(loader, 1) → input (7, 1, 128, 128) float32 in [-0.8745, 0.5294]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.25 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png`, `train_sharp/000/00000010.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `14.71 s` ⬅️ DDC called sample(loader, 2) → input (7, 1, 128, 128) float32 in [-0.8745, 0.1608]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000025.png`, `train_sharp/000/00000026.png`, `train_sharp/000/00000027.png`, `train_sharp/000/00000028.png`, `train_sharp/000/00000029.png`, `train_sharp/000/00000030.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `14.95 s` ⬅️ DDC called sample(loader, 3) → input (7, 1, 128, 128) float32 in [-1, 0.9529]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.23 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `15.16 s` ⬅️ DDC called sample(loader, 4) → input (7, 1, 128, 128) float32 in [-1, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `15.31 s` ⬅️ DDC called sample(loader, 5) → input (7, 1, 128, 128) float32 in [-0.9765, 0.4118]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `15.64 s` ⬅️ DDC called sample(loader, 6) → input (7, 1, 128, 128) float32 in [-1, 0.3961]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.33 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `15.79 s` ⬅️ DDC called sample(loader, 7) → input (7, 1, 128, 128) float32 in [-1, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `16.10 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp64g0_kvq/c/w34_6/GT/clip_000`
- `16.41 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp64g0_kvq/c/w34_6/LQ/clip_000`
- `16.99 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.58 s)
- `17.38 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-0.9843, 0.7725]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.39 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000042.png`, `train_sharp/000/00000043.png`, `train_sharp/000/00000044.png`, `train_sharp/000/00000045.png`, `train_sharp/000/00000046.png`, `train_sharp/000/00000047.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `17.38 s` 🔎 source 640×480, bars every 6/10 px: delivered 128×128, periods measured 9.9/6.1 px → scale across ×1.64, down ×0.61
- `17.70 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-0.9686, 0.9922]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.33 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000017.png`, `train_sharp/000/00000018.png`, `train_sharp/000/00000019.png`, `train_sharp/000/00000020.png`, `train_sharp/000/00000021.png`, `train_sharp/000/00000022.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `17.93 s` ⬅️ DDC called sample(loader, 1) → input (7, 1, 128, 128) float32 in [-0.9294, 0.4588]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.22 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000084.png`, `train_sharp/000/00000085.png`, `train_sharp/000/00000086.png`, `train_sharp/000/00000087.png`, `train_sharp/000/00000088.png`, `train_sharp/000/00000089.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `18.20 s` ⬅️ DDC called sample(loader, 2) → input (7, 1, 128, 128) float32 in [-1, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.27 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000084.png`, `train_sharp/000/00000085.png`, `train_sharp/000/00000086.png`, `train_sharp/000/00000087.png`, `train_sharp/000/00000088.png`, `train_sharp/000/00000089.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `18.32 s` ⬅️ DDC called sample(loader, 3) → input (7, 1, 128, 128) float32 in [-0.6, 0.8353]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `18.45 s` ⬅️ DDC called sample(loader, 4) → input (7, 1, 128, 128) float32 in [-0.5216, 0.4275]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `18.78 s` ⬅️ DDC called sample(loader, 5) → input (7, 1, 128, 128) float32 in [-0.9765, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.33 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `18.91 s` ⬅️ DDC called sample(loader, 6) → input (7, 1, 128, 128) float32 in [-1, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `19.17 s` ⬅️ DDC called sample(loader, 7) → input (7, 1, 128, 128) float32 in [-1, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.26 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `19.59 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp64g0_kvq/c/w916_6/GT/clip_000`
- `20.01 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp64g0_kvq/c/w916_6/LQ/clip_000`
- `20.77 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.75 s)
- `21.07 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-0.9765, 0.7882]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.31 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000042.png`, `train_sharp/000/00000043.png`, `train_sharp/000/00000044.png`, `train_sharp/000/00000045.png`, `train_sharp/000/00000046.png`, `train_sharp/000/00000047.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `21.07 s` 🔎 source 854×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `21.32 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-0.8745, 0.6392]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.24 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000015.png`, `train_sharp/000/00000016.png`, `train_sharp/000/00000017.png`, `train_sharp/000/00000018.png`, `train_sharp/000/00000019.png`, `train_sharp/000/00000020.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `21.46 s` ⬅️ DDC called sample(loader, 1) → input (7, 1, 128, 128) float32 in [-1, 0.851]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000072.png`, `train_sharp/000/00000073.png`, `train_sharp/000/00000074.png`, `train_sharp/000/00000075.png`, `train_sharp/000/00000076.png`, `train_sharp/000/00000077.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `21.59 s` ⬅️ DDC called sample(loader, 2) → input (7, 1, 128, 128) float32 in [-1, 0.6078]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `21.81 s` ⬅️ DDC called sample(loader, 3) → input (7, 1, 128, 128) float32 in [-1, 0.5765]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `22.01 s` ⬅️ DDC called sample(loader, 4) → input (7, 1, 128, 128) float32 in [-1, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.21 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `22.36 s` ⬅️ DDC called sample(loader, 5) → input (7, 1, 128, 128) float32 in [-0.9216, 0.749]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.34 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `22.54 s` ⬅️ DDC called sample(loader, 6) → input (7, 1, 128, 128) float32 in [-0.9529, 0.8275]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `22.96 s` ⬅️ DDC called sample(loader, 7) → input (7, 1, 128, 128) float32 in [-0.9059, 0.7176]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.41 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `22.98 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 2 of 5 probes arrive rotated (by 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `22.98 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `22.98 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp64g0_kvq/w/GT/clip_000`
- `22.98 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp64g0_kvq/w/LQ/clip_000`
- `23.08 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.10 s)
- `23.23 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.15 s)
- `23.38 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-1, 0.0824]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.29 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png`, `train_sharp/000/00000057.png`, `train_sharp/000/00000058.png` … (14 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `23.38 s` 🔎 draw 1: DDC read the frame numbers [33, 34, 35, 36, 37, 38, 39] in the delivered frames
- `23.51 s` ⬅️ DDC called sample(loader, 1) → input (7, 1, 128, 128) float32 in [-1, -0.5137]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `23.51 s` 🔎 draw 2: DDC read the frame numbers [3, 4, 5, 6, 7, 8, 9] in the delivered frames
- `23.80 s` ⬅️ DDC called sample(loader, 2) → input (7, 1, 128, 128) float32 in [-0.9451, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.29 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000051.png`, `train_sharp/000/00000052.png`, `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `23.80 s` 🔎 draw 3: DDC read the frame numbers [51, 52, 53, 54, 55, 56, 57] in the delivered frames
- `23.89 s` ⬅️ DDC called sample(loader, 3) → input (7, 1, 128, 128) float32 in [-1, -0.749]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `23.89 s` 🔎 draw 4: DDC read the frame numbers [0, 1, 2, 3, 4, 5, 6] in the delivered frames
- `24.02 s` ⬅️ DDC called sample(loader, 4) → input (7, 1, 128, 128) float32 in [-1, -0.749]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `24.02 s` 🔎 draw 5: DDC read the frame numbers [1, 2, 3, 4, 5, 6, 7] in the delivered frames
- `24.17 s` ⬅️ DDC called sample(loader, 5) → input (7, 1, 128, 128) float32 in [-1, 0.4196]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `24.17 s` 🔎 draw 6: DDC read the frame numbers [2, 3, 4, 5, 6, 7, 8] in the delivered frames
- `24.34 s` ⬅️ DDC called sample(loader, 6) → input (7, 1, 128, 128) float32 in [-1, 0.5608]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `24.34 s` 🔎 draw 7: DDC read the frame numbers [3, 4, 5, 6, 7, 8, 9] in the delivered frames
- `24.45 s` ⬅️ DDC called sample(loader, 7) → input (7, 1, 128, 128) float32 in [-0.9294, -0.1608]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `24.45 s` 🔎 draw 8: DDC read the frame numbers [4, 5, 6, 7, 8, 9, 10] in the delivered frames
- `24.45 s` 📝 profile, window: 7 frame(s) per item; 7 distinct windows over 8 draws

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `24.45 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `24.46 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp64g0_kvq/i/GT/clip_000`
- `24.47 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp64g0_kvq/i/LQ/clip_000`
- `24.64 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → Film_dataset_1 with 400 item(s) (0.16 s)
- `24.80 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-1, 0.9843]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.17 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png`, `train_sharp/000/00000057.png`, `train_sharp/000/00000058.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `24.80 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `24.93 s` ⬅️ DDC called sample(loader, 1) → input (7, 1, 128, 128) float32 in [-1, 0.4902]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `24.93 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `25.20 s` ⬅️ DDC called sample(loader, 2) → input (7, 1, 128, 128) float32 in [-0.7961, 1]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.28 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000051.png`, `train_sharp/000/00000052.png`, `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `25.20 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `25.29 s` ⬅️ DDC called sample(loader, 3) → input (7, 1, 128, 128) float32 in [-0.4667, 0.1137]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.09 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `25.29 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `25.41 s` ⬅️ DDC called sample(loader, 4) → input (7, 1, 128, 128) float32 in [-0.4902, 0.0275]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `25.41 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `25.55 s` ⬅️ DDC called sample(loader, 5) → input (7, 1, 128, 128) float32 in [-0.8431, 1]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.14 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `25.55 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `25.71 s` ⬅️ DDC called sample(loader, 6) → input (7, 1, 128, 128) float32 in [-0.3569, 0.9765]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `25.71 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `25.81 s` ⬅️ DDC called sample(loader, 7) → input (7, 1, 128, 128) float32 in [0.0118, 0.7569]; GT (7, 1, 128, 128) float32 in [0.0039, 0.0039] (0.10 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `25.81 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `25.81 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `25.81 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp64g0_kvq/r/GT/clip_000`
- `25.82 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp64g0_kvq/r/LQ/clip_000`
- `25.82 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `25.97 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.15 s)
- `26.14 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-1, 0.9137]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png`, `train_sharp/000/00000057.png`, `train_sharp/000/00000058.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `26.26 s` ⬅️ DDC called sample(loader, 1) → input (7, 1, 128, 128) float32 in [-1, -0.5294]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `26.54 s` ⬅️ DDC called sample(loader, 2) → input (7, 1, 128, 128) float32 in [-0.9529, 1]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.28 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000051.png`, `train_sharp/000/00000052.png`, `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `26.63 s` ⬅️ DDC called sample(loader, 3) → input (7, 1, 128, 128) float32 in [-1, -0.8118]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.09 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `26.75 s` ⬅️ DDC called sample(loader, 4) → input (7, 1, 128, 128) float32 in [-1, -0.8039]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.11 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `26.89 s` ⬅️ DDC called sample(loader, 5) → input (7, 1, 128, 128) float32 in [-1, 0.4275]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.14 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `27.05 s` ⬅️ DDC called sample(loader, 6) → input (7, 1, 128, 128) float32 in [-1, 0.7098]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.16 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `27.15 s` ⬅️ DDC called sample(loader, 7) → input (7, 1, 128, 128) float32 in [-0.9608, -0.051]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `27.15 s` 🔎 run 1: fingerprint of the 8 items delivered: 28cc47ff95d5007f
- `27.15 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `27.27 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 400 item(s) (0.13 s)
- `27.45 s` ⬅️ DDC called sample(loader, 0) → input (7, 1, 128, 128) float32 in [-1, 0.8039]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.18 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png`, `train_sharp/000/00000057.png`, `train_sharp/000/00000058.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `27.58 s` ⬅️ DDC called sample(loader, 1) → input (7, 1, 128, 128) float32 in [-1, -0.5294]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.13 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `27.87 s` ⬅️ DDC called sample(loader, 2) → input (7, 1, 128, 128) float32 in [-0.9529, 0.6235]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.29 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000051.png`, `train_sharp/000/00000052.png`, `train_sharp/000/00000053.png`, `train_sharp/000/00000054.png`, `train_sharp/000/00000055.png`, `train_sharp/000/00000056.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `27.97 s` ⬅️ DDC called sample(loader, 3) → input (7, 1, 128, 128) float32 in [-1, -0.7961]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000000.png`, `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `28.09 s` ⬅️ DDC called sample(loader, 4) → input (7, 1, 128, 128) float32 in [-1, -0.7961]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.12 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000001.png`, `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `28.24 s` ⬅️ DDC called sample(loader, 5) → input (7, 1, 128, 128) float32 in [-1, 0.098]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.15 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000002.png`, `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `28.41 s` ⬅️ DDC called sample(loader, 6) → input (7, 1, 128, 128) float32 in [-1, 0.4824]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.17 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000003.png`, `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `28.52 s` ⬅️ DDC called sample(loader, 7) → input (7, 1, 128, 128) float32 in [-0.9608, -0.2157]; GT (7, 1, 128, 128) float32 in [-1, 1] (0.10 s)
  - your loader opened (served from the fixture): `train_sharp/000/00000004.png`, `train_sharp/000/00000005.png`, `train_sharp/000/00000006.png`, `train_sharp/000/00000007.png`, `train_sharp/000/00000008.png`, `train_sharp/000/00000009.png` … (7 files)
  - operations recorded: `numpy.clip` ×91, `numpy.array` ×84, `numpy.ndarray.astype` ×77, `PIL.Image.convert` ×56, `PIL.Image.fromarray` ×42, `random.randint` ×39, `random.uniform` ×38, `PIL.Image.size` ×31 … (81 functions)
- `28.52 s` 🔎 run 2: fingerprint of the 8 items delivered: cc930128d7520a1d
- `28.52 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back different: something in the loader draws at random outside the generators DDC fixes
- `28.54 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back different: something in the loader draws at random outside the generators DDC fixes; probable cause: albumentations, which keeps a random generator of its own, called by the loader

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. frames = 7 (from configs/rrtn.yaml: datasets.train.num_frame); scale = 1 (from configs/rrtn.yaml: datasets.train.scale); rotation = 'allowed' (from configs/rrtn.yaml: datasets.train.use_rot); patch = [128, 128] (from configs/rrtn.yaml: datasets.train.gt_size); window = 'moves' (from /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rrtn/contract.yml); operator_order = 'random' (from /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rrtn/contract.yml).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `56.24 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `77.21 s` 📝 DDC ran the wizard again, in a separate process, with configs/rrtn.yaml:datasets.train.num_frame = 3: finished
- `107.36 s` 📝 DDC ran the wizard again, in a separate process, with configs/rrtn.yaml:datasets.train.use_rot = False: finished
- `139.01 s` 📝 DDC ran the wizard again, in a separate process, with configs/rrtn.yaml:datasets.train.gt_size = [64, 64]: finished
- `270.64 s` 📝 DDC ran the wizard again, in a separate process, with configs/rrtn.yaml:datasets.train.is_train = False: finished
- `300.58 s` 📝 DDC ran the wizard again, in a separate process, with configs/rrtn.yaml:datasets.train.random_reverse = True: finished
- `330.55 s` 📝 DDC ran the wizard again, in a separate process, with configs/rrtn.yaml:datasets.train.use_flip = False: finished
- `359.59 s` 📝 DDC ran the wizard again, in a separate process, with configs/rrtn.yaml:datasets.train.normalizing = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `359.61 s` ✅ PASS · requirement:frames: frames: declared 7 (configs/rrtn.yaml: datasets.train.num_frame); 7 frame(s) per item
- `359.61 s` ✅ PASS · requirement:scale: scale: declared 1 (configs/rrtn.yaml: datasets.train.scale); target [128, 128], input [128, 128]
- `359.61 s` ✅ PASS · requirement:rotation: rotation: declared 'allowed' (configs/rrtn.yaml: datasets.train.use_rot); 2 of 5 probes rotated
- `359.61 s` ✅ PASS · requirement:patch: patch: declared [128, 128] (configs/rrtn.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [128, 128]
- `359.61 s` ✅ PASS · requirement:window: window: declared 'moves' (/home/laura/02ImproveData/github/treatment-identity/studies/loaders/rrtn/contract.yml); 7 frame(s) per item; 7 distinct windows over 8 draws
- `359.61 s` ❌ FAIL · requirement:operator_order: operator_order: declared 'random' (/home/laura/02ImproveData/github/treatment-identity/studies/loaders/rrtn/contract.yml); each of 28 functions made its calls in the same order in every draw
- `359.61 s` ✅ PASS · follows:frames: configs/rrtn.yaml: datasets.train.num_frame changed to 3: the delivery follows
- `359.61 s` ✅ PASS · follows:rotation: configs/rrtn.yaml: datasets.train.use_rot changed to False: the delivery follows
- `359.61 s` ✅ PASS · follows:patch: configs/rrtn.yaml: datasets.train.gt_size changed to [64, 64]: the delivery follows

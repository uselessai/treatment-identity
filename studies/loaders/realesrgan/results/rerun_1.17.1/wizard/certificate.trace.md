# What DDC did, step by step: RealESRGANDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/Real-ESRGAN --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/realesrgan/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/realesrgan/results/rerun_1.17.1/wizard --follow-config -- python realesrgan/train.py -opt options/train_realesrnet_x4plus.yml`, from `/path/to/Real-ESRGAN`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 93.0 s: DDC wrote 30 fixture(s), called your loader's `build` 16 time(s) and `sample` 95 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 4 | [Profile · content scale](#step-4) | 20 | 10 | 50 |  |
| 5 | [Profile · frame window](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ❌ FAIL `requirement:scale`, ❌ FAIL `requirement:patch`, ✅ PASS `requirement:rotation`, ❌ FAIL `follows:scale`, ❌ FAIL `follows:patch`, ✅ PASS `follows:rotation` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `realesrgan/train.py -opt options/train_realesrnet_x4plus.yml` in /path/to/Real-ESRGAN and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.59 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.59 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub (gt)
- `1.13 s` 📝 the project created its training DataLoader: dataset RealESRGANDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.13 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.49 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp62hw5svs/s/GT/clip_000`
- `1.85 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp62hw5svs/s/LQ/clip_000`
- `2.52 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.67 s)
- `2.53 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
- `2.53 s` 🔎 input: one frame [400, 400, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `2.53 s` 🔎 GT: one frame [400, 400, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.53 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.54 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp62hw5svs/o/GT/clip_000`
- `2.55 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp62hw5svs/o/LQ/clip_000`
- `2.65 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.10 s)
- `2.65 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `random.choice` ×3, `basicsr.data.degradations.random_mixed_kernels` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.65 s` 🔎 draw 1: 18 calls recorded, 11 different functions
- `2.65 s` ⬅️ DDC called sample(loader, 1) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000001.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `random.choice` ×3, `basicsr.data.degradations.random_mixed_kernels` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.65 s` 🔎 draw 2: 18 calls recorded, 11 different functions
- `2.66 s` ⬅️ DDC called sample(loader, 2) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000002.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.66 s` 🔎 draw 3: 19 calls recorded, 11 different functions
- `2.66 s` ⬅️ DDC called sample(loader, 3) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000003.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `random.choice` ×3, `basicsr.data.degradations.random_mixed_kernels` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.66 s` 🔎 draw 4: 18 calls recorded, 11 different functions
- `2.66 s` ⬅️ DDC called sample(loader, 4) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `random.choice` ×3, `basicsr.data.degradations.random_mixed_kernels` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.66 s` 🔎 draw 5: 18 calls recorded, 11 different functions
- `2.66 s` ⬅️ DDC called sample(loader, 5) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `random.choice` ×3, `basicsr.data.degradations.random_mixed_kernels` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.66 s` 🔎 draw 6: 18 calls recorded, 11 different functions
- `2.67 s` ⬅️ DDC called sample(loader, 6) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `random.choice` ×3, `basicsr.data.degradations.random_mixed_kernels` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.67 s` 🔎 draw 7: 18 calls recorded, 11 different functions
- `2.67 s` ⬅️ DDC called sample(loader, 7) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `random.choice` ×3, `basicsr.data.degradations.random_mixed_kernels` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.67 s` 🔎 draw 8: 18 calls recorded, 11 different functions
- `2.67 s` ⬅️ DDC called sample(loader, 8) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000008.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×3, `random.choice` ×2, `basicsr.data.degradations.random_mixed_kernels` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (10 functions)
- `2.67 s` 🔎 draw 9: 15 calls recorded, 10 different functions
- `2.67 s` ⬅️ DDC called sample(loader, 9) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000009.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `numpy.pad` ×2, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.67 s` 🔎 draw 10: 19 calls recorded, 11 different functions
- `2.67 s` ⬅️ DDC called sample(loader, 10) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000010.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×4, `random.choice` ×3, `basicsr.data.degradations.random_mixed_kernels` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.67 s` 🔎 draw 11: 18 calls recorded, 11 different functions
- `2.68 s` ⬅️ DDC called sample(loader, 11) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000011.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `2.68 s` 🔎 draw 12: 19 calls recorded, 11 different functions
- `2.68 s` 📝 profile, operators: each of 1 functions made its calls in the same order in every draw

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.68 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.07 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp62hw5svs/c/w169_6/GT/clip_000`
- `3.47 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp62hw5svs/c/w169_6/LQ/clip_000`
- `4.24 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.77 s)
- `4.24 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `4.54 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp62hw5svs/c/w169_12/GT/clip_000`
- `4.84 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp62hw5svs/c/w169_12/LQ/clip_000`
- `5.41 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.56 s)
- `5.42 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `5.42 s` 🔎 source 480×854, bars every 12/20 px: delivered 400×400, periods measured 12.1/20.0 px → scale across ×1.01, down ×1.00
- `5.42 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `5.43 s` ⬅️ DDC called sample(loader, 1) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000001.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `5.43 s` ⬅️ DDC called sample(loader, 2) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000002.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `5.44 s` ⬅️ DDC called sample(loader, 3) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000003.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `5.45 s` ⬅️ DDC called sample(loader, 4) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `5.45 s` ⬅️ DDC called sample(loader, 5) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `5.46 s` ⬅️ DDC called sample(loader, 6) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `5.47 s` ⬅️ DDC called sample(loader, 7) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `5.76 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp62hw5svs/c/w43_6/GT/clip_000`
- `6.05 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp62hw5svs/c/w43_6/LQ/clip_000`
- `6.65 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.59 s)
- `6.66 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `6.86 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp62hw5svs/c/w43_12/GT/clip_000`
- `7.05 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp62hw5svs/c/w43_12/LQ/clip_000`
- `7.49 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.43 s)
- `7.50 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `7.50 s` 🔎 source 480×640, bars every 12/20 px: delivered 400×400, periods measured 12.1/20.0 px → scale across ×1.01, down ×1.00
- `7.50 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `7.51 s` ⬅️ DDC called sample(loader, 1) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000001.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `7.51 s` ⬅️ DDC called sample(loader, 2) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000002.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `7.52 s` ⬅️ DDC called sample(loader, 3) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000003.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `7.52 s` ⬅️ DDC called sample(loader, 4) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `7.53 s` ⬅️ DDC called sample(loader, 5) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `7.53 s` ⬅️ DDC called sample(loader, 6) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `7.54 s` ⬅️ DDC called sample(loader, 7) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `7.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp62hw5svs/c/w11_6/GT/clip_000`
- `8.03 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp62hw5svs/c/w11_6/LQ/clip_000`
- `8.50 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.47 s)
- `8.50 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `8.65 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp62hw5svs/c/w11_12/GT/clip_000`
- `8.80 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp62hw5svs/c/w11_12/LQ/clip_000`
- `9.15 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.35 s)
- `9.16 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `9.16 s` 🔎 source 480×480, bars every 12/20 px: delivered 400×400, periods measured 12.1/20.0 px → scale across ×1.01, down ×1.00
- `9.16 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `9.16 s` ⬅️ DDC called sample(loader, 1) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000001.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `9.17 s` ⬅️ DDC called sample(loader, 2) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000002.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `9.17 s` ⬅️ DDC called sample(loader, 3) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000003.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `9.18 s` ⬅️ DDC called sample(loader, 4) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `9.18 s` ⬅️ DDC called sample(loader, 5) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `9.19 s` ⬅️ DDC called sample(loader, 6) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `9.19 s` ⬅️ DDC called sample(loader, 7) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `9.51 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp62hw5svs/c/w34_6/GT/clip_000`
- `9.83 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp62hw5svs/c/w34_6/LQ/clip_000`
- `10.42 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.59 s)
- `10.43 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `10.63 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp62hw5svs/c/w34_12/GT/clip_000`
- `10.84 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp62hw5svs/c/w34_12/LQ/clip_000`
- `11.27 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.43 s)
- `11.28 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `11.28 s` 🔎 source 640×480, bars every 12/20 px: delivered 400×400, periods measured 12.1/20.0 px → scale across ×1.01, down ×1.00
- `11.28 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `11.29 s` ⬅️ DDC called sample(loader, 1) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000001.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `11.29 s` ⬅️ DDC called sample(loader, 2) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000002.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `11.30 s` ⬅️ DDC called sample(loader, 3) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000003.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `11.30 s` ⬅️ DDC called sample(loader, 4) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `11.31 s` ⬅️ DDC called sample(loader, 5) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `11.31 s` ⬅️ DDC called sample(loader, 6) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `11.32 s` ⬅️ DDC called sample(loader, 7) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `11.74 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp62hw5svs/c/w916_6/GT/clip_000`
- `12.16 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp62hw5svs/c/w916_6/LQ/clip_000`
- `12.92 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.76 s)
- `12.93 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `13.21 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp62hw5svs/c/w916_12/GT/clip_000`
- `13.48 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp62hw5svs/c/w916_12/LQ/clip_000`
- `14.03 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.55 s)
- `14.04 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.04 s` 🔎 source 854×480, bars every 12/20 px: delivered 400×400, periods measured 12.1/20.0 px → scale across ×1.01, down ×1.00
- `14.04 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.05 s` ⬅️ DDC called sample(loader, 1) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000001.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.05 s` ⬅️ DDC called sample(loader, 2) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000002.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.06 s` ⬅️ DDC called sample(loader, 3) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000003.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.07 s` ⬅️ DDC called sample(loader, 4) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.07 s` ⬅️ DDC called sample(loader, 5) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.08 s` ⬅️ DDC called sample(loader, 6) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.09 s` ⬅️ DDC called sample(loader, 7) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.38 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `14.38 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.38 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp62hw5svs/w/GT/clip_000`
- `14.39 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp62hw5svs/w/LQ/clip_000`
- `14.48 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.10 s)
- `14.49 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.49 s` 🔎 draw 1: DDC read the frame numbers [0] in the delivered frames
- `14.49 s` ⬅️ DDC called sample(loader, 1) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000001.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.50 s` 🔎 draw 2: DDC read the frame numbers [1] in the delivered frames
- `14.50 s` ⬅️ DDC called sample(loader, 2) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000002.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.51 s` 🔎 draw 3: DDC read the frame numbers [2] in the delivered frames
- `14.51 s` ⬅️ DDC called sample(loader, 3) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000003.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.51 s` 🔎 draw 4: DDC read the frame numbers [3] in the delivered frames
- `14.52 s` ⬅️ DDC called sample(loader, 4) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.52 s` 🔎 draw 5: DDC read the frame numbers [4] in the delivered frames
- `14.52 s` ⬅️ DDC called sample(loader, 5) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.53 s` 🔎 draw 6: DDC read the frame numbers [5] in the delivered frames
- `14.53 s` ⬅️ DDC called sample(loader, 6) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.53 s` 🔎 draw 7: DDC read the frame numbers [6] in the delivered frames
- `14.54 s` ⬅️ DDC called sample(loader, 7) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.54 s` 🔎 draw 8: DDC read the frame numbers [7] in the delivered frames
- `14.54 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `14.54 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.55 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp62hw5svs/i/GT/clip_000`
- `14.56 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp62hw5svs/i/LQ/clip_000`
- `14.68 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → RealESRGANDataset with 16 item(s) (0.12 s)
- `14.68 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.68 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.68 s` ⬅️ DDC called sample(loader, 1) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000001.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.68 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.68 s` ⬅️ DDC called sample(loader, 2) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000002.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.69 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.69 s` ⬅️ DDC called sample(loader, 3) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000003.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.69 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.69 s` ⬅️ DDC called sample(loader, 4) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.69 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.69 s` ⬅️ DDC called sample(loader, 5) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.69 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.69 s` ⬅️ DDC called sample(loader, 6) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.69 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.70 s` ⬅️ DDC called sample(loader, 7) → input (3, 400, 400) float32 in [0.502, 0.502]; GT (3, 400, 400) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.70 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `14.70 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `14.70 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp62hw5svs/r/GT/clip_000`
- `14.70 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp62hw5svs/r/LQ/clip_000`
- `14.70 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.79 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.09 s)
- `14.79 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.80 s` ⬅️ DDC called sample(loader, 1) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000001.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.80 s` ⬅️ DDC called sample(loader, 2) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000002.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.80 s` ⬅️ DDC called sample(loader, 3) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000003.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.81 s` ⬅️ DDC called sample(loader, 4) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.81 s` ⬅️ DDC called sample(loader, 5) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.81 s` ⬅️ DDC called sample(loader, 6) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.81 s` ⬅️ DDC called sample(loader, 7) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.82 s` 🔎 run 1: fingerprint of the 8 items delivered: 7bd1057e83bebf3a
- `14.82 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.91 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → RealESRGANDataset with 16 item(s) (0.09 s)
- `14.91 s` ⬅️ DDC called sample(loader, 0) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000000.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.92 s` ⬅️ DDC called sample(loader, 1) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000001.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.92 s` ⬅️ DDC called sample(loader, 2) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000002.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.92 s` ⬅️ DDC called sample(loader, 3) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000003.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.92 s` ⬅️ DDC called sample(loader, 4) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000004.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.93 s` ⬅️ DDC called sample(loader, 5) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000005.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.93 s` ⬅️ DDC called sample(loader, 6) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000006.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.93 s` ⬅️ DDC called sample(loader, 7) → input (3, 400, 400) float32 in [0, 1]; GT (3, 400, 400) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub/00000007.png`
  - operations recorded: `numpy.random.mtrand.RandomState.uniform` ×5, `random.choice` ×3, `basicsr.data.degradations.circular_lowpass_kernel` ×2, `numpy.pad` ×2, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` ×1, `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` ×1, `basicsr.utils.file_client.get` ×1, `basicsr.imfrombytes` ×1 … (11 functions)
- `14.94 s` 🔎 run 2: fingerprint of the 8 items delivered: 7bd1057e83bebf3a
- `14.94 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 4 (from options/train_realesrnet_x4plus.yml: scale); patch = 256 (from options/train_realesrnet_x4plus.yml: gt_size); rotation = 'none' (from options/train_realesrnet_x4plus.yml: datasets.train.use_rot).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `30.18 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `46.22 s` 📝 DDC ran the wizard again, in a separate process, with options/train_realesrnet_x4plus.yml:scale = 2: finished
- `62.29 s` 📝 DDC ran the wizard again, in a separate process, with options/train_realesrnet_x4plus.yml:gt_size = 128: finished
- `78.33 s` 📝 DDC ran the wizard again, in a separate process, with options/train_realesrnet_x4plus.yml:datasets.train.use_rot = True: finished
- `93.56 s` 📝 DDC ran the wizard again, in a separate process, with options/train_realesrnet_x4plus.yml:datasets.train.use_hflip = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `93.58 s` ❌ FAIL · requirement:scale: scale: declared 4 (options/train_realesrnet_x4plus.yml: scale); target [400, 400], input [400, 400]
- `93.58 s` ❌ FAIL · requirement:patch: patch: declared 256 (options/train_realesrnet_x4plus.yml: gt_size); stored stream fixture delivered [400, 400]; stored [480, 854] delivered [400, 400]; stored [480, 640] delivered [400, 400]; stored [480, 480] delivered [400, 400]; stored [640, 480] delivered [400, 400]; stored [854, 480] delivered [400, 400]
- `93.58 s` ✅ PASS · requirement:rotation: rotation: declared 'none' (options/train_realesrnet_x4plus.yml: datasets.train.use_rot); 0 of 5 probes rotated
- `93.58 s` ❌ FAIL · follows:scale: options/train_realesrnet_x4plus.yml: scale changed to 2: the delivery does not follow (observed 1.0)
- `93.58 s` ❌ FAIL · follows:patch: options/train_realesrnet_x4plus.yml: gt_size changed to 128: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [400, 400]}, {'stored': [480, 854], 'delivered': [400, 400]}, {'stored': [480, 640], 'delivered': [400, 400]}, {'stored': [480, 480], 'delivered': [400, 400]}, {'stored': [640, 480], 'delivered': [400, 400]}, {'stored': [854, 480], 'delivered': [400, 400]}])
- `93.58 s` ✅ PASS · follows:rotation: options/train_realesrnet_x4plus.yml: datasets.train.use_rot changed to True: the delivery follows

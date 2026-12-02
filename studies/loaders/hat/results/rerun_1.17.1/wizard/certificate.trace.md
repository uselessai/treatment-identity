# What DDC did, step by step: PairedImageDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/HAT --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/hat/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/hat/results/rerun_1.17.1/wizard --follow-config -- python hat/train.py -opt options/train/train_HAT_SRx2_from_scratch.yml`, from `/path/to/HAT`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 54.8 s: DDC wrote 20 fixture(s), called your loader's `build` 12 time(s) and `sample` 90 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ✅ PASS `requirement:scale`, ✅ PASS `requirement:input`, ✅ PASS `requirement:rotation`, ✅ PASS `follows:scale`, ✅ PASS `follows:rotation` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `hat/train.py -opt options/train/train_HAT_SRx2_from_scratch.yml` in /path/to/HAT and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.65 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.65 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/HAT/datasets/DF2K/DF2K_bicx2_sub (lq), /path/to/HAT/datasets/DF2K/DF2K_HR_sub (gt), /path/to/HAT/datasets/Set14/LRbicx2 (lq), /path/to/HAT/datasets/Set5/LRbicx2 (lq), /path/to/HAT/datasets/Set14/GTmod2 (gt), /path/to/HAT/datasets/Set5/GTmod2 (gt)
- `1.44 s` 📝 the project created its training DataLoader: dataset PairedImageDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.44 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.79 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp28ho6g35/s/GT/clip_000`
- `2.15 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp28ho6g35/s/LQ/clip_000`
- `2.85 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.69 s)
- `2.85 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `2.85 s` 🔎 input: one frame [64, 64, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `2.85 s` 🔎 GT: one frame [128, 128, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.85 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.86 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp28ho6g35/o/GT/clip_000`
- `2.87 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp28ho6g35/o/LQ/clip_000`
- `2.98 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.10 s)
- `2.98 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `2.98 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s002.png`, `DF2K/DF2K_bicx2_sub/000001_s002.png`
- `2.98 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s003.png`, `DF2K/DF2K_bicx2_sub/000001_s003.png`
- `2.98 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s004.png`, `DF2K/DF2K_bicx2_sub/000001_s004.png`
- `2.98 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s005.png`, `DF2K/DF2K_bicx2_sub/000001_s005.png`
- `2.98 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s006.png`, `DF2K/DF2K_bicx2_sub/000001_s006.png`
- `2.98 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s007.png`, `DF2K/DF2K_bicx2_sub/000001_s007.png`
- `2.98 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s008.png`, `DF2K/DF2K_bicx2_sub/000001_s008.png`
- `2.98 s` ⬅️ DDC called sample(loader, 8) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s009.png`, `DF2K/DF2K_bicx2_sub/000001_s009.png`
- `2.99 s` ⬅️ DDC called sample(loader, 9) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s010.png`, `DF2K/DF2K_bicx2_sub/000001_s010.png`
- `2.99 s` ⬅️ DDC called sample(loader, 10) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s011.png`, `DF2K/DF2K_bicx2_sub/000001_s011.png`
- `2.99 s` ⬅️ DDC called sample(loader, 11) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s012.png`, `DF2K/DF2K_bicx2_sub/000001_s012.png`
- `2.99 s` 📝 profile, operators: no operator calls were seen

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.99 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.39 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp28ho6g35/c/w169_6/GT/clip_000`
- `3.79 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp28ho6g35/c/w169_6/LQ/clip_000`
- `4.60 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.81 s)
- `4.61 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `4.61 s` 🔎 source 480×854, bars every 6/10 px: delivered 128×128, periods measured 9.9/6.1 px → scale across ×1.64, down ×0.61
- `4.62 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `4.63 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s002.png`, `DF2K/DF2K_bicx2_sub/000001_s002.png`
- `4.64 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s003.png`, `DF2K/DF2K_bicx2_sub/000001_s003.png`
- `4.65 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s004.png`, `DF2K/DF2K_bicx2_sub/000001_s004.png`
- `4.66 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s005.png`, `DF2K/DF2K_bicx2_sub/000001_s005.png`
- `4.67 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s006.png`, `DF2K/DF2K_bicx2_sub/000001_s006.png`
- `4.68 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s007.png`, `DF2K/DF2K_bicx2_sub/000001_s007.png`
- `4.69 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s008.png`, `DF2K/DF2K_bicx2_sub/000001_s008.png`
- `4.99 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp28ho6g35/c/w43_6/GT/clip_000`
- `5.28 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp28ho6g35/c/w43_6/LQ/clip_000`
- `5.88 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.60 s)
- `5.89 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `5.89 s` 🔎 source 480×640, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `5.90 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `5.91 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s002.png`, `DF2K/DF2K_bicx2_sub/000001_s002.png`
- `5.91 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s003.png`, `DF2K/DF2K_bicx2_sub/000001_s003.png`
- `5.92 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s004.png`, `DF2K/DF2K_bicx2_sub/000001_s004.png`
- `5.93 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s005.png`, `DF2K/DF2K_bicx2_sub/000001_s005.png`
- `5.93 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s006.png`, `DF2K/DF2K_bicx2_sub/000001_s006.png`
- `5.94 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s007.png`, `DF2K/DF2K_bicx2_sub/000001_s007.png`
- `5.95 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s008.png`, `DF2K/DF2K_bicx2_sub/000001_s008.png`
- `6.18 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp28ho6g35/c/w11_6/GT/clip_000`
- `6.42 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp28ho6g35/c/w11_6/LQ/clip_000`
- `6.90 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.48 s)
- `6.91 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `6.91 s` 🔎 source 480×480, bars every 6/10 px: delivered 128×128, periods measured 9.9/6.1 px → scale across ×1.64, down ×0.61
- `6.91 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `6.92 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s002.png`, `DF2K/DF2K_bicx2_sub/000001_s002.png`
- `6.92 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s003.png`, `DF2K/DF2K_bicx2_sub/000001_s003.png`
- `6.93 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s004.png`, `DF2K/DF2K_bicx2_sub/000001_s004.png`
- `6.94 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s005.png`, `DF2K/DF2K_bicx2_sub/000001_s005.png`
- `6.94 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s006.png`, `DF2K/DF2K_bicx2_sub/000001_s006.png`
- `6.95 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s007.png`, `DF2K/DF2K_bicx2_sub/000001_s007.png`
- `6.96 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s008.png`, `DF2K/DF2K_bicx2_sub/000001_s008.png`
- `7.26 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp28ho6g35/c/w34_6/GT/clip_000`
- `7.57 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp28ho6g35/c/w34_6/LQ/clip_000`
- `8.18 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.61 s)
- `8.19 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `8.19 s` 🔎 source 640×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `8.20 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `8.20 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s002.png`, `DF2K/DF2K_bicx2_sub/000001_s002.png`
- `8.21 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s003.png`, `DF2K/DF2K_bicx2_sub/000001_s003.png`
- `8.22 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s004.png`, `DF2K/DF2K_bicx2_sub/000001_s004.png`
- `8.23 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s005.png`, `DF2K/DF2K_bicx2_sub/000001_s005.png`
- `8.23 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s006.png`, `DF2K/DF2K_bicx2_sub/000001_s006.png`
- `8.24 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s007.png`, `DF2K/DF2K_bicx2_sub/000001_s007.png`
- `8.25 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s008.png`, `DF2K/DF2K_bicx2_sub/000001_s008.png`
- `8.67 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp28ho6g35/c/w916_6/GT/clip_000`
- `9.08 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp28ho6g35/c/w916_6/LQ/clip_000`
- `9.87 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.79 s)
- `9.88 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `9.88 s` 🔎 source 854×480, bars every 6/10 px: delivered 128×128, periods measured 9.9/6.1 px → scale across ×1.65, down ×0.61
- `9.89 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `9.90 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s002.png`, `DF2K/DF2K_bicx2_sub/000001_s002.png`
- `9.91 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s003.png`, `DF2K/DF2K_bicx2_sub/000001_s003.png`
- `9.92 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s004.png`, `DF2K/DF2K_bicx2_sub/000001_s004.png`
- `9.93 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s005.png`, `DF2K/DF2K_bicx2_sub/000001_s005.png`
- `9.94 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s006.png`, `DF2K/DF2K_bicx2_sub/000001_s006.png`
- `9.95 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s007.png`, `DF2K/DF2K_bicx2_sub/000001_s007.png`
- `9.96 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s008.png`, `DF2K/DF2K_bicx2_sub/000001_s008.png`
- `9.99 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `9.99 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.00 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp28ho6g35/w/GT/clip_000`
- `10.00 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp28ho6g35/w/LQ/clip_000`
- `10.10 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.10 s)
- `10.20 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.10 s)
- `10.20 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 0.3529]; GT (3, 128, 128) float32 in [0, 1] (0.10 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`, `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `10.20 s` 🔎 draw 1: DDC read the frame numbers [1] in the delivered frames
- `10.20 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 0.3569]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s002.png`, `DF2K/DF2K_bicx2_sub/000001_s002.png`
- `10.20 s` 🔎 draw 2: DDC read the frame numbers [2] in the delivered frames
- `10.20 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 0.3569]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s003.png`, `DF2K/DF2K_bicx2_sub/000001_s003.png`
- `10.20 s` 🔎 draw 3: DDC read the frame numbers [3] in the delivered frames
- `10.20 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 0.3569]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s004.png`, `DF2K/DF2K_bicx2_sub/000001_s004.png`
- `10.20 s` 🔎 draw 4: DDC read the frame numbers [4] in the delivered frames
- `10.20 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 0.3608]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s005.png`, `DF2K/DF2K_bicx2_sub/000001_s005.png`
- `10.21 s` 🔎 draw 5: DDC read the frame numbers [5] in the delivered frames
- `10.21 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 0.3608]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s006.png`, `DF2K/DF2K_bicx2_sub/000001_s006.png`
- `10.21 s` 🔎 draw 6: DDC read the frame numbers [6] in the delivered frames
- `10.21 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 0.3608]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s007.png`, `DF2K/DF2K_bicx2_sub/000001_s007.png`
- `10.21 s` 🔎 draw 7: DDC read the frame numbers [7] in the delivered frames
- `10.21 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 0.3647]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s008.png`, `DF2K/DF2K_bicx2_sub/000001_s008.png`
- `10.21 s` 🔎 draw 8: DDC read the frame numbers [8] in the delivered frames
- `10.21 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `10.21 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.21 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp28ho6g35/i/GT/clip_000`
- `10.23 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp28ho6g35/i/LQ/clip_000`
- `10.33 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → PairedImageDataset with 139995 item(s) (0.11 s)
- `10.33 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `10.33 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.34 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s002.png`, `DF2K/DF2K_bicx2_sub/000001_s002.png`
- `10.34 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.34 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s003.png`, `DF2K/DF2K_bicx2_sub/000001_s003.png`
- `10.34 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.34 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s004.png`, `DF2K/DF2K_bicx2_sub/000001_s004.png`
- `10.34 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.34 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s005.png`, `DF2K/DF2K_bicx2_sub/000001_s005.png`
- `10.34 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.34 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s006.png`, `DF2K/DF2K_bicx2_sub/000001_s006.png`
- `10.34 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.34 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s007.png`, `DF2K/DF2K_bicx2_sub/000001_s007.png`
- `10.34 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.34 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s008.png`, `DF2K/DF2K_bicx2_sub/000001_s008.png`
- `10.34 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `10.34 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `10.34 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp28ho6g35/r/GT/clip_000`
- `10.34 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp28ho6g35/r/LQ/clip_000`
- `10.34 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.44 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.10 s)
- `10.44 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 0.3529]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `10.44 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 0.3569]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s002.png`, `DF2K/DF2K_bicx2_sub/000001_s002.png`
- `10.44 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 0.3569]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s003.png`, `DF2K/DF2K_bicx2_sub/000001_s003.png`
- `10.44 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 0.3569]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s004.png`, `DF2K/DF2K_bicx2_sub/000001_s004.png`
- `10.45 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 0.3608]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s005.png`, `DF2K/DF2K_bicx2_sub/000001_s005.png`
- `10.45 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 0.3608]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s006.png`, `DF2K/DF2K_bicx2_sub/000001_s006.png`
- `10.45 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 0.3608]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s007.png`, `DF2K/DF2K_bicx2_sub/000001_s007.png`
- `10.45 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 0.3647]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s008.png`, `DF2K/DF2K_bicx2_sub/000001_s008.png`
- `10.45 s` 🔎 run 1: fingerprint of the 8 items delivered: 53e28fd620e3c72e
- `10.45 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.54 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → PairedImageDataset with 139995 item(s) (0.10 s)
- `10.54 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 0.3529]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s001.png`, `DF2K/DF2K_bicx2_sub/000001_s001.png`
- `10.54 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 0.3569]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s002.png`, `DF2K/DF2K_bicx2_sub/000001_s002.png`
- `10.55 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 0.3569]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s003.png`, `DF2K/DF2K_bicx2_sub/000001_s003.png`
- `10.55 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 0.3569]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s004.png`, `DF2K/DF2K_bicx2_sub/000001_s004.png`
- `10.55 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 0.3608]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s005.png`, `DF2K/DF2K_bicx2_sub/000001_s005.png`
- `10.55 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 0.3608]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s006.png`, `DF2K/DF2K_bicx2_sub/000001_s006.png`
- `10.55 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 0.3608]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s007.png`, `DF2K/DF2K_bicx2_sub/000001_s007.png`
- `10.55 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 0.3647]; GT (3, 128, 128) float32 in [0, 1] (0.00 s)
  - your loader opened (served from the fixture): `DF2K/DF2K_HR_sub/000001_s008.png`, `DF2K/DF2K_bicx2_sub/000001_s008.png`
- `10.55 s` 🔎 run 2: fingerprint of the 8 items delivered: 53e28fd620e3c72e
- `10.55 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 2 (from options/train/train_HAT_SRx2_from_scratch.yml: scale); input = 'stored' (from options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.dataroot_lq); rotation = 'allowed' (from options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `21.42 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `32.93 s` 📝 DDC ran the wizard again, in a separate process, with options/train/train_HAT_SRx2_from_scratch.yml:scale = 4: finished
- `44.61 s` 📝 DDC ran the wizard again, in a separate process, with options/train/train_HAT_SRx2_from_scratch.yml:datasets.train.use_rot = False: finished
- `55.48 s` 📝 DDC ran the wizard again, in a separate process, with options/train/train_HAT_SRx2_from_scratch.yml:datasets.train.use_hflip = False: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `55.50 s` ✅ PASS · requirement:scale: scale: declared 2 (options/train/train_HAT_SRx2_from_scratch.yml: scale); target [128, 128], input [64, 64]
- `55.50 s` ✅ PASS · requirement:input: input: declared 'stored' (options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
- `55.50 s` ✅ PASS · requirement:rotation: rotation: declared 'allowed' (options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot); 3 of 5 probes rotated
- `55.50 s` ✅ PASS · follows:scale: options/train/train_HAT_SRx2_from_scratch.yml: scale changed to 4: the delivery follows
- `55.50 s` ✅ PASS · follows:rotation: options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot changed to False: the delivery follows

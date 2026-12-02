# What DDC did, step by step: lama.InpaintingTrainDataset

Run with `python -m treatment_identity check --adapter studies/adapters/adapters_lama.py:LamaAdapter --adapter-args '{"root": "/home/laura/02ImproveData/zLaMa"}' --contract studies/loaders/lama/contract.yml --out studies/loaders/lama/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 7 steps in 10.2 s: DDC wrote 22 fixture(s), called your loader's `build` 12 time(s) and `sample` 91 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 1 | [Profile · streams: what the model receives](#step-1) | 2 | 1 | 1 |  |
| 2 | [Profile · operations](#step-2) | 2 | 1 | 12 |  |
| 3 | [Profile · content scale](#step-3) | 12 | 6 | 46 |  |
| 4 | [Profile · frame window](#step-4) | 2 | 1 | 8 |  |
| 5 | [Profile · input source](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · same items twice](#step-6) | 2 | 2 | 16 |  |
| 7 | [Requirements judged on the profile](#step-7) | 0 | 0 | 0 | ❌ FAIL `requirement:patch` |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.60 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.98 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmphuigg8ty/s/GT/clip_000`
- `2.38 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmphuigg8ty/s/LQ/clip_000`
- `2.39 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 100 item(s) (0.00 s)
- `2.40 s` ⬅️ DDC called sample(loader, 0) → input (512, 512, 3) float32 in [0, 1]; GT (512, 512, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `rectangle` ×1
- `2.40 s` 🔎 input: one frame [512, 512, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `2.40 s` 🔎 GT: one frame [512, 512, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.40 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.41 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmphuigg8ty/o/GT/clip_000`
- `2.42 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmphuigg8ty/o/LQ/clip_000`
- `2.42 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 100 item(s) (0.00 s)
- `2.42 s` ⬅️ DDC called sample(loader, 0) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×1
- `2.42 s` 🔎 draw 1: operations in this order: rectangle
- `2.42 s` ⬅️ DDC called sample(loader, 1) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×1
- `2.42 s` 🔎 draw 2: operations in this order: rectangle
- `2.42 s` ⬅️ DDC called sample(loader, 2) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×1
- `2.42 s` 🔎 draw 3: operations in this order: rectangle
- `2.42 s` ⬅️ DDC called sample(loader, 3) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×1
- `2.42 s` 🔎 draw 4: operations in this order: rectangle
- `2.43 s` ⬅️ DDC called sample(loader, 4) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `irregular` ×1
- `2.43 s` 🔎 draw 5: operations in this order: irregular
- `2.43 s` ⬅️ DDC called sample(loader, 5) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `irregular` ×1
- `2.43 s` 🔎 draw 6: operations in this order: irregular
- `2.43 s` ⬅️ DDC called sample(loader, 6) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×1
- `2.43 s` 🔎 draw 7: operations in this order: rectangle
- `2.43 s` ⬅️ DDC called sample(loader, 7) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×1
- `2.43 s` 🔎 draw 8: operations in this order: rectangle
- `2.43 s` ⬅️ DDC called sample(loader, 8) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `irregular` ×1
- `2.43 s` 🔎 draw 9: operations in this order: irregular
- `2.43 s` ⬅️ DDC called sample(loader, 9) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×1
- `2.43 s` 🔎 draw 10: operations in this order: rectangle
- `2.43 s` ⬅️ DDC called sample(loader, 10) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×1
- `2.43 s` 🔎 draw 11: operations in this order: rectangle
- `2.43 s` ⬅️ DDC called sample(loader, 11) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `irregular` ×1
- `2.43 s` 🔎 draw 12: operations in this order: irregular
- `2.43 s` 📝 profile, operators: 2 distinct orders over 12 draws

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.43 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.06 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmphuigg8ty/c/w169_6/GT/clip_000`
- `3.75 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmphuigg8ty/c/w169_6/LQ/clip_000`
- `3.76 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 100 item(s) (0.01 s)
- `3.77 s` ⬅️ DDC called sample(loader, 0) → input (480, 854, 3) float32 in [0, 1]; GT (480, 854, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×1, `rectangle` ×1
- `3.78 s` 🔎 source 480×854, bars every 6/10 px: delivered 480×854, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `3.80 s` ⬅️ DDC called sample(loader, 0) → input (480, 854, 3) float32 in [0, 1]; GT (480, 854, 3) float32 in [0, 1] (0.03 s)
  - operations recorded: `irregular` ×2, `rectangle` ×1
- `3.83 s` ⬅️ DDC called sample(loader, 1) → input (480, 854, 3) float32 in [0, 1]; GT (480, 854, 3) float32 in [0, 1] (0.03 s)
  - operations recorded: `irregular` ×3, `rectangle` ×1
- `3.85 s` ⬅️ DDC called sample(loader, 2) → input (480, 854, 3) float32 in [0, 1]; GT (480, 854, 3) float32 in [0, 1] (0.02 s)
  - operations recorded: `irregular` ×3, `rectangle` ×2
- `3.88 s` ⬅️ DDC called sample(loader, 3) → input (480, 854, 3) float32 in [0, 1]; GT (480, 854, 3) float32 in [0, 1] (0.02 s)
  - operations recorded: `irregular` ×4, `rectangle` ×2
- `3.89 s` ⬅️ DDC called sample(loader, 4) → input (480, 854, 3) float32 in [0, 1]; GT (480, 854, 3) float32 in [0, 1] (0.02 s)
  - operations recorded: `irregular` ×4, `rectangle` ×3
- `3.91 s` ⬅️ DDC called sample(loader, 5) → input (480, 854, 3) float32 in [0, 1]; GT (480, 854, 3) float32 in [0, 1] (0.02 s)
  - operations recorded: `irregular` ×4, `rectangle` ×4
- `3.93 s` ⬅️ DDC called sample(loader, 6) → input (480, 854, 3) float32 in [0, 1]; GT (480, 854, 3) float32 in [0, 1] (0.02 s)
  - operations recorded: `irregular` ×5, `rectangle` ×4
- `3.94 s` ⬅️ DDC called sample(loader, 7) → input (480, 854, 3) float32 in [0, 1]; GT (480, 854, 3) float32 in [0, 1] (0.02 s)
  - operations recorded: `irregular` ×5, `rectangle` ×5
- `4.55 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmphuigg8ty/c/w43_6/GT/clip_000`
- `5.04 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmphuigg8ty/c/w43_6/LQ/clip_000`
- `5.05 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 100 item(s) (0.01 s)
- `5.06 s` ⬅️ DDC called sample(loader, 0) → input (480, 640, 3) float32 in [0, 1]; GT (480, 640, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×6, `rectangle` ×5
- `5.41 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmphuigg8ty/c/w43_12/GT/clip_000`
- `5.76 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmphuigg8ty/c/w43_12/LQ/clip_000`
- `5.76 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 100 item(s) (0.01 s)
- `5.77 s` ⬅️ DDC called sample(loader, 0) → input (480, 640, 3) float32 in [0, 1]; GT (480, 640, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×6, `rectangle` ×6
- `5.77 s` 🔎 source 480×640, bars every 12/20 px: delivered 480×640, periods measured 12.1/20.0 px → scale across ×1.00, down ×1.00
- `5.78 s` ⬅️ DDC called sample(loader, 0) → input (480, 640, 3) float32 in [0, 1]; GT (480, 640, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `rectangle` ×7, `irregular` ×6
- `5.79 s` ⬅️ DDC called sample(loader, 1) → input (480, 640, 3) float32 in [0, 1]; GT (480, 640, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×7, `rectangle` ×7
- `5.79 s` ⬅️ DDC called sample(loader, 2) → input (480, 640, 3) float32 in [0, 1]; GT (480, 640, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×8, `rectangle` ×7
- `5.80 s` ⬅️ DDC called sample(loader, 3) → input (480, 640, 3) float32 in [0, 1]; GT (480, 640, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×9, `rectangle` ×7
- `5.82 s` ⬅️ DDC called sample(loader, 4) → input (480, 640, 3) float32 in [0, 1]; GT (480, 640, 3) float32 in [0, 1] (0.02 s)
  - operations recorded: `irregular` ×9, `rectangle` ×8
- `5.82 s` ⬅️ DDC called sample(loader, 5) → input (480, 640, 3) float32 in [0, 1]; GT (480, 640, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×9, `rectangle` ×9
- `5.83 s` ⬅️ DDC called sample(loader, 6) → input (480, 640, 3) float32 in [0, 1]; GT (480, 640, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×10, `rectangle` ×9
- `5.84 s` ⬅️ DDC called sample(loader, 7) → input (480, 640, 3) float32 in [0, 1]; GT (480, 640, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×10, `rectangle` ×10
- `6.22 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmphuigg8ty/c/w11_6/GT/clip_000`
- `6.60 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmphuigg8ty/c/w11_6/LQ/clip_000`
- `6.61 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 100 item(s) (0.01 s)
- `6.61 s` ⬅️ DDC called sample(loader, 0) → input (480, 480, 3) float32 in [0, 1]; GT (480, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×11, `rectangle` ×10
- `6.62 s` 🔎 source 480×480, bars every 6/10 px: delivered 480×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `6.62 s` ⬅️ DDC called sample(loader, 0) → input (480, 480, 3) float32 in [0, 1]; GT (480, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×11, `rectangle` ×11
- `6.63 s` ⬅️ DDC called sample(loader, 1) → input (480, 480, 3) float32 in [0, 1]; GT (480, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×12, `rectangle` ×11
- `6.63 s` ⬅️ DDC called sample(loader, 2) → input (480, 480, 3) float32 in [0, 1]; GT (480, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×12, `rectangle` ×12
- `6.64 s` ⬅️ DDC called sample(loader, 3) → input (480, 480, 3) float32 in [0, 1]; GT (480, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×13, `rectangle` ×12
- `6.65 s` ⬅️ DDC called sample(loader, 4) → input (480, 480, 3) float32 in [0, 1]; GT (480, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×13, `rectangle` ×13
- `6.65 s` ⬅️ DDC called sample(loader, 5) → input (480, 480, 3) float32 in [0, 1]; GT (480, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×14, `rectangle` ×13
- `6.66 s` ⬅️ DDC called sample(loader, 6) → input (480, 480, 3) float32 in [0, 1]; GT (480, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×14, `rectangle` ×14
- `6.67 s` ⬅️ DDC called sample(loader, 7) → input (480, 480, 3) float32 in [0, 1]; GT (480, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×15, `rectangle` ×14
- `7.19 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmphuigg8ty/c/w34_6/GT/clip_000`
- `7.70 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmphuigg8ty/c/w34_6/LQ/clip_000`
- `7.71 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 100 item(s) (0.01 s)
- `7.72 s` ⬅️ DDC called sample(loader, 0) → input (640, 480, 3) float32 in [0, 1]; GT (640, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×15, `rectangle` ×15
- `7.72 s` 🔎 source 640×480, bars every 6/10 px: delivered 640×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `7.77 s` ⬅️ DDC called sample(loader, 0) → input (640, 480, 3) float32 in [0, 1]; GT (640, 480, 3) float32 in [0, 1] (0.05 s)
  - operations recorded: `rectangle` ×16, `irregular` ×15
- `7.79 s` ⬅️ DDC called sample(loader, 1) → input (640, 480, 3) float32 in [0, 1]; GT (640, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×16, `rectangle` ×16
- `7.79 s` ⬅️ DDC called sample(loader, 2) → input (640, 480, 3) float32 in [0, 1]; GT (640, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `rectangle` ×17, `irregular` ×16
- `7.80 s` ⬅️ DDC called sample(loader, 3) → input (640, 480, 3) float32 in [0, 1]; GT (640, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×17, `rectangle` ×17
- `7.82 s` ⬅️ DDC called sample(loader, 4) → input (640, 480, 3) float32 in [0, 1]; GT (640, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `rectangle` ×18, `irregular` ×17
- `7.82 s` ⬅️ DDC called sample(loader, 5) → input (640, 480, 3) float32 in [0, 1]; GT (640, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×18, `rectangle` ×18
- `7.83 s` ⬅️ DDC called sample(loader, 6) → input (640, 480, 3) float32 in [0, 1]; GT (640, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×19, `rectangle` ×18
- `7.84 s` ⬅️ DDC called sample(loader, 7) → input (640, 480, 3) float32 in [0, 1]; GT (640, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×19, `rectangle` ×19
- `8.58 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmphuigg8ty/c/w916_6/GT/clip_000`
- `9.47 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmphuigg8ty/c/w916_6/LQ/clip_000`
- `9.48 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 100 item(s) (0.01 s)
- `9.50 s` ⬅️ DDC called sample(loader, 0) → input (854, 480, 3) float32 in [0, 1]; GT (854, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `rectangle` ×20, `irregular` ×19
- `9.51 s` 🔎 source 854×480, bars every 6/10 px: delivered 854×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `9.53 s` ⬅️ DDC called sample(loader, 0) → input (854, 480, 3) float32 in [0, 1]; GT (854, 480, 3) float32 in [0, 1] (0.02 s)
  - operations recorded: `irregular` ×20, `rectangle` ×20
- `9.54 s` ⬅️ DDC called sample(loader, 1) → input (854, 480, 3) float32 in [0, 1]; GT (854, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `rectangle` ×21, `irregular` ×20
- `9.55 s` ⬅️ DDC called sample(loader, 2) → input (854, 480, 3) float32 in [0, 1]; GT (854, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×21, `rectangle` ×21
- `9.57 s` ⬅️ DDC called sample(loader, 3) → input (854, 480, 3) float32 in [0, 1]; GT (854, 480, 3) float32 in [0, 1] (0.02 s)
  - operations recorded: `irregular` ×22, `rectangle` ×21
- `9.58 s` ⬅️ DDC called sample(loader, 4) → input (854, 480, 3) float32 in [0, 1]; GT (854, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `irregular` ×22, `rectangle` ×22
- `9.59 s` ⬅️ DDC called sample(loader, 5) → input (854, 480, 3) float32 in [0, 1]; GT (854, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `rectangle` ×23, `irregular` ×22
- `9.61 s` ⬅️ DDC called sample(loader, 6) → input (854, 480, 3) float32 in [0, 1]; GT (854, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `rectangle` ×24, `irregular` ×22
- `9.62 s` ⬅️ DDC called sample(loader, 7) → input (854, 480, 3) float32 in [0, 1]; GT (854, 480, 3) float32 in [0, 1] (0.01 s)
  - operations recorded: `rectangle` ×24, `irregular` ×23
- `11.76 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `11.76 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `11.76 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmphuigg8ty/w/GT/clip_000`
- `11.76 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmphuigg8ty/w/LQ/clip_000`
- `11.77 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 128 item(s) (0.00 s)
- `11.77 s` ⬅️ DDC called sample(loader, 0) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×25, `irregular` ×23
- `11.77 s` 🔎 draw 1: DDC read the frame numbers [127] in the delivered frames
- `11.77 s` ⬅️ DDC called sample(loader, 1) → input (64, 64, 3) float32 in [0, 0.4941]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×25, `irregular` ×24
- `11.77 s` 🔎 draw 2: DDC read the frame numbers [126] in the delivered frames
- `11.77 s` ⬅️ DDC called sample(loader, 2) → input (64, 64, 3) float32 in [0, 0]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `irregular` ×25, `rectangle` ×25
- `11.77 s` 🔎 draw 3: DDC read the frame numbers [125] in the delivered frames
- `11.77 s` ⬅️ DDC called sample(loader, 3) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×26, `irregular` ×25
- `11.77 s` 🔎 draw 4: DDC read the frame numbers [124] in the delivered frames
- `11.77 s` ⬅️ DDC called sample(loader, 4) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×27, `irregular` ×25
- `11.77 s` 🔎 draw 5: DDC read the frame numbers [123] in the delivered frames
- `11.77 s` ⬅️ DDC called sample(loader, 5) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×28, `irregular` ×25
- `11.77 s` 🔎 draw 6: DDC read the frame numbers [122] in the delivered frames
- `11.77 s` ⬅️ DDC called sample(loader, 6) → input (64, 64, 3) float32 in [0, 0]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×28, `irregular` ×26
- `11.77 s` 🔎 draw 7: DDC read the frame numbers [121] in the delivered frames
- `11.77 s` ⬅️ DDC called sample(loader, 7) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×29, `irregular` ×26
- `11.77 s` 🔎 draw 8: DDC read the frame numbers [120] in the delivered frames
- `11.77 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `11.77 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `11.78 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmphuigg8ty/i/GT/clip_000`
- `11.79 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmphuigg8ty/i/LQ/clip_000`
- `11.79 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → InpaintingTrainDataset with 128 item(s) (0.00 s)
- `11.79 s` ⬅️ DDC called sample(loader, 0) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×30, `irregular` ×26
- `11.79 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.79 s` ⬅️ DDC called sample(loader, 1) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×31, `irregular` ×26
- `11.79 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.79 s` ⬅️ DDC called sample(loader, 2) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×32, `irregular` ×26
- `11.79 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.80 s` ⬅️ DDC called sample(loader, 3) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×33, `irregular` ×26
- `11.80 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.80 s` ⬅️ DDC called sample(loader, 4) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×33, `irregular` ×27
- `11.80 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.80 s` ⬅️ DDC called sample(loader, 5) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×33, `irregular` ×28
- `11.80 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.80 s` ⬅️ DDC called sample(loader, 6) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×34, `irregular` ×28
- `11.80 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.80 s` ⬅️ DDC called sample(loader, 7) → input (128, 128, 3) float32 in [0, 0.502]; GT (128, 128, 3) float32 in [0.502, 0.502] (0.00 s)
  - operations recorded: `rectangle` ×35, `irregular` ×28
- `11.80 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.80 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `11.80 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmphuigg8ty/r/GT/clip_000`
- `11.80 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmphuigg8ty/r/LQ/clip_000`
- `11.80 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `11.81 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 128 item(s) (0.00 s)
- `11.81 s` ⬅️ DDC called sample(loader, 0) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×36, `irregular` ×28
- `11.81 s` ⬅️ DDC called sample(loader, 1) → input (64, 64, 3) float32 in [0, 0.4941]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×36, `irregular` ×29
- `11.81 s` ⬅️ DDC called sample(loader, 2) → input (64, 64, 3) float32 in [0, 0]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×36, `irregular` ×30
- `11.81 s` ⬅️ DDC called sample(loader, 3) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×37, `irregular` ×30
- `11.81 s` ⬅️ DDC called sample(loader, 4) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×38, `irregular` ×30
- `11.81 s` ⬅️ DDC called sample(loader, 5) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×39, `irregular` ×30
- `11.81 s` ⬅️ DDC called sample(loader, 6) → input (64, 64, 3) float32 in [0, 0]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×39, `irregular` ×31
- `11.81 s` ⬅️ DDC called sample(loader, 7) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×40, `irregular` ×31
- `11.81 s` 🔎 run 1: fingerprint of the 8 items delivered: 602fa49f35abdbd8
- `11.81 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `11.81 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → InpaintingTrainDataset with 128 item(s) (0.00 s)
- `11.81 s` ⬅️ DDC called sample(loader, 0) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×41, `irregular` ×31
- `11.81 s` ⬅️ DDC called sample(loader, 1) → input (64, 64, 3) float32 in [0, 0.4941]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×41, `irregular` ×32
- `11.81 s` ⬅️ DDC called sample(loader, 2) → input (64, 64, 3) float32 in [0, 0]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×41, `irregular` ×33
- `11.81 s` ⬅️ DDC called sample(loader, 3) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×42, `irregular` ×33
- `11.81 s` ⬅️ DDC called sample(loader, 4) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×43, `irregular` ×33
- `11.81 s` ⬅️ DDC called sample(loader, 5) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×44, `irregular` ×33
- `11.81 s` ⬅️ DDC called sample(loader, 6) → input (64, 64, 3) float32 in [0, 0]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×44, `irregular` ×34
- `11.81 s` ⬅️ DDC called sample(loader, 7) → input (64, 64, 3) float32 in [0, 1]; GT (64, 64, 3) float32 in [0, 1] (0.00 s)
  - operations recorded: `rectangle` ×45, `irregular` ×34
- `11.81 s` 🔎 run 2: fingerprint of the 8 items delivered: 602fa49f35abdbd8
- `11.81 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-7"></a>
## 7. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. patch = 256 (from studies/loaders/lama/contract.yml).

- `11.83 s` ❌ FAIL · requirement:patch: patch: declared 256 (studies/loaders/lama/contract.yml); stored stream fixture delivered [512, 512]; stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [854, 480] delivered [854, 480]

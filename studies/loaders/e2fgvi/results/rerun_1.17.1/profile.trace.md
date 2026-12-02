# What DDC did, step by step: e2fgvi.TrainDataset

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_e2fgvi.py:E2fgviAdapter --adapter-args '{"root": "/home/laura/02ImproveData/zE2FGVI"}' --out studies/loaders/e2fgvi/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 6 steps in 13.4 s: DDC wrote 32 fixture(s), called your loader's `build` 17 time(s) and `sample` 96 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 3 | [Profile · content scale](#step-3) | 22 | 11 | 51 |  |
| 4 | [Profile · frame window](#step-4) | 2 | 1 | 8 |  |
| 5 | [Profile · input source](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · same items twice](#step-6) | 2 | 2 | 16 |  |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.08 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.45 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpwl7zrgre/s/GT/clip_000`
- `1.82 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpwl7zrgre/s/LQ/clip_000`
- `1.84 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.02 s)
- `1.98 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.14 s)
  - frames the loader says it selected: `[38, 39, 40, 41, 42, 50, 66, 79]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `1.98 s` 🔎 input: one frame [240, 432, 3], 8 frame(s), values from -1.0 to 1.0, 3 channel(s)
- `1.98 s` 🔎 GT: one frame [240, 432, 3], 8 frame(s), values from -1.0 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `1.98 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.99 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpwl7zrgre/o/GT/clip_000`
- `2.00 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpwl7zrgre/o/LQ/clip_000`
- `2.00 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `2.06 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.06 s)
  - frames the loader says it selected: `[38, 39, 40, 41, 42, 50, 66, 79]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.06 s` 🔎 draw 1: operations in this order: mask → hflip
- `2.11 s` ⬅️ DDC called sample(loader, 1) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.05 s)
  - frames the loader says it selected: `[32, 33, 34, 35, 36, 73, 82, 95]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.11 s` 🔎 draw 2: operations in this order: mask → hflip
- `2.14 s` ⬅️ DDC called sample(loader, 2) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.03 s)
  - frames the loader says it selected: `[45, 46, 47, 48, 49, 40, 60, 83]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.14 s` 🔎 draw 3: operations in this order: mask → hflip
- `2.19 s` ⬅️ DDC called sample(loader, 3) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.05 s)
  - frames the loader says it selected: `[70, 71, 72, 73, 74, 1, 11, 97]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.19 s` 🔎 draw 4: operations in this order: mask → hflip
- `2.25 s` ⬅️ DDC called sample(loader, 4) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.06 s)
  - frames the loader says it selected: `[8, 9, 10, 11, 12, 29, 33, 77]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.25 s` 🔎 draw 5: operations in this order: mask → hflip
- `2.28 s` ⬅️ DDC called sample(loader, 5) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.03 s)
  - frames the loader says it selected: `[62, 63, 64, 65, 66, 13, 38, 75]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.29 s` 🔎 draw 6: operations in this order: mask → hflip
- `2.33 s` ⬅️ DDC called sample(loader, 6) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.05 s)
  - frames the loader says it selected: `[36, 37, 38, 39, 40, 11, 61, 81]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.33 s` 🔎 draw 7: operations in this order: mask → hflip
- `2.37 s` ⬅️ DDC called sample(loader, 7) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.04 s)
  - frames the loader says it selected: `[84, 85, 86, 87, 88, 8, 33, 60]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.37 s` 🔎 draw 8: operations in this order: mask → hflip
- `2.43 s` ⬅️ DDC called sample(loader, 8) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.06 s)
  - frames the loader says it selected: `[90, 91, 92, 93, 94, 35, 66, 67]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.43 s` 🔎 draw 9: operations in this order: mask → hflip
- `2.46 s` ⬅️ DDC called sample(loader, 9) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.03 s)
  - frames the loader says it selected: `[89, 90, 91, 92, 93, 10, 41, 45]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.46 s` 🔎 draw 10: operations in this order: mask → hflip
- `2.51 s` ⬅️ DDC called sample(loader, 10) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.05 s)
  - frames the loader says it selected: `[90, 91, 92, 93, 94, 21, 28, 47]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.51 s` 🔎 draw 11: operations in this order: mask → hflip
- `2.54 s` ⬅️ DDC called sample(loader, 11) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.03 s)
  - frames the loader says it selected: `[81, 82, 83, 84, 85, 68, 77, 92]`
  - operations recorded: `mask` ×1, `hflip` ×1
- `2.54 s` 🔎 draw 12: operations in this order: mask → hflip
- `2.54 s` 📝 profile, operators: every draw realised the same order

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.54 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.96 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpwl7zrgre/c/w169_6/GT/clip_000`
- `3.37 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpwl7zrgre/c/w169_6/LQ/clip_000`
- `3.39 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `3.49 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[38, 39, 40, 41, 42, 50, 66, 79]`
  - operations recorded: `mask` ×2, `hflip` ×2
- `3.79 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpwl7zrgre/c/w169_12/GT/clip_000`
- `4.09 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpwl7zrgre/c/w169_12/LQ/clip_000`
- `4.11 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `4.19 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[32, 33, 34, 35, 36, 73, 82, 95]`
  - operations recorded: `mask` ×3, `hflip` ×3
- `4.19 s` 🔎 source 480×854, bars every 12/20 px: delivered 240×432, periods measured 6.1/10.0 px → scale across ×0.51, down ×0.50
- `4.28 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[45, 46, 47, 48, 49, 40, 60, 83]`
  - operations recorded: `mask` ×4, `hflip` ×4
- `4.38 s` ⬅️ DDC called sample(loader, 1) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[70, 71, 72, 73, 74, 1, 11, 97]`
  - operations recorded: `mask` ×5, `hflip` ×5
- `4.47 s` ⬅️ DDC called sample(loader, 2) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[8, 9, 10, 11, 12, 29, 33, 77]`
  - operations recorded: `mask` ×6, `hflip` ×6
- `4.55 s` ⬅️ DDC called sample(loader, 3) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[62, 63, 64, 65, 66, 13, 38, 75]`
  - operations recorded: `mask` ×7, `hflip` ×7
- `4.63 s` ⬅️ DDC called sample(loader, 4) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[36, 37, 38, 39, 40, 11, 61, 81]`
  - operations recorded: `mask` ×8, `hflip` ×8
- `4.72 s` ⬅️ DDC called sample(loader, 5) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[84, 85, 86, 87, 88, 8, 33, 60]`
  - operations recorded: `mask` ×9, `hflip` ×9
- `4.80 s` ⬅️ DDC called sample(loader, 6) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[90, 91, 92, 93, 94, 35, 66, 67]`
  - operations recorded: `mask` ×10, `hflip` ×10
- `4.89 s` ⬅️ DDC called sample(loader, 7) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[89, 90, 91, 92, 93, 10, 41, 45]`
  - operations recorded: `mask` ×11, `hflip` ×11
- `5.19 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpwl7zrgre/c/w43_6/GT/clip_000`
- `5.49 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpwl7zrgre/c/w43_6/LQ/clip_000`
- `5.50 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `5.58 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[90, 91, 92, 93, 94, 21, 28, 47]`
  - operations recorded: `mask` ×12, `hflip` ×12
- `5.79 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpwl7zrgre/c/w43_12/GT/clip_000`
- `5.99 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpwl7zrgre/c/w43_12/LQ/clip_000`
- `6.00 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `6.08 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[81, 82, 83, 84, 85, 68, 77, 92]`
  - operations recorded: `mask` ×13, `hflip` ×13
- `6.09 s` 🔎 source 480×640, bars every 12/20 px: delivered 240×432, periods measured 8.1/10.0 px → scale across ×0.68, down ×0.50
- `6.15 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[14, 15, 16, 17, 18, 2, 4, 82]`
  - operations recorded: `mask` ×14, `hflip` ×14
- `6.21 s` ⬅️ DDC called sample(loader, 1) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[79, 80, 81, 82, 83, 8, 12, 33]`
  - operations recorded: `mask` ×15, `hflip` ×15
- `6.27 s` ⬅️ DDC called sample(loader, 2) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[76, 77, 78, 79, 80, 12, 50, 94]`
  - operations recorded: `mask` ×16, `hflip` ×16
- `6.34 s` ⬅️ DDC called sample(loader, 3) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[86, 87, 88, 89, 90, 20, 43, 67]`
  - operations recorded: `mask` ×17, `hflip` ×17
- `6.40 s` ⬅️ DDC called sample(loader, 4) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[72, 73, 74, 75, 76, 39, 65, 88]`
  - operations recorded: `mask` ×18, `hflip` ×18
- `6.46 s` ⬅️ DDC called sample(loader, 5) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[42, 43, 44, 45, 46, 5, 74, 99]`
  - operations recorded: `mask` ×19, `hflip` ×19
- `6.54 s` ⬅️ DDC called sample(loader, 6) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[81, 82, 83, 84, 85, 16, 79, 96]`
  - operations recorded: `mask` ×20, `hflip` ×20
- `6.61 s` ⬅️ DDC called sample(loader, 7) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[28, 29, 30, 31, 32, 53, 62, 86]`
  - operations recorded: `mask` ×21, `hflip` ×21
- `6.84 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpwl7zrgre/c/w11_6/GT/clip_000`
- `7.08 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpwl7zrgre/c/w11_6/LQ/clip_000`
- `7.09 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `7.15 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[21, 22, 23, 24, 25, 8, 38, 62]`
  - operations recorded: `mask` ×22, `hflip` ×22
- `7.30 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpwl7zrgre/c/w11_12/GT/clip_000`
- `7.46 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpwl7zrgre/c/w11_12/LQ/clip_000`
- `7.46 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `7.53 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[39, 40, 41, 42, 43, 6, 58, 64]`
  - operations recorded: `mask` ×23, `hflip` ×23
- `7.53 s` 🔎 source 480×480, bars every 12/20 px: delivered 240×432, periods measured 10.8/10.0 px → scale across ×0.90, down ×0.50
- `7.59 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[27, 28, 29, 30, 31, 0, 1, 96]`
  - operations recorded: `mask` ×24, `hflip` ×24
- `7.65 s` ⬅️ DDC called sample(loader, 1) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[35, 36, 37, 38, 39, 12, 23, 93]`
  - operations recorded: `mask` ×25, `hflip` ×25
- `7.70 s` ⬅️ DDC called sample(loader, 2) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.05 s)
  - frames the loader says it selected: `[17, 18, 19, 20, 21, 71, 87, 88]`
  - operations recorded: `mask` ×26, `hflip` ×26
- `7.76 s` ⬅️ DDC called sample(loader, 3) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[71, 72, 73, 74, 75, 40, 46, 77]`
  - operations recorded: `mask` ×27, `hflip` ×27
- `7.82 s` ⬅️ DDC called sample(loader, 4) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[68, 69, 70, 71, 72, 22, 26, 48]`
  - operations recorded: `mask` ×28, `hflip` ×28
- `7.87 s` ⬅️ DDC called sample(loader, 5) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[91, 92, 93, 94, 95, 11, 43, 79]`
  - operations recorded: `mask` ×29, `hflip` ×29
- `7.93 s` ⬅️ DDC called sample(loader, 6) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[70, 71, 72, 73, 74, 14, 16, 37]`
  - operations recorded: `mask` ×30, `hflip` ×30
- `7.99 s` ⬅️ DDC called sample(loader, 7) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[42, 43, 44, 45, 46, 13, 38, 58]`
  - operations recorded: `mask` ×31, `hflip` ×31
- `8.31 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpwl7zrgre/c/w34_6/GT/clip_000`
- `8.64 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpwl7zrgre/c/w34_6/LQ/clip_000`
- `8.65 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `8.72 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[63, 64, 65, 66, 67, 4, 38, 54]`
  - operations recorded: `mask` ×32, `hflip` ×32
- `8.92 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpwl7zrgre/c/w34_12/GT/clip_000`
- `9.14 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpwl7zrgre/c/w34_12/LQ/clip_000`
- `9.15 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `9.22 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[10, 11, 12, 13, 14, 7, 30, 33]`
  - operations recorded: `mask` ×33, `hflip` ×33
- `9.22 s` 🔎 source 640×480, bars every 12/20 px: delivered 240×432, periods measured 10.8/7.5 px → scale across ×0.90, down ×0.37
- `9.27 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[74, 75, 76, 77, 78, 27, 91, 96]`
  - operations recorded: `mask` ×34, `hflip` ×34
- `9.35 s` ⬅️ DDC called sample(loader, 1) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[14, 15, 16, 17, 18, 3, 8, 94]`
  - operations recorded: `mask` ×35, `hflip` ×35
- `9.45 s` ⬅️ DDC called sample(loader, 2) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[5, 6, 7, 8, 9, 23, 32, 84]`
  - operations recorded: `mask` ×36, `hflip` ×36
- `9.51 s` ⬅️ DDC called sample(loader, 3) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[62, 63, 64, 65, 66, 18, 51, 77]`
  - operations recorded: `mask` ×37, `hflip` ×37
- `9.57 s` ⬅️ DDC called sample(loader, 4) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[63, 64, 65, 66, 67, 25, 86, 90]`
  - operations recorded: `mask` ×38, `hflip` ×38
- `9.66 s` ⬅️ DDC called sample(loader, 5) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[18, 19, 20, 21, 22, 24, 37, 82]`
  - operations recorded: `mask` ×39, `hflip` ×39
- `9.72 s` ⬅️ DDC called sample(loader, 6) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[66, 67, 68, 69, 70, 5, 8, 28]`
  - operations recorded: `mask` ×40, `hflip` ×40
- `9.78 s` ⬅️ DDC called sample(loader, 7) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[58, 59, 60, 61, 62, 47, 48, 69]`
  - operations recorded: `mask` ×41, `hflip` ×41
- `10.19 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpwl7zrgre/c/w916_6/GT/clip_000`
- `10.61 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpwl7zrgre/c/w916_6/LQ/clip_000`
- `10.62 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.02 s)
- `10.73 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[9, 10, 11, 12, 13, 31, 42, 59]`
  - operations recorded: `mask` ×42, `hflip` ×42
- `11.00 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpwl7zrgre/c/w916_12/GT/clip_000`
- `11.27 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpwl7zrgre/c/w916_12/LQ/clip_000`
- `11.28 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `11.36 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[2, 3, 4, 5, 6, 0, 89, 99]`
  - operations recorded: `mask` ×43, `hflip` ×43
- `11.57 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpwl7zrgre/c/w916_24/GT/clip_000`
- `11.79 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpwl7zrgre/c/w916_24/LQ/clip_000`
- `11.79 s` ➡️ DDC called build(gt_root=…/w916_24/GT, lq_root=…/w916_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `11.86 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.06 s)
  - frames the loader says it selected: `[38, 39, 40, 41, 42, 7, 54, 57]`
  - operations recorded: `mask` ×44, `hflip` ×44
- `11.86 s` 🔎 source 854×480, bars every 24/40 px: delivered 240×432, periods measured 21.6/11.4 px → scale across ×0.90, down ×0.28
- `11.93 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[61, 62, 63, 64, 65, 18, 53, 67]`
  - operations recorded: `mask` ×45, `hflip` ×45
- `12.03 s` ⬅️ DDC called sample(loader, 1) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[78, 79, 80, 81, 82, 49, 58, 59]`
  - operations recorded: `mask` ×46, `hflip` ×46
- `12.12 s` ⬅️ DDC called sample(loader, 2) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[13, 14, 15, 16, 17, 75, 88, 94]`
  - operations recorded: `mask` ×47, `hflip` ×47
- `12.19 s` ⬅️ DDC called sample(loader, 3) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[80, 81, 82, 83, 84, 15, 43, 88]`
  - operations recorded: `mask` ×48, `hflip` ×48
- `12.26 s` ⬅️ DDC called sample(loader, 4) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[87, 88, 89, 90, 91, 15, 24, 66]`
  - operations recorded: `mask` ×49, `hflip` ×49
- `12.33 s` ⬅️ DDC called sample(loader, 5) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[9, 10, 11, 12, 13, 5, 37, 67]`
  - operations recorded: `mask` ×50, `hflip` ×50
- `12.40 s` ⬅️ DDC called sample(loader, 6) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57, 14, 39, 69]`
  - operations recorded: `mask` ×51, `hflip` ×51
- `12.47 s` ⬅️ DDC called sample(loader, 7) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.07 s)
  - frames the loader says it selected: `[19, 20, 21, 22, 23, 3, 62, 98]`
  - operations recorded: `mask` ×52, `hflip` ×52
- `12.63 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `12.63 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `12.64 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwl7zrgre/w/GT/clip_000`
- `12.64 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwl7zrgre/w/LQ/clip_000`
- `12.64 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `12.68 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[100, 101, 102, 103, 104, 38, 61, 111]`
  - operations recorded: `mask` ×53, `hflip` ×53
- `12.72 s` 🔎 draw 1: DDC read the frame numbers [100, 101, 102, 103, 104, 38, 61, 111] in the delivered frames
- `12.76 s` ⬅️ DDC called sample(loader, 1) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[102, 103, 104, 105, 106, 32, 68, 121]`
  - operations recorded: `mask` ×54, `hflip` ×54
- `12.80 s` 🔎 draw 2: DDC read the frame numbers [102, 103, 104, 105, 106, 32, 68, 121] in the delivered frames
- `12.83 s` ⬅️ DDC called sample(loader, 2) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[87, 88, 89, 90, 91, 42, 60, 71]`
  - operations recorded: `mask` ×55, `hflip` ×55
- `12.87 s` 🔎 draw 3: DDC read the frame numbers [87, 88, 89, 90, 91, 42, 60, 71] in the delivered frames
- `12.90 s` ⬅️ DDC called sample(loader, 3) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[61, 62, 63, 64, 65, 56, 71, 115]`
  - operations recorded: `mask` ×56, `hflip` ×56
- `12.94 s` 🔎 draw 4: DDC read the frame numbers [61, 62, 63, 64, 65, 56, 71, 115] in the delivered frames
- `12.97 s` ⬅️ DDC called sample(loader, 4) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[63, 64, 65, 66, 67, 42, 110, 116]`
  - operations recorded: `mask` ×57, `hflip` ×57
- `13.01 s` 🔎 draw 5: DDC read the frame numbers [63, 64, 65, 66, 67, 42, 110, 116] in the delivered frames
- `13.04 s` ⬅️ DDC called sample(loader, 5) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[18, 19, 20, 21, 22, 62, 74, 107]`
  - operations recorded: `mask` ×58, `hflip` ×58
- `13.08 s` 🔎 draw 6: DDC read the frame numbers [18, 19, 20, 21, 22, 62, 74, 107] in the delivered frames
- `13.12 s` ⬅️ DDC called sample(loader, 6) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[15, 16, 17, 18, 19, 47, 75, 109]`
  - operations recorded: `mask` ×59, `hflip` ×59
- `13.16 s` 🔎 draw 7: DDC read the frame numbers [15, 16, 17, 18, 19, 47, 75, 109] in the delivered frames
- `13.19 s` ⬅️ DDC called sample(loader, 7) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[49, 50, 51, 52, 53, 30, 40, 78]`
  - operations recorded: `mask` ×60, `hflip` ×60
- `13.23 s` 🔎 draw 8: DDC read the frame numbers [49, 50, 51, 52, 53, 30, 40, 78] in the delivered frames
- `13.23 s` 📝 profile, window: 8 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `13.23 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.23 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpwl7zrgre/i/GT/clip_000`
- `13.25 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpwl7zrgre/i/LQ/clip_000`
- `13.25 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `13.29 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.04 s)
  - frames the loader says it selected: `[100, 101, 102, 103, 104, 38, 61, 111]`
  - operations recorded: `mask` ×61, `hflip` ×61
- `13.29 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.34 s` ⬅️ DDC called sample(loader, 1) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.04 s)
  - frames the loader says it selected: `[102, 103, 104, 105, 106, 32, 68, 121]`
  - operations recorded: `mask` ×62, `hflip` ×62
- `13.35 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.38 s` ⬅️ DDC called sample(loader, 2) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.04 s)
  - frames the loader says it selected: `[87, 88, 89, 90, 91, 42, 60, 71]`
  - operations recorded: `mask` ×63, `hflip` ×63
- `13.39 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.43 s` ⬅️ DDC called sample(loader, 3) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.04 s)
  - frames the loader says it selected: `[61, 62, 63, 64, 65, 56, 71, 115]`
  - operations recorded: `mask` ×64, `hflip` ×64
- `13.44 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.48 s` ⬅️ DDC called sample(loader, 4) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.04 s)
  - frames the loader says it selected: `[63, 64, 65, 66, 67, 42, 110, 116]`
  - operations recorded: `mask` ×65, `hflip` ×65
- `13.49 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.53 s` ⬅️ DDC called sample(loader, 5) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.04 s)
  - frames the loader says it selected: `[18, 19, 20, 21, 22, 62, 74, 107]`
  - operations recorded: `mask` ×66, `hflip` ×66
- `13.54 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.58 s` ⬅️ DDC called sample(loader, 6) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.04 s)
  - frames the loader says it selected: `[15, 16, 17, 18, 19, 47, 75, 109]`
  - operations recorded: `mask` ×67, `hflip` ×67
- `13.59 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.62 s` ⬅️ DDC called sample(loader, 7) → input (8, 240, 432, 3) float64 in [0, 0.0039]; GT (8, 240, 432, 3) float64 in [0.0039, 0.0039] (0.03 s)
  - frames the loader says it selected: `[49, 50, 51, 52, 53, 30, 40, 78]`
  - operations recorded: `mask` ×68, `hflip` ×68
- `13.62 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `13.62 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `13.63 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwl7zrgre/r/GT/clip_000`
- `13.63 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwl7zrgre/r/LQ/clip_000`
- `13.63 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.63 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `13.67 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[100, 101, 102, 103, 104, 38, 61, 111]`
  - operations recorded: `mask` ×69, `hflip` ×69
- `13.72 s` ⬅️ DDC called sample(loader, 1) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[102, 103, 104, 105, 106, 32, 68, 121]`
  - operations recorded: `mask` ×70, `hflip` ×70
- `13.77 s` ⬅️ DDC called sample(loader, 2) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[87, 88, 89, 90, 91, 42, 60, 71]`
  - operations recorded: `mask` ×71, `hflip` ×71
- `13.81 s` ⬅️ DDC called sample(loader, 3) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[61, 62, 63, 64, 65, 56, 71, 115]`
  - operations recorded: `mask` ×72, `hflip` ×72
- `13.86 s` ⬅️ DDC called sample(loader, 4) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[63, 64, 65, 66, 67, 42, 110, 116]`
  - operations recorded: `mask` ×73, `hflip` ×73
- `13.90 s` ⬅️ DDC called sample(loader, 5) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[18, 19, 20, 21, 22, 62, 74, 107]`
  - operations recorded: `mask` ×74, `hflip` ×74
- `13.96 s` ⬅️ DDC called sample(loader, 6) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[15, 16, 17, 18, 19, 47, 75, 109]`
  - operations recorded: `mask` ×75, `hflip` ×75
- `14.01 s` ⬅️ DDC called sample(loader, 7) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[49, 50, 51, 52, 53, 30, 40, 78]`
  - operations recorded: `mask` ×76, `hflip` ×76
- `14.03 s` 🔎 run 1: fingerprint of the 8 items delivered: 493b848836dc0f9f
- `14.03 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.03 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `14.07 s` ⬅️ DDC called sample(loader, 0) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[100, 101, 102, 103, 104, 38, 61, 111]`
  - operations recorded: `mask` ×77, `hflip` ×77
- `14.12 s` ⬅️ DDC called sample(loader, 1) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[102, 103, 104, 105, 106, 32, 68, 121]`
  - operations recorded: `mask` ×78, `hflip` ×78
- `14.17 s` ⬅️ DDC called sample(loader, 2) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[87, 88, 89, 90, 91, 42, 60, 71]`
  - operations recorded: `mask` ×79, `hflip` ×79
- `14.22 s` ⬅️ DDC called sample(loader, 3) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[61, 62, 63, 64, 65, 56, 71, 115]`
  - operations recorded: `mask` ×80, `hflip` ×80
- `14.27 s` ⬅️ DDC called sample(loader, 4) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[63, 64, 65, 66, 67, 42, 110, 116]`
  - operations recorded: `mask` ×81, `hflip` ×81
- `14.31 s` ⬅️ DDC called sample(loader, 5) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[18, 19, 20, 21, 22, 62, 74, 107]`
  - operations recorded: `mask` ×82, `hflip` ×82
- `14.37 s` ⬅️ DDC called sample(loader, 6) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[15, 16, 17, 18, 19, 47, 75, 109]`
  - operations recorded: `mask` ×83, `hflip` ×83
- `14.42 s` ⬅️ DDC called sample(loader, 7) → input (8, 240, 432, 3) float64 in [-1, 1]; GT (8, 240, 432, 3) float64 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[49, 50, 51, 52, 53, 30, 40, 78]`
  - operations recorded: `mask` ×84, `hflip` ×84
- `14.43 s` 🔎 run 2: fingerprint of the 8 items delivered: 493b848836dc0f9f
- `14.43 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

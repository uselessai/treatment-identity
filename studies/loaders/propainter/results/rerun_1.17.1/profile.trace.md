# What DDC did, step by step: propainter.TrainDataset

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_propainter.py:ProPainterAdapter --adapter-args '{"root": "/home/laura/02ImproveData/zProPainter"}' --out studies/loaders/propainter/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 6 steps in 19.1 s: DDC wrote 32 fixture(s), called your loader's `build` 17 time(s) and `sample` 96 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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

- `1.21 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.57 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp7t6shg_i/s/GT/clip_000`
- `1.94 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp7t6shg_i/s/LQ/clip_000`
- `1.94 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `2.30 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.36 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `2.43 s` 🔎 input: one frame [240, 432, 3], 16 frame(s), values from -1.0 to 1.0, 3 channel(s)
- `2.52 s` 🔎 GT: one frame [240, 432, 3], 16 frame(s), values from -1.0 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.52 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.53 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp7t6shg_i/o/GT/clip_000`
- `2.54 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp7t6shg_i/o/LQ/clip_000`
- `2.54 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `2.82 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.28 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `2.82 s` 🔎 draw 1: operations in this order: mask → flip
- `3.12 s` ⬅️ DDC called sample(loader, 1) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.31 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `3.12 s` 🔎 draw 2: operations in this order: mask → flip
- `3.25 s` ⬅️ DDC called sample(loader, 2) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.12 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `3.25 s` 🔎 draw 3: operations in this order: mask → flip
- `3.32 s` ⬅️ DDC called sample(loader, 3) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.07 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `3.32 s` 🔎 draw 4: operations in this order: mask → flip
- `3.37 s` ⬅️ DDC called sample(loader, 4) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `3.37 s` 🔎 draw 5: operations in this order: mask → flip
- `3.43 s` ⬅️ DDC called sample(loader, 5) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.06 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `3.43 s` 🔎 draw 6: operations in this order: mask → flip
- `3.47 s` ⬅️ DDC called sample(loader, 6) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `3.47 s` 🔎 draw 7: operations in this order: mask → flip
- `3.66 s` ⬅️ DDC called sample(loader, 7) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.18 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `3.66 s` 🔎 draw 8: operations in this order: mask → flip
- `3.89 s` ⬅️ DDC called sample(loader, 8) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.23 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `3.89 s` 🔎 draw 9: operations in this order: mask → flip
- `4.05 s` ⬅️ DDC called sample(loader, 9) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.16 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `4.05 s` 🔎 draw 10: operations in this order: mask → flip
- `4.21 s` ⬅️ DDC called sample(loader, 10) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.16 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `4.21 s` 🔎 draw 11: operations in this order: mask → flip
- `4.26 s` ⬅️ DDC called sample(loader, 11) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.04 s)
  - operations recorded: `mask` ×1, `flip` ×1
- `4.26 s` 🔎 draw 12: operations in this order: mask → flip
- `4.26 s` 📝 profile, operators: every draw realised the same order

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `4.26 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.68 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp7t6shg_i/c/w169_6/GT/clip_000`
- `5.10 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp7t6shg_i/c/w169_6/LQ/clip_000`
- `5.11 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `5.22 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.11 s)
  - operations recorded: `mask` ×2, `flip` ×2
- `5.52 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp7t6shg_i/c/w169_12/GT/clip_000`
- `5.82 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp7t6shg_i/c/w169_12/LQ/clip_000`
- `5.82 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `5.91 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×3, `flip` ×3
- `5.91 s` 🔎 source 480×854, bars every 12/20 px: delivered 240×432, periods measured 6.1/10.0 px → scale across ×0.51, down ×0.50
- `6.00 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×4, `flip` ×4
- `6.09 s` ⬅️ DDC called sample(loader, 1) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×5, `flip` ×5
- `6.18 s` ⬅️ DDC called sample(loader, 2) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×6, `flip` ×6
- `6.27 s` ⬅️ DDC called sample(loader, 3) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.10 s)
  - operations recorded: `mask` ×7, `flip` ×7
- `6.53 s` ⬅️ DDC called sample(loader, 4) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.26 s)
  - operations recorded: `mask` ×8, `flip` ×8
- `6.63 s` ⬅️ DDC called sample(loader, 5) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.10 s)
  - operations recorded: `mask` ×9, `flip` ×9
- `6.73 s` ⬅️ DDC called sample(loader, 6) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×10, `flip` ×10
- `6.81 s` ⬅️ DDC called sample(loader, 7) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×11, `flip` ×11
- `7.11 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp7t6shg_i/c/w43_6/GT/clip_000`
- `7.41 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp7t6shg_i/c/w43_6/LQ/clip_000`
- `7.41 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `7.50 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×12, `flip` ×12
- `7.72 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp7t6shg_i/c/w43_12/GT/clip_000`
- `7.92 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp7t6shg_i/c/w43_12/LQ/clip_000`
- `7.92 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `7.99 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `mask` ×13, `flip` ×13
- `8.00 s` 🔎 source 480×640, bars every 12/20 px: delivered 240×432, periods measured 8.1/10.0 px → scale across ×0.68, down ×0.50
- `8.07 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×14, `flip` ×14
- `8.15 s` ⬅️ DDC called sample(loader, 1) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×15, `flip` ×15
- `8.23 s` ⬅️ DDC called sample(loader, 2) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×16, `flip` ×16
- `8.30 s` ⬅️ DDC called sample(loader, 3) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `mask` ×17, `flip` ×17
- `8.38 s` ⬅️ DDC called sample(loader, 4) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×18, `flip` ×18
- `8.46 s` ⬅️ DDC called sample(loader, 5) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×19, `flip` ×19
- `8.54 s` ⬅️ DDC called sample(loader, 6) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×20, `flip` ×20
- `8.63 s` ⬅️ DDC called sample(loader, 7) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×21, `flip` ×21
- `8.88 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp7t6shg_i/c/w11_6/GT/clip_000`
- `9.12 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp7t6shg_i/c/w11_6/LQ/clip_000`
- `9.12 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `9.43 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.30 s)
  - operations recorded: `mask` ×22, `flip` ×22
- `9.86 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp7t6shg_i/c/w11_12/GT/clip_000`
- `10.01 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp7t6shg_i/c/w11_12/LQ/clip_000`
- `10.01 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `10.23 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.22 s)
  - operations recorded: `mask` ×23, `flip` ×23
- `10.28 s` 🔎 source 480×480, bars every 12/20 px: delivered 240×432, periods measured 10.8/10.0 px → scale across ×0.90, down ×0.50
- `10.46 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.18 s)
  - operations recorded: `mask` ×24, `flip` ×24
- `10.77 s` ⬅️ DDC called sample(loader, 1) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.31 s)
  - operations recorded: `mask` ×25, `flip` ×25
- `10.97 s` ⬅️ DDC called sample(loader, 2) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.20 s)
  - operations recorded: `mask` ×26, `flip` ×26
- `11.20 s` ⬅️ DDC called sample(loader, 3) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.23 s)
  - operations recorded: `mask` ×27, `flip` ×27
- `11.39 s` ⬅️ DDC called sample(loader, 4) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.19 s)
  - operations recorded: `mask` ×28, `flip` ×28
- `11.58 s` ⬅️ DDC called sample(loader, 5) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.19 s)
  - operations recorded: `mask` ×29, `flip` ×29
- `11.78 s` ⬅️ DDC called sample(loader, 6) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.20 s)
  - operations recorded: `mask` ×30, `flip` ×30
- `11.88 s` ⬅️ DDC called sample(loader, 7) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.10 s)
  - operations recorded: `mask` ×31, `flip` ×31
- `12.20 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp7t6shg_i/c/w34_6/GT/clip_000`
- `12.51 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp7t6shg_i/c/w34_6/LQ/clip_000`
- `12.51 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `12.59 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×32, `flip` ×32
- `12.80 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp7t6shg_i/c/w34_12/GT/clip_000`
- `13.01 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp7t6shg_i/c/w34_12/LQ/clip_000`
- `13.01 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `13.08 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `mask` ×33, `flip` ×33
- `13.09 s` 🔎 source 640×480, bars every 12/20 px: delivered 240×432, periods measured 10.8/7.5 px → scale across ×0.90, down ×0.38
- `13.18 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×34, `flip` ×34
- `13.26 s` ⬅️ DDC called sample(loader, 1) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×35, `flip` ×35
- `13.35 s` ⬅️ DDC called sample(loader, 2) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.09 s)
  - operations recorded: `mask` ×36, `flip` ×36
- `13.42 s` ⬅️ DDC called sample(loader, 3) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `mask` ×37, `flip` ×37
- `13.50 s` ⬅️ DDC called sample(loader, 4) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×38, `flip` ×38
- `13.58 s` ⬅️ DDC called sample(loader, 5) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `mask` ×39, `flip` ×39
- `13.65 s` ⬅️ DDC called sample(loader, 6) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×40, `flip` ×40
- `13.73 s` ⬅️ DDC called sample(loader, 7) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `mask` ×41, `flip` ×41
- `14.15 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp7t6shg_i/c/w916_6/GT/clip_000`
- `14.58 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp7t6shg_i/c/w916_6/LQ/clip_000`
- `14.58 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `14.76 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.18 s)
  - operations recorded: `mask` ×42, `flip` ×42
- `15.17 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp7t6shg_i/c/w916_12/GT/clip_000`
- `15.45 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp7t6shg_i/c/w916_12/LQ/clip_000`
- `15.45 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `15.71 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.26 s)
  - operations recorded: `mask` ×43, `flip` ×43
- `15.93 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp7t6shg_i/c/w916_24/GT/clip_000`
- `16.14 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp7t6shg_i/c/w916_24/LQ/clip_000`
- `16.14 s` ➡️ DDC called build(gt_root=…/w916_24/GT, lq_root=…/w916_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `16.22 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×44, `flip` ×44
- `16.22 s` 🔎 source 854×480, bars every 24/40 px: delivered 240×432, periods measured 21.6/11.4 px → scale across ×0.90, down ×0.28
- `16.30 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×45, `flip` ×45
- `16.38 s` ⬅️ DDC called sample(loader, 1) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×46, `flip` ×46
- `16.46 s` ⬅️ DDC called sample(loader, 2) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×47, `flip` ×47
- `16.54 s` ⬅️ DDC called sample(loader, 3) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `mask` ×48, `flip` ×48
- `16.62 s` ⬅️ DDC called sample(loader, 4) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×49, `flip` ×49
- `16.69 s` ⬅️ DDC called sample(loader, 5) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `mask` ×50, `flip` ×50
- `16.77 s` ⬅️ DDC called sample(loader, 6) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.08 s)
  - operations recorded: `mask` ×51, `flip` ×51
- `16.84 s` ⬅️ DDC called sample(loader, 7) → input (16, 240, 432, 3) float32 in [-1, 1]; GT (16, 240, 432, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `mask` ×52, `flip` ×52
- `17.56 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `17.56 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `17.57 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp7t6shg_i/w/GT/clip_000`
- `17.57 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp7t6shg_i/w/LQ/clip_000`
- `17.57 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `17.63 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 0.9451]; GT (16, 240, 432, 3) float32 in [-1, 0.9451] (0.05 s)
  - operations recorded: `mask` ×53, `flip` ×53
- `17.71 s` 🔎 draw 1: DDC read the frame numbers [100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 38, 45, 61, 74, 116, 124] in the delivered frames
- `17.75 s` ⬅️ DDC called sample(loader, 1) → input (16, 240, 432, 3) float32 in [-1, 0.9451]; GT (16, 240, 432, 3) float32 in [-1, 0.9451] (0.04 s)
  - operations recorded: `mask` ×54, `flip` ×54
- `17.83 s` 🔎 draw 2: DDC read the frame numbers [112, 111, 110, 109, 108, 107, 106, 105, 104, 103, 12, 18, 39, 77, 93, 125] in the delivered frames
- `17.88 s` ⬅️ DDC called sample(loader, 2) → input (16, 240, 432, 3) float32 in [-1, 0.9451]; GT (16, 240, 432, 3) float32 in [-1, 0.9451] (0.05 s)
  - operations recorded: `mask` ×55, `flip` ×55
- `17.95 s` 🔎 draw 3: DDC read the frame numbers [81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 26, 56, 61, 70, 120, 126] in the delivered frames
- `17.99 s` ⬅️ DDC called sample(loader, 3) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.04 s)
  - operations recorded: `mask` ×56, `flip` ×56
- `18.06 s` 🔎 draw 4: DDC read the frame numbers [100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 0, 63, 78, 80, 85, 115] in the delivered frames
- `18.10 s` ⬅️ DDC called sample(loader, 4) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.04 s)
  - operations recorded: `mask` ×57, `flip` ×57
- `18.17 s` 🔎 draw 5: DDC read the frame numbers [18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 10, 11, 50, 67, 79, 112] in the delivered frames
- `18.21 s` ⬅️ DDC called sample(loader, 5) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.04 s)
  - operations recorded: `mask` ×58, `flip` ×58
- `18.29 s` 🔎 draw 6: DDC read the frame numbers [113, 112, 111, 110, 109, 108, 107, 106, 105, 104, 26, 69, 70, 75, 77, 102] in the delivered frames
- `18.34 s` ⬅️ DDC called sample(loader, 6) → input (16, 240, 432, 3) float32 in [-1, 0.9294]; GT (16, 240, 432, 3) float32 in [-1, 0.9294] (0.05 s)
  - operations recorded: `mask` ×59, `flip` ×59
- `18.42 s` 🔎 draw 7: DDC read the frame numbers [32, 31, 30, 29, 28, 27, 26, 25, 24, 23, 4, 8, 43, 70, 88, 94] in the delivered frames
- `18.47 s` ⬅️ DDC called sample(loader, 7) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.05 s)
  - operations recorded: `mask` ×60, `flip` ×60
- `18.56 s` 🔎 draw 8: DDC read the frame numbers [67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 27, 30, 35, 66, 113, 118] in the delivered frames
- `18.56 s` 📝 profile, window: 16 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `18.56 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `18.57 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp7t6shg_i/i/GT/clip_000`
- `18.58 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp7t6shg_i/i/LQ/clip_000`
- `18.58 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `18.63 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `mask` ×61, `flip` ×61
- `18.65 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.70 s` ⬅️ DDC called sample(loader, 1) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.04 s)
  - operations recorded: `mask` ×62, `flip` ×62
- `18.72 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.77 s` ⬅️ DDC called sample(loader, 2) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `mask` ×63, `flip` ×63
- `18.79 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.83 s` ⬅️ DDC called sample(loader, 3) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.04 s)
  - operations recorded: `mask` ×64, `flip` ×64
- `18.85 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.89 s` ⬅️ DDC called sample(loader, 4) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.04 s)
  - operations recorded: `mask` ×65, `flip` ×65
- `18.91 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.95 s` ⬅️ DDC called sample(loader, 5) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.04 s)
  - operations recorded: `mask` ×66, `flip` ×66
- `18.97 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `19.01 s` ⬅️ DDC called sample(loader, 6) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.05 s)
  - operations recorded: `mask` ×67, `flip` ×67
- `19.03 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `19.07 s` ⬅️ DDC called sample(loader, 7) → input (16, 240, 432, 3) float32 in [0, 0.0039]; GT (16, 240, 432, 3) float32 in [0.0039, 0.0039] (0.04 s)
  - operations recorded: `mask` ×68, `flip` ×68
- `19.09 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `19.09 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `19.10 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp7t6shg_i/r/GT/clip_000`
- `19.10 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp7t6shg_i/r/LQ/clip_000`
- `19.10 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `19.10 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `19.15 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 0.9451]; GT (16, 240, 432, 3) float32 in [-1, 0.9451] (0.05 s)
  - operations recorded: `mask` ×69, `flip` ×69
- `19.23 s` ⬅️ DDC called sample(loader, 1) → input (16, 240, 432, 3) float32 in [-1, 0.9451]; GT (16, 240, 432, 3) float32 in [-1, 0.9451] (0.05 s)
  - operations recorded: `mask` ×70, `flip` ×70
- `19.31 s` ⬅️ DDC called sample(loader, 2) → input (16, 240, 432, 3) float32 in [-1, 0.9451]; GT (16, 240, 432, 3) float32 in [-1, 0.9451] (0.05 s)
  - operations recorded: `mask` ×71, `flip` ×71
- `19.39 s` ⬅️ DDC called sample(loader, 3) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.05 s)
  - operations recorded: `mask` ×72, `flip` ×72
- `19.46 s` ⬅️ DDC called sample(loader, 4) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.05 s)
  - operations recorded: `mask` ×73, `flip` ×73
- `19.54 s` ⬅️ DDC called sample(loader, 5) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.05 s)
  - operations recorded: `mask` ×74, `flip` ×74
- `19.62 s` ⬅️ DDC called sample(loader, 6) → input (16, 240, 432, 3) float32 in [-1, 0.9294]; GT (16, 240, 432, 3) float32 in [-1, 0.9294] (0.05 s)
  - operations recorded: `mask` ×75, `flip` ×75
- `19.69 s` ⬅️ DDC called sample(loader, 7) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.04 s)
  - operations recorded: `mask` ×76, `flip` ×76
- `19.72 s` 🔎 run 1: fingerprint of the 8 items delivered: bfee5724b5f37933
- `19.72 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `19.72 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.00 s)
- `19.77 s` ⬅️ DDC called sample(loader, 0) → input (16, 240, 432, 3) float32 in [-1, 0.9451]; GT (16, 240, 432, 3) float32 in [-1, 0.9451] (0.05 s)
  - operations recorded: `mask` ×77, `flip` ×77
- `19.85 s` ⬅️ DDC called sample(loader, 1) → input (16, 240, 432, 3) float32 in [-1, 0.9451]; GT (16, 240, 432, 3) float32 in [-1, 0.9451] (0.05 s)
  - operations recorded: `mask` ×78, `flip` ×78
- `19.93 s` ⬅️ DDC called sample(loader, 2) → input (16, 240, 432, 3) float32 in [-1, 0.9451]; GT (16, 240, 432, 3) float32 in [-1, 0.9451] (0.05 s)
  - operations recorded: `mask` ×79, `flip` ×79
- `20.01 s` ⬅️ DDC called sample(loader, 3) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.05 s)
  - operations recorded: `mask` ×80, `flip` ×80
- `20.09 s` ⬅️ DDC called sample(loader, 4) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.05 s)
  - operations recorded: `mask` ×81, `flip` ×81
- `20.16 s` ⬅️ DDC called sample(loader, 5) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.04 s)
  - operations recorded: `mask` ×82, `flip` ×82
- `20.23 s` ⬅️ DDC called sample(loader, 6) → input (16, 240, 432, 3) float32 in [-1, 0.9294]; GT (16, 240, 432, 3) float32 in [-1, 0.9294] (0.05 s)
  - operations recorded: `mask` ×83, `flip` ×83
- `20.30 s` ⬅️ DDC called sample(loader, 7) → input (16, 240, 432, 3) float32 in [-1, 0.9373]; GT (16, 240, 432, 3) float32 in [-1, 0.9373] (0.04 s)
  - operations recorded: `mask` ×84, `flip` ×84
- `20.33 s` 🔎 run 2: fingerprint of the 8 items delivered: bfee5724b5f37933
- `20.33 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

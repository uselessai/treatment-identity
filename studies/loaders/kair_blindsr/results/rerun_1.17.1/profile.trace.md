# What DDC did, step by step: kair.DatasetBlindSR

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_kair_blindsr.py:KairBlindSRAdapter --adapter-args '{"kair_root": "/home/laura/02ImproveData/zKAIR"}' --out studies/loaders/kair_blindsr/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 7 steps in 6.9 s: DDC wrote 20 fixture(s), called your loader's `build` 11 time(s) and `sample` 90 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 1 | [Before the first step](#step-1) | 0 | 0 | 0 |  |
| 2 | [Profile · streams: what the model receives](#step-2) | 2 | 1 | 1 |  |
| 3 | [Profile · operations](#step-3) | 2 | 1 | 12 |  |
| 4 | [Profile · content scale](#step-4) | 10 | 5 | 45 |  |
| 5 | [Profile · frame window](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 8 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 2 | 16 |  |

<a id="step-1"></a>
## 1. Before the first step

- `4.45 s` 🔧 DDC wrapped utils.utils_blindsr.add_blur to note each call as 'blur'; the function still runs unchanged
- `4.45 s` 🔧 DDC wrapped utils.utils_blindsr.add_Gaussian_noise to note each call as 'gaussian_noise'; the function still runs unchanged
- `4.45 s` 🔧 DDC wrapped utils.utils_blindsr.add_JPEG_noise to note each call as 'jpeg'; the function still runs unchanged
- `4.45 s` 🔧 DDC wrapped utils.utils_blindsr.add_speckle_noise to note each call as 'speckle_noise'; the function still runs unchanged
- `4.45 s` 🔧 DDC wrapped utils.utils_blindsr.add_Poisson_noise to note each call as 'poisson_noise'; the function still runs unchanged
- `4.45 s` 🔧 DDC wrapped utils.utils_blindsr.add_resize to note each call as 'resize'; the function still runs unchanged

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `4.47 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.83 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpwuz3zabo/s/GT/clip_000`
- `5.20 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpwuz3zabo/s/LQ/clip_000`
- `5.20 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 100 item(s) (0.00 s)
- `5.22 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [35, 222]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `jpeg` ×2, `blur` ×2, `gaussian_noise` ×1
- `5.22 s` 🔎 input: one frame [72, 72, 3], 1 frame(s), values from 35.0 to 222.0, 3 channel(s)
- `5.22 s` 🔎 GT: one frame [288, 288, 3], 1 frame(s), values from 0.0 to 255.0, 3 channel(s)

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `5.22 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.23 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpwuz3zabo/o/GT/clip_000`
- `5.24 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpwuz3zabo/o/LQ/clip_000`
- `5.24 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 100 item(s) (0.00 s)
- `5.25 s` ⬅️ DDC called sample(loader, 0) → input (1, 32, 32, 3) float32 in [128, 128]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `jpeg` ×2, `blur` ×2, `gaussian_noise` ×1
- `5.25 s` 🔎 draw 1: operations in this order: gaussian_noise → jpeg → blur → blur → jpeg
- `5.25 s` ⬅️ DDC called sample(loader, 1) → input (1, 32, 32, 3) float32 in [121, 135]; GT (1, 128, 128, 3) float32 in [128, 128] (0.00 s)
  - operations recorded: `blur` ×2, `jpeg` ×2, `gaussian_noise` ×1
- `5.25 s` 🔎 draw 2: operations in this order: gaussian_noise → blur → blur → jpeg → jpeg
- `5.28 s` ⬅️ DDC called sample(loader, 2) → input (1, 32, 32, 3) float32 in [125, 131]; GT (1, 128, 128, 3) float32 in [128, 128] (0.03 s)
  - operations recorded: `blur` ×2, `jpeg` ×2, `gaussian_noise` ×1
- `5.28 s` 🔎 draw 3: operations in this order: gaussian_noise → blur → jpeg → blur → jpeg
- `5.29 s` ⬅️ DDC called sample(loader, 3) → input (1, 32, 32, 3) float32 in [128, 128]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `jpeg` ×2, `blur` ×2, `gaussian_noise` ×1
- `5.29 s` 🔎 draw 4: operations in this order: jpeg → blur → blur → gaussian_noise → jpeg
- `5.29 s` ⬅️ DDC called sample(loader, 4) → input (1, 32, 32, 3) float32 in [122, 140]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `blur` ×2, `jpeg` ×2, `gaussian_noise` ×1
- `5.29 s` 🔎 draw 5: operations in this order: blur → jpeg → gaussian_noise → blur → jpeg
- `5.30 s` ⬅️ DDC called sample(loader, 5) → input (1, 32, 32, 3) float32 in [123, 131]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `jpeg` ×2, `blur` ×2, `gaussian_noise` ×1
- `5.30 s` 🔎 draw 6: operations in this order: jpeg → gaussian_noise → blur → blur → jpeg
- `5.32 s` ⬅️ DDC called sample(loader, 6) → input (1, 32, 32, 3) float32 in [123, 133]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `blur` ×2, `jpeg` ×2, `gaussian_noise` ×1
- `5.32 s` 🔎 draw 7: operations in this order: blur → gaussian_noise → blur → jpeg → jpeg
- `5.34 s` ⬅️ DDC called sample(loader, 7) → input (1, 32, 32, 3) float32 in [77, 164]; GT (1, 128, 128, 3) float32 in [128, 128] (0.02 s)
  - operations recorded: `jpeg` ×2, `blur` ×2, `gaussian_noise` ×1
- `5.34 s` 🔎 draw 8: operations in this order: jpeg → blur → blur → gaussian_noise → jpeg
- `5.35 s` ⬅️ DDC called sample(loader, 8) → input (1, 32, 32, 3) float32 in [119, 138]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `jpeg` ×2, `blur` ×2, `gaussian_noise` ×1
- `5.35 s` 🔎 draw 9: operations in this order: jpeg → blur → gaussian_noise → blur → jpeg
- `5.36 s` ⬅️ DDC called sample(loader, 9) → input (1, 32, 32, 3) float32 in [122, 139]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `jpeg` ×2, `blur` ×2, `gaussian_noise` ×1
- `5.36 s` 🔎 draw 10: operations in this order: gaussian_noise → jpeg → blur → blur → jpeg
- `5.38 s` ⬅️ DDC called sample(loader, 10) → input (1, 32, 32, 3) float32 in [64, 185]; GT (1, 128, 128, 3) float32 in [128, 128] (0.02 s)
  - operations recorded: `blur` ×2, `jpeg` ×2, `gaussian_noise` ×1
- `5.38 s` 🔎 draw 11: operations in this order: blur → blur → gaussian_noise → jpeg → jpeg
- `5.40 s` ⬅️ DDC called sample(loader, 11) → input (1, 32, 32, 3) float32 in [101, 160]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `blur` ×2, `jpeg` ×2, `gaussian_noise` ×1
- `5.40 s` 🔎 draw 12: operations in this order: blur → blur → gaussian_noise → jpeg → jpeg
- `5.40 s` 📝 profile, operators: 9 distinct orders over 12 draws

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `5.40 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.82 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpwuz3zabo/c/w169_6/GT/clip_000`
- `6.25 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpwuz3zabo/c/w169_6/LQ/clip_000`
- `6.26 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 100 item(s) (0.00 s)
- `6.28 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [59, 165]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×4, `jpeg` ×4, `gaussian_noise` ×2
- `6.28 s` 🔎 source 480×854, bars every 6/10 px: delivered 288×288, periods measured 6.0/9.9 px → scale across ×1.00, down ×0.99
- `6.29 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [51, 181]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×6, `jpeg` ×6, `gaussian_noise` ×3
- `6.31 s` ⬅️ DDC called sample(loader, 1) → input (1, 72, 72, 3) float32 in [75, 131]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×8, `jpeg` ×8, `gaussian_noise` ×4
- `6.32 s` ⬅️ DDC called sample(loader, 2) → input (1, 72, 72, 3) float32 in [59, 133]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×10, `jpeg` ×10, `gaussian_noise` ×5
- `6.34 s` ⬅️ DDC called sample(loader, 3) → input (1, 72, 72, 3) float32 in [7, 224]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×12, `jpeg` ×12, `gaussian_noise` ×6
- `6.48 s` ⬅️ DDC called sample(loader, 4) → input (1, 72, 72, 3) float32 in [58, 148]; GT (1, 288, 288, 3) float32 in [0, 255] (0.14 s)
  - operations recorded: `blur` ×14, `jpeg` ×14, `gaussian_noise` ×7
- `6.49 s` ⬅️ DDC called sample(loader, 5) → input (1, 72, 72, 3) float32 in [0, 168]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×16, `jpeg` ×16, `gaussian_noise` ×8
- `6.51 s` ⬅️ DDC called sample(loader, 6) → input (1, 72, 72, 3) float32 in [62, 154]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×18, `jpeg` ×18, `gaussian_noise` ×9
- `6.52 s` ⬅️ DDC called sample(loader, 7) → input (1, 72, 72, 3) float32 in [12, 165]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×20, `jpeg` ×19, `gaussian_noise` ×10
- `6.84 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpwuz3zabo/c/w43_6/GT/clip_000`
- `7.17 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpwuz3zabo/c/w43_6/LQ/clip_000`
- `7.18 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 100 item(s) (0.00 s)
- `7.21 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [0, 237]; GT (1, 288, 288, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×22, `jpeg` ×20, `gaussian_noise` ×11
- `7.21 s` 🔎 source 480×640, bars every 6/10 px: delivered 288×288, periods measured 9.9/6.0 px → scale across ×1.66, down ×0.60
- `7.23 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [7, 226]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×24, `jpeg` ×22, `gaussian_noise` ×12
- `7.23 s` ⬅️ DDC called sample(loader, 1) → input (1, 72, 72, 3) float32 in [15, 185]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×26, `jpeg` ×24, `gaussian_noise` ×13
- `7.26 s` ⬅️ DDC called sample(loader, 2) → input (1, 72, 72, 3) float32 in [69, 143]; GT (1, 288, 288, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×28, `jpeg` ×26, `gaussian_noise` ×14
- `7.37 s` ⬅️ DDC called sample(loader, 3) → input (1, 72, 72, 3) float32 in [62, 149]; GT (1, 288, 288, 3) float32 in [0, 255] (0.12 s)
  - operations recorded: `blur` ×30, `jpeg` ×27, `gaussian_noise` ×15
- `7.46 s` ⬅️ DDC called sample(loader, 4) → input (1, 72, 72, 3) float32 in [61, 139]; GT (1, 288, 288, 3) float32 in [0, 255] (0.08 s)
  - operations recorded: `blur` ×32, `jpeg` ×29, `gaussian_noise` ×16
- `7.47 s` ⬅️ DDC called sample(loader, 5) → input (1, 72, 72, 3) float32 in [69, 136]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×34, `jpeg` ×31, `gaussian_noise` ×17
- `7.49 s` ⬅️ DDC called sample(loader, 6) → input (1, 72, 72, 3) float32 in [27, 178]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×36, `jpeg` ×33, `gaussian_noise` ×18
- `7.54 s` ⬅️ DDC called sample(loader, 7) → input (1, 72, 72, 3) float32 in [77, 133]; GT (1, 288, 288, 3) float32 in [0, 255] (0.05 s)
  - operations recorded: `blur` ×38, `jpeg` ×35, `gaussian_noise` ×19
- `7.80 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpwuz3zabo/c/w11_6/GT/clip_000`
- `8.06 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpwuz3zabo/c/w11_6/LQ/clip_000`
- `8.06 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 100 item(s) (0.00 s)
- `8.12 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [0, 233]; GT (1, 288, 288, 3) float32 in [0, 255] (0.06 s)
  - operations recorded: `blur` ×40, `jpeg` ×37, `gaussian_noise` ×20
- `8.12 s` 🔎 source 480×480, bars every 6/10 px: delivered 288×288, periods measured 6.0/9.9 px → scale across ×1.00, down ×0.99
- `8.17 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [70, 135]; GT (1, 288, 288, 3) float32 in [0, 255] (0.05 s)
  - operations recorded: `blur` ×42, `jpeg` ×39, `gaussian_noise` ×21
- `8.19 s` ⬅️ DDC called sample(loader, 1) → input (1, 72, 72, 3) float32 in [45, 162]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×44, `jpeg` ×41, `gaussian_noise` ×22
- `8.20 s` ⬅️ DDC called sample(loader, 2) → input (1, 72, 72, 3) float32 in [4, 171]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×46, `jpeg` ×43, `gaussian_noise` ×23
- `8.23 s` ⬅️ DDC called sample(loader, 3) → input (1, 72, 72, 3) float32 in [58, 148]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×48, `jpeg` ×45, `gaussian_noise` ×24
- `8.29 s` ⬅️ DDC called sample(loader, 4) → input (1, 72, 72, 3) float32 in [24, 193]; GT (1, 288, 288, 3) float32 in [0, 255] (0.07 s)
  - operations recorded: `blur` ×50, `jpeg` ×47, `gaussian_noise` ×25
- `8.32 s` ⬅️ DDC called sample(loader, 5) → input (1, 72, 72, 3) float32 in [69, 133]; GT (1, 288, 288, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×52, `jpeg` ×49, `gaussian_noise` ×26
- `8.33 s` ⬅️ DDC called sample(loader, 6) → input (1, 72, 72, 3) float32 in [58, 148]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×54, `jpeg` ×51, `gaussian_noise` ×27
- `8.38 s` ⬅️ DDC called sample(loader, 7) → input (1, 72, 72, 3) float32 in [67, 139]; GT (1, 288, 288, 3) float32 in [0, 255] (0.05 s)
  - operations recorded: `blur` ×56, `jpeg` ×53, `gaussian_noise` ×28
- `8.71 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpwuz3zabo/c/w34_6/GT/clip_000`
- `9.05 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpwuz3zabo/c/w34_6/LQ/clip_000`
- `9.05 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 100 item(s) (0.00 s)
- `9.08 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [0, 249]; GT (1, 288, 288, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×58, `jpeg` ×55, `gaussian_noise` ×29
- `9.09 s` 🔎 source 640×480, bars every 6/10 px: delivered 288×288, periods measured 9.9/6.0 px → scale across ×1.66, down ×0.60
- `9.12 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [72, 130]; GT (1, 288, 288, 3) float32 in [0, 255] (0.04 s)
  - operations recorded: `blur` ×60, `jpeg` ×57, `gaussian_noise` ×30
- `9.17 s` ⬅️ DDC called sample(loader, 1) → input (1, 72, 72, 3) float32 in [54, 151]; GT (1, 288, 288, 3) float32 in [0, 255] (0.05 s)
  - operations recorded: `blur` ×62, `jpeg` ×59, `gaussian_noise` ×31
- `9.21 s` ⬅️ DDC called sample(loader, 2) → input (1, 72, 72, 3) float32 in [33, 177]; GT (1, 288, 288, 3) float32 in [0, 255] (0.04 s)
  - operations recorded: `blur` ×64, `jpeg` ×61, `gaussian_noise` ×32
- `9.28 s` ⬅️ DDC called sample(loader, 3) → input (1, 72, 72, 3) float32 in [32, 193]; GT (1, 288, 288, 3) float32 in [0, 255] (0.07 s)
  - operations recorded: `blur` ×66, `jpeg` ×63, `gaussian_noise` ×33
- `9.30 s` ⬅️ DDC called sample(loader, 4) → input (1, 72, 72, 3) float32 in [0, 255]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×68, `jpeg` ×65, `gaussian_noise` ×34
- `9.34 s` ⬅️ DDC called sample(loader, 5) → input (1, 72, 72, 3) float32 in [41, 166]; GT (1, 288, 288, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×70, `jpeg` ×67, `gaussian_noise` ×35
- `9.35 s` ⬅️ DDC called sample(loader, 6) → input (1, 72, 72, 3) float32 in [16, 196]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×72, `jpeg` ×69, `gaussian_noise` ×36
- `9.49 s` ⬅️ DDC called sample(loader, 7) → input (1, 72, 72, 3) float32 in [68, 142]; GT (1, 288, 288, 3) float32 in [0, 255] (0.14 s)
  - operations recorded: `blur` ×74, `jpeg` ×71, `gaussian_noise` ×37
- `9.93 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpwuz3zabo/c/w916_6/GT/clip_000`
- `10.37 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpwuz3zabo/c/w916_6/LQ/clip_000`
- `10.38 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 100 item(s) (0.00 s)
- `10.50 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [52, 154]; GT (1, 288, 288, 3) float32 in [0, 255] (0.12 s)
  - operations recorded: `blur` ×76, `jpeg` ×73, `gaussian_noise` ×38
- `10.50 s` 🔎 source 854×480, bars every 6/10 px: delivered 288×288, periods measured 9.9/6.0 px → scale across ×1.66, down ×0.60
- `10.52 s` ⬅️ DDC called sample(loader, 0) → input (1, 72, 72, 3) float32 in [70, 145]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×78, `jpeg` ×75, `gaussian_noise` ×39
- `10.53 s` ⬅️ DDC called sample(loader, 1) → input (1, 72, 72, 3) float32 in [0, 192]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×80, `jpeg` ×77, `gaussian_noise` ×40
- `10.54 s` ⬅️ DDC called sample(loader, 2) → input (1, 72, 72, 3) float32 in [77, 131]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×82, `jpeg` ×79, `gaussian_noise` ×41
- `10.56 s` ⬅️ DDC called sample(loader, 3) → input (1, 72, 72, 3) float32 in [44, 162]; GT (1, 288, 288, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×84, `jpeg` ×80, `gaussian_noise` ×42
- `10.57 s` ⬅️ DDC called sample(loader, 4) → input (1, 72, 72, 3) float32 in [80, 134]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×86, `jpeg` ×82, `gaussian_noise` ×43
- `10.63 s` ⬅️ DDC called sample(loader, 5) → input (1, 72, 72, 3) float32 in [70, 136]; GT (1, 288, 288, 3) float32 in [0, 255] (0.06 s)
  - operations recorded: `blur` ×88, `jpeg` ×84, `gaussian_noise` ×44
- `10.64 s` ⬅️ DDC called sample(loader, 6) → input (1, 72, 72, 3) float32 in [31, 168]; GT (1, 288, 288, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×90, `jpeg` ×85, `gaussian_noise` ×45
- `10.68 s` ⬅️ DDC called sample(loader, 7) → input (1, 72, 72, 3) float32 in [0, 255]; GT (1, 288, 288, 3) float32 in [0, 255] (0.04 s)
  - operations recorded: `blur` ×92, `jpeg` ×86, `gaussian_noise` ×46
- `10.82 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees)

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `10.82 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.83 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwuz3zabo/w/GT/clip_000`
- `10.83 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwuz3zabo/w/LQ/clip_000`
- `10.83 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 128 item(s) (0.00 s)
- `10.84 s` ⬅️ DDC called sample(loader, 0) → input (1, 16, 16, 3) float32 in [9, 9]; GT (1, 64, 64, 3) float32 in [0, 255] (0.00 s)
  - operations recorded: `blur` ×94, `jpeg` ×88, `gaussian_noise` ×47
- `10.84 s` 🔎 draw 1: DDC read the frame numbers [0] in the delivered frames
- `10.84 s` ⬅️ DDC called sample(loader, 1) → input (1, 16, 16, 3) float32 in [8, 13]; GT (1, 64, 64, 3) float32 in [0, 255] (0.00 s)
  - operations recorded: `blur` ×96, `jpeg` ×90, `gaussian_noise` ×48
- `10.84 s` 🔎 draw 2: DDC read the frame numbers [1] in the delivered frames
- `10.86 s` ⬅️ DDC called sample(loader, 2) → input (1, 16, 16, 3) float32 in [3, 9]; GT (1, 64, 64, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×98, `jpeg` ×92, `gaussian_noise` ×49
- `10.86 s` 🔎 draw 3: DDC read the frame numbers [2] in the delivered frames
- `10.87 s` ⬅️ DDC called sample(loader, 3) → input (1, 16, 16, 3) float32 in [3, 3]; GT (1, 64, 64, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×100, `jpeg` ×94, `gaussian_noise` ×50
- `10.87 s` 🔎 draw 4: DDC read the frame numbers [3] in the delivered frames
- `10.88 s` ⬅️ DDC called sample(loader, 4) → input (1, 16, 16, 3) float32 in [4, 18]; GT (1, 64, 64, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×102, `jpeg` ×96, `gaussian_noise` ×51
- `10.88 s` 🔎 draw 5: DDC read the frame numbers [4] in the delivered frames
- `10.91 s` ⬅️ DDC called sample(loader, 5) → input (1, 16, 16, 3) float32 in [10, 13]; GT (1, 64, 64, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×104, `jpeg` ×98, `gaussian_noise` ×52
- `10.91 s` 🔎 draw 6: DDC read the frame numbers [5] in the delivered frames
- `10.93 s` ⬅️ DDC called sample(loader, 6) → input (1, 16, 16, 3) float32 in [15, 15]; GT (1, 64, 64, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×106, `jpeg` ×100, `gaussian_noise` ×53
- `10.93 s` 🔎 draw 7: DDC read the frame numbers [6] in the delivered frames
- `10.95 s` ⬅️ DDC called sample(loader, 7) → input (1, 16, 16, 3) float32 in [1, 19]; GT (1, 64, 64, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×108, `jpeg` ×102, `gaussian_noise` ×54
- `10.95 s` 🔎 draw 8: DDC read the frame numbers [7] in the delivered frames
- `10.95 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `10.95 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.96 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpwuz3zabo/i/GT/clip_000`
- `10.97 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpwuz3zabo/i/LQ/clip_000`
- `10.97 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → DatasetBlindSR with 128 item(s) (0.00 s)
- `10.98 s` ⬅️ DDC called sample(loader, 0) → input (1, 32, 32, 3) float32 in [128, 128]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `blur` ×110, `jpeg` ×104, `gaussian_noise` ×55
- `10.98 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `10.98 s` ⬅️ DDC called sample(loader, 1) → input (1, 32, 32, 3) float32 in [121, 135]; GT (1, 128, 128, 3) float32 in [128, 128] (0.00 s)
  - operations recorded: `blur` ×112, `jpeg` ×106, `gaussian_noise` ×56
- `10.98 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.01 s` ⬅️ DDC called sample(loader, 2) → input (1, 32, 32, 3) float32 in [125, 131]; GT (1, 128, 128, 3) float32 in [128, 128] (0.03 s)
  - operations recorded: `blur` ×114, `jpeg` ×108, `gaussian_noise` ×57
- `11.01 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.02 s` ⬅️ DDC called sample(loader, 3) → input (1, 32, 32, 3) float32 in [128, 128]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `blur` ×116, `jpeg` ×110, `gaussian_noise` ×58
- `11.02 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.03 s` ⬅️ DDC called sample(loader, 4) → input (1, 32, 32, 3) float32 in [122, 140]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `blur` ×118, `jpeg` ×112, `gaussian_noise` ×59
- `11.03 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.04 s` ⬅️ DDC called sample(loader, 5) → input (1, 32, 32, 3) float32 in [123, 131]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `blur` ×120, `jpeg` ×114, `gaussian_noise` ×60
- `11.04 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.05 s` ⬅️ DDC called sample(loader, 6) → input (1, 32, 32, 3) float32 in [123, 133]; GT (1, 128, 128, 3) float32 in [128, 128] (0.01 s)
  - operations recorded: `blur` ×122, `jpeg` ×116, `gaussian_noise` ×61
- `11.05 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.07 s` ⬅️ DDC called sample(loader, 7) → input (1, 32, 32, 3) float32 in [77, 164]; GT (1, 128, 128, 3) float32 in [128, 128] (0.02 s)
  - operations recorded: `blur` ×124, `jpeg` ×118, `gaussian_noise` ×62
- `11.07 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `11.07 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `11.07 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwuz3zabo/r/GT/clip_000`
- `11.08 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwuz3zabo/r/LQ/clip_000`
- `11.08 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `11.08 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 128 item(s) (0.00 s)
- `11.08 s` ⬅️ DDC called sample(loader, 0) → input (1, 16, 16, 3) float32 in [9, 9]; GT (1, 64, 64, 3) float32 in [0, 255] (0.00 s)
  - operations recorded: `blur` ×126, `jpeg` ×120, `gaussian_noise` ×63
- `11.08 s` ⬅️ DDC called sample(loader, 1) → input (1, 16, 16, 3) float32 in [8, 13]; GT (1, 64, 64, 3) float32 in [0, 255] (0.00 s)
  - operations recorded: `blur` ×128, `jpeg` ×122, `gaussian_noise` ×64
- `11.11 s` ⬅️ DDC called sample(loader, 2) → input (1, 16, 16, 3) float32 in [3, 9]; GT (1, 64, 64, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×130, `jpeg` ×124, `gaussian_noise` ×65
- `11.11 s` ⬅️ DDC called sample(loader, 3) → input (1, 16, 16, 3) float32 in [3, 3]; GT (1, 64, 64, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×132, `jpeg` ×126, `gaussian_noise` ×66
- `11.13 s` ⬅️ DDC called sample(loader, 4) → input (1, 16, 16, 3) float32 in [4, 18]; GT (1, 64, 64, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×134, `jpeg` ×128, `gaussian_noise` ×67
- `11.15 s` ⬅️ DDC called sample(loader, 5) → input (1, 16, 16, 3) float32 in [10, 13]; GT (1, 64, 64, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×136, `jpeg` ×130, `gaussian_noise` ×68
- `11.18 s` ⬅️ DDC called sample(loader, 6) → input (1, 16, 16, 3) float32 in [15, 15]; GT (1, 64, 64, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×138, `jpeg` ×132, `gaussian_noise` ×69
- `11.20 s` ⬅️ DDC called sample(loader, 7) → input (1, 16, 16, 3) float32 in [1, 19]; GT (1, 64, 64, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×140, `jpeg` ×134, `gaussian_noise` ×70
- `11.20 s` 🔎 run 1: fingerprint of the 8 items delivered: 3c10c04f1774317f
- `11.20 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `11.20 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DatasetBlindSR with 128 item(s) (0.00 s)
- `11.20 s` ⬅️ DDC called sample(loader, 0) → input (1, 16, 16, 3) float32 in [9, 9]; GT (1, 64, 64, 3) float32 in [0, 255] (0.00 s)
  - operations recorded: `blur` ×142, `jpeg` ×136, `gaussian_noise` ×71
- `11.20 s` ⬅️ DDC called sample(loader, 1) → input (1, 16, 16, 3) float32 in [8, 13]; GT (1, 64, 64, 3) float32 in [0, 255] (0.00 s)
  - operations recorded: `blur` ×144, `jpeg` ×138, `gaussian_noise` ×72
- `11.23 s` ⬅️ DDC called sample(loader, 2) → input (1, 16, 16, 3) float32 in [3, 9]; GT (1, 64, 64, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×146, `jpeg` ×140, `gaussian_noise` ×73
- `11.23 s` ⬅️ DDC called sample(loader, 3) → input (1, 16, 16, 3) float32 in [3, 3]; GT (1, 64, 64, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×148, `jpeg` ×142, `gaussian_noise` ×74
- `11.25 s` ⬅️ DDC called sample(loader, 4) → input (1, 16, 16, 3) float32 in [4, 18]; GT (1, 64, 64, 3) float32 in [0, 255] (0.01 s)
  - operations recorded: `blur` ×150, `jpeg` ×144, `gaussian_noise` ×75
- `11.27 s` ⬅️ DDC called sample(loader, 5) → input (1, 16, 16, 3) float32 in [10, 13]; GT (1, 64, 64, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×152, `jpeg` ×146, `gaussian_noise` ×76
- `11.29 s` ⬅️ DDC called sample(loader, 6) → input (1, 16, 16, 3) float32 in [15, 15]; GT (1, 64, 64, 3) float32 in [0, 255] (0.03 s)
  - operations recorded: `blur` ×154, `jpeg` ×148, `gaussian_noise` ×77
- `11.32 s` ⬅️ DDC called sample(loader, 7) → input (1, 16, 16, 3) float32 in [1, 19]; GT (1, 64, 64, 3) float32 in [0, 255] (0.02 s)
  - operations recorded: `blur` ×156, `jpeg` ×150, `gaussian_noise` ×78
- `11.32 s` 🔎 run 2: fingerprint of the 8 items delivered: 3c10c04f1774317f
- `11.32 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

# What DDC did, step by step: gfpgan.FFHQDegradationDataset

Run with `python -m treatment_identity check --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter --adapter-args '{"root": "/home/laura/02ImproveData/zGFPGAN"}' --contract studies/loaders/gfpgan/contract.yml --out studies/loaders/gfpgan/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 7 steps in 6.9 s: DDC wrote 22 fixture(s), called your loader's `build` 12 time(s) and `sample` 91 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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

- `1.10 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.47 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpc1lwggrs/s/GT/clip_000`
- `1.83 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpc1lwggrs/s/LQ/clip_000`
- `1.84 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 100 item(s) (0.00 s)
- `1.86 s` ⬅️ DDC called sample(loader, 0) → input (1, 512, 512, 3) float32 in [-0.6706, 0.702]; GT (1, 512, 512, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×2, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1
- `1.86 s` 🔎 input: one frame [512, 512, 3], 1 frame(s), values from -0.671 to 0.702, 3 channel(s)
- `1.86 s` 🔎 GT: one frame [512, 512, 3], 1 frame(s), values from -1.0 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `1.86 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.87 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpc1lwggrs/o/GT/clip_000`
- `1.88 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpc1lwggrs/o/LQ/clip_000`
- `1.88 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 100 item(s) (0.00 s)
- `1.88 s` ⬅️ DDC called sample(loader, 0) → input (1, 128, 128, 3) float32 in [-0.1451, 0.1686]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1
- `1.88 s` 🔎 draw 1: operations in this order: blur → resize → gaussian_noise → jpeg → resize
- `1.88 s` ⬅️ DDC called sample(loader, 1) → input (1, 128, 128, 3) float32 in [-0.1608, 0.1843]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `hflip` ×1, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1, `color_jitter` ×1
- `1.88 s` 🔎 draw 2: operations in this order: hflip → blur → resize → gaussian_noise → jpeg → resize → color_jitter
- `1.89 s` ⬅️ DDC called sample(loader, 2) → input (1, 128, 128, 3) float32 in [-0.1843, 0.2235]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1
- `1.89 s` 🔎 draw 3: operations in this order: blur → resize → gaussian_noise → jpeg → resize
- `1.89 s` ⬅️ DDC called sample(loader, 3) → input (1, 128, 128, 3) float32 in [-0.5137, -0.3961]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1, `color_jitter` ×1, `color_jitter_pt` ×1, `brightness` ×1, `contrast` ×1 … (10 functions)
- `1.89 s` 🔎 draw 4: operations in this order: blur → resize → gaussian_noise → jpeg → resize → color_jitter → color_jitter_pt → brightness → contrast → hue → saturation
- `1.89 s` ⬅️ DDC called sample(loader, 4) → input (1, 128, 128, 3) float32 in [-0.1294, 0.0196]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `hflip` ×1, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1, `color_jitter` ×1
- `1.89 s` 🔎 draw 5: operations in this order: hflip → blur → resize → gaussian_noise → jpeg → resize → color_jitter
- `1.89 s` ⬅️ DDC called sample(loader, 5) → input (1, 128, 128, 3) float32 in [-0.1608, 0.1608]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1
- `1.89 s` 🔎 draw 6: operations in this order: blur → resize → gaussian_noise → jpeg → resize
- `1.89 s` ⬅️ DDC called sample(loader, 6) → input (1, 128, 128, 3) float32 in [-0.0824, 0.0745]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `hflip` ×1, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1
- `1.89 s` 🔎 draw 7: operations in this order: hflip → blur → resize → gaussian_noise → jpeg → resize
- `1.90 s` ⬅️ DDC called sample(loader, 7) → input (1, 128, 128, 3) float32 in [-0.0353, 0.0824]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1
- `1.90 s` 🔎 draw 8: operations in this order: blur → resize → gaussian_noise → jpeg → resize
- `1.90 s` ⬅️ DDC called sample(loader, 8) → input (1, 128, 128, 3) float32 in [-0.3961, 0.2549]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1, `color_jitter` ×1
- `1.90 s` 🔎 draw 9: operations in this order: blur → resize → gaussian_noise → jpeg → resize → color_jitter
- `1.90 s` ⬅️ DDC called sample(loader, 9) → input (1, 128, 128, 3) float32 in [-0.0824, 0.1059]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1
- `1.90 s` 🔎 draw 10: operations in this order: blur → resize → gaussian_noise → jpeg → resize
- `1.90 s` ⬅️ DDC called sample(loader, 10) → input (1, 128, 128, 3) float32 in [-0.0824, 0.0588]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `hflip` ×1, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1, `color_jitter` ×1
- `1.90 s` 🔎 draw 11: operations in this order: hflip → blur → resize → gaussian_noise → jpeg → resize → color_jitter
- `1.90 s` ⬅️ DDC called sample(loader, 11) → input (1, 128, 128, 3) float32 in [-0.5059, -0.451]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×2, `blur` ×1, `gaussian_noise` ×1, `jpeg` ×1, `color_jitter_pt` ×1, `hue` ×1, `saturation` ×1, `brightness` ×1 … (9 functions)
- `1.90 s` 🔎 draw 12: operations in this order: blur → resize → gaussian_noise → jpeg → resize → color_jitter_pt → hue → saturation → brightness → contrast
- `1.90 s` 📝 profile, operators: 6 distinct orders over 12 draws

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `1.90 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.35 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpc1lwggrs/c/w169_6/GT/clip_000`
- `2.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpc1lwggrs/c/w169_6/LQ/clip_000`
- `2.78 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 100 item(s) (0.00 s)
- `2.81 s` ⬅️ DDC called sample(loader, 0) → input (1, 480, 854, 3) float32 in [-0.8745, 0.1216]; GT (1, 480, 854, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×4, `blur` ×2, `gaussian_noise` ×2, `jpeg` ×2, `color_jitter_pt` ×1, `hue` ×1, `saturation` ×1, `brightness` ×1 … (10 functions)
- `2.82 s` 🔎 source 480×854, bars every 6/10 px: delivered 480×854, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `2.85 s` ⬅️ DDC called sample(loader, 0) → input (1, 480, 854, 3) float32 in [-0.9843, 0.3804]; GT (1, 480, 854, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×6, `blur` ×3, `gaussian_noise` ×3, `jpeg` ×3, `color_jitter_pt` ×1, `hue` ×1, `saturation` ×1, `brightness` ×1 … (11 functions)
- `2.92 s` ⬅️ DDC called sample(loader, 1) → input (1, 480, 854, 3) float32 in [-0.6863, -0.3882]; GT (1, 480, 854, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `resize` ×8, `blur` ×4, `gaussian_noise` ×4, `jpeg` ×4, `color_jitter_pt` ×2, `hue` ×2, `saturation` ×2, `brightness` ×2 … (11 functions)
- `2.94 s` ⬅️ DDC called sample(loader, 2) → input (1, 480, 854, 3) float32 in [-0.8196, 0.2549]; GT (1, 480, 854, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×10, `blur` ×5, `gaussian_noise` ×5, `jpeg` ×5, `color_jitter_pt` ×2, `hue` ×2, `saturation` ×2, `brightness` ×2 … (11 functions)
- `2.96 s` ⬅️ DDC called sample(loader, 3) → input (1, 480, 854, 3) float32 in [-0.8039, 0.3333]; GT (1, 480, 854, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×12, `blur` ×6, `gaussian_noise` ×6, `jpeg` ×6, `color_jitter_pt` ×2, `hue` ×2, `saturation` ×2, `brightness` ×2 … (11 functions)
- `2.99 s` ⬅️ DDC called sample(loader, 4) → input (1, 480, 854, 3) float32 in [-0.7804, 0.302]; GT (1, 480, 854, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×14, `blur` ×7, `gaussian_noise` ×7, `jpeg` ×7, `color_jitter_pt` ×2, `hue` ×2, `saturation` ×2, `brightness` ×2 … (11 functions)
- `3.01 s` ⬅️ DDC called sample(loader, 5) → input (1, 480, 854, 3) float32 in [-0.9686, 0.2078]; GT (1, 480, 854, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×16, `blur` ×8, `gaussian_noise` ×8, `jpeg` ×8, `hflip` ×3, `color_jitter_pt` ×2, `hue` ×2, `saturation` ×2 … (11 functions)
- `3.04 s` ⬅️ DDC called sample(loader, 6) → input (1, 480, 854, 3) float32 in [-0.8588, 0.2863]; GT (1, 480, 854, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×18, `blur` ×9, `gaussian_noise` ×9, `jpeg` ×9, `hflip` ×3, `color_jitter_pt` ×2, `hue` ×2, `saturation` ×2 … (11 functions)
- `3.06 s` ⬅️ DDC called sample(loader, 7) → input (1, 480, 854, 3) float32 in [-0.5529, 0.0902]; GT (1, 480, 854, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×20, `blur` ×10, `gaussian_noise` ×10, `jpeg` ×10, `hflip` ×3, `color_jitter_pt` ×2, `hue` ×2, `saturation` ×2 … (11 functions)
- `3.37 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpc1lwggrs/c/w43_6/GT/clip_000`
- `3.67 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpc1lwggrs/c/w43_6/LQ/clip_000`
- `3.67 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 100 item(s) (0.00 s)
- `3.70 s` ⬅️ DDC called sample(loader, 0) → input (1, 480, 640, 3) float32 in [-0.7569, 0.0824]; GT (1, 480, 640, 3) float32 in [-1, 1] (0.04 s)
  - operations recorded: `resize` ×22, `blur` ×11, `gaussian_noise` ×11, `jpeg` ×11, `hflip` ×3, `color_jitter_pt` ×2, `hue` ×2, `saturation` ×2 … (11 functions)
- `3.91 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpc1lwggrs/c/w43_12/GT/clip_000`
- `4.11 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpc1lwggrs/c/w43_12/LQ/clip_000`
- `4.11 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 100 item(s) (0.00 s)
- `4.15 s` ⬅️ DDC called sample(loader, 0) → input (1, 480, 640, 3) float32 in [-0.8039, -0.2784]; GT (1, 480, 640, 3) float32 in [-1, 1] (0.04 s)
  - operations recorded: `resize` ×24, `blur` ×12, `gaussian_noise` ×12, `jpeg` ×12, `hflip` ×4, `color_jitter_pt` ×3, `hue` ×3, `saturation` ×3 … (11 functions)
- `4.15 s` 🔎 source 480×640, bars every 12/20 px: delivered 480×640, periods measured 12.1/20.0 px → scale across ×1.00, down ×1.00
- `4.17 s` ⬅️ DDC called sample(loader, 0) → input (1, 480, 640, 3) float32 in [-0.9451, 0.4745]; GT (1, 480, 640, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×26, `blur` ×13, `gaussian_noise` ×13, `jpeg` ×13, `color_jitter` ×4, `hflip` ×4, `color_jitter_pt` ×3, `hue` ×3 … (11 functions)
- `4.19 s` ⬅️ DDC called sample(loader, 1) → input (1, 480, 640, 3) float32 in [-1, 1]; GT (1, 480, 640, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×28, `blur` ×14, `gaussian_noise` ×14, `jpeg` ×14, `color_jitter` ×5, `hflip` ×5, `color_jitter_pt` ×3, `hue` ×3 … (11 functions)
- `4.23 s` ⬅️ DDC called sample(loader, 2) → input (1, 480, 640, 3) float32 in [-1, 0.2]; GT (1, 480, 640, 3) float32 in [-1, 1] (0.04 s)
  - operations recorded: `resize` ×30, `blur` ×15, `gaussian_noise` ×15, `jpeg` ×15, `hflip` ×6, `color_jitter` ×5, `color_jitter_pt` ×4, `hue` ×4 … (11 functions)
- `4.27 s` ⬅️ DDC called sample(loader, 3) → input (1, 480, 640, 3) float32 in [-0.6235, 0.451]; GT (1, 480, 640, 3) float32 in [-1, 1] (0.05 s)
  - operations recorded: `resize` ×32, `blur` ×16, `gaussian_noise` ×16, `jpeg` ×16, `hflip` ×6, `color_jitter_pt` ×5, `hue` ×5, `saturation` ×5 … (11 functions)
- `4.29 s` ⬅️ DDC called sample(loader, 4) → input (1, 480, 640, 3) float32 in [-0.9608, 0.6863]; GT (1, 480, 640, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×34, `blur` ×17, `gaussian_noise` ×17, `jpeg` ×17, `hflip` ×7, `color_jitter` ×6, `color_jitter_pt` ×5, `hue` ×5 … (11 functions)
- `4.32 s` ⬅️ DDC called sample(loader, 5) → input (1, 480, 640, 3) float32 in [-1, 0.9922]; GT (1, 480, 640, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×36, `blur` ×18, `gaussian_noise` ×18, `jpeg` ×18, `hflip` ×8, `color_jitter` ×6, `color_jitter_pt` ×5, `hue` ×5 … (11 functions)
- `4.34 s` ⬅️ DDC called sample(loader, 6) → input (1, 480, 640, 3) float32 in [-1, 0.9843]; GT (1, 480, 640, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×38, `blur` ×19, `gaussian_noise` ×19, `jpeg` ×19, `hflip` ×8, `color_jitter` ×6, `color_jitter_pt` ×5, `hue` ×5 … (11 functions)
- `4.36 s` ⬅️ DDC called sample(loader, 7) → input (1, 480, 640, 3) float32 in [-1, 0.6314]; GT (1, 480, 640, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×40, `blur` ×20, `gaussian_noise` ×20, `jpeg` ×20, `hflip` ×8, `color_jitter` ×7, `color_jitter_pt` ×5, `hue` ×5 … (11 functions)
- `4.59 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpc1lwggrs/c/w11_6/GT/clip_000`
- `4.84 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpc1lwggrs/c/w11_6/LQ/clip_000`
- `4.84 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 100 item(s) (0.00 s)
- `4.86 s` ⬅️ DDC called sample(loader, 0) → input (1, 480, 480, 3) float32 in [-0.7255, 0.2784]; GT (1, 480, 480, 3) float32 in [-1, 1] (0.01 s)
  - operations recorded: `resize` ×42, `blur` ×21, `gaussian_noise` ×21, `jpeg` ×21, `hflip` ×8, `color_jitter` ×7, `color_jitter_pt` ×5, `hue` ×5 … (11 functions)
- `4.86 s` 🔎 source 480×480, bars every 6/10 px: delivered 480×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `4.88 s` ⬅️ DDC called sample(loader, 0) → input (1, 480, 480, 3) float32 in [-0.8275, 0.3255]; GT (1, 480, 480, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×44, `blur` ×22, `gaussian_noise` ×22, `jpeg` ×22, `hflip` ×9, `color_jitter` ×7, `color_jitter_pt` ×5, `hue` ×5 … (11 functions)
- `4.89 s` ⬅️ DDC called sample(loader, 1) → input (1, 480, 480, 3) float32 in [-0.7333, 0.3255]; GT (1, 480, 480, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×46, `blur` ×23, `gaussian_noise` ×23, `jpeg` ×23, `hflip` ×9, `color_jitter` ×7, `color_jitter_pt` ×5, `hue` ×5 … (11 functions)
- `4.92 s` ⬅️ DDC called sample(loader, 2) → input (1, 480, 480, 3) float32 in [-0.9451, -0.0824]; GT (1, 480, 480, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×48, `blur` ×24, `gaussian_noise` ×24, `jpeg` ×24, `hflip` ×10, `color_jitter` ×8, `color_jitter_pt` ×6, `hue` ×6 … (12 functions)
- `4.94 s` ⬅️ DDC called sample(loader, 3) → input (1, 480, 480, 3) float32 in [-0.7725, 0.1608]; GT (1, 480, 480, 3) float32 in [-1, 1] (0.01 s)
  - operations recorded: `resize` ×50, `blur` ×25, `gaussian_noise` ×25, `jpeg` ×25, `hflip` ×11, `color_jitter` ×8, `color_jitter_pt` ×6, `hue` ×6 … (12 functions)
- `4.96 s` ⬅️ DDC called sample(loader, 4) → input (1, 480, 480, 3) float32 in [-1, 1]; GT (1, 480, 480, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×52, `blur` ×26, `gaussian_noise` ×26, `jpeg` ×26, `hflip` ×12, `color_jitter` ×9, `color_jitter_pt` ×6, `hue` ×6 … (12 functions)
- `4.97 s` ⬅️ DDC called sample(loader, 5) → input (1, 480, 480, 3) float32 in [-0.4667, 0.2157]; GT (1, 480, 480, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×54, `blur` ×27, `gaussian_noise` ×27, `jpeg` ×27, `hflip` ×12, `color_jitter` ×10, `color_jitter_pt` ×6, `hue` ×6 … (12 functions)
- `5.01 s` ⬅️ DDC called sample(loader, 6) → input (1, 480, 480, 3) float32 in [-0.8745, 0.1294]; GT (1, 480, 480, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×56, `blur` ×28, `gaussian_noise` ×28, `jpeg` ×28, `hflip` ×13, `color_jitter` ×11, `color_jitter_pt` ×7, `hue` ×7 … (12 functions)
- `5.02 s` ⬅️ DDC called sample(loader, 7) → input (1, 480, 480, 3) float32 in [-0.702, 0.2706]; GT (1, 480, 480, 3) float32 in [-1, 1] (0.01 s)
  - operations recorded: `resize` ×58, `blur` ×29, `gaussian_noise` ×29, `jpeg` ×29, `hflip` ×13, `color_jitter` ×11, `color_jitter_pt` ×7, `hue` ×7 … (12 functions)
- `5.35 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpc1lwggrs/c/w34_6/GT/clip_000`
- `5.67 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpc1lwggrs/c/w34_6/LQ/clip_000`
- `5.67 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 100 item(s) (0.00 s)
- `5.71 s` ⬅️ DDC called sample(loader, 0) → input (1, 640, 480, 3) float32 in [-0.8745, 0.0353]; GT (1, 640, 480, 3) float32 in [-1, 1] (0.04 s)
  - operations recorded: `resize` ×60, `blur` ×30, `gaussian_noise` ×30, `jpeg` ×30, `hflip` ×14, `color_jitter` ×11, `color_jitter_pt` ×8, `hue` ×8 … (12 functions)
- `5.71 s` 🔎 source 640×480, bars every 6/10 px: delivered 640×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `5.75 s` ⬅️ DDC called sample(loader, 0) → input (1, 640, 480, 3) float32 in [-0.6235, 0.3333]; GT (1, 640, 480, 3) float32 in [-1, 1] (0.04 s)
  - operations recorded: `resize` ×62, `blur` ×31, `gaussian_noise` ×31, `jpeg` ×31, `hflip` ×14, `color_jitter` ×12, `color_jitter_pt` ×9, `hue` ×9 … (12 functions)
- `5.77 s` ⬅️ DDC called sample(loader, 1) → input (1, 640, 480, 3) float32 in [-0.8824, 0.349]; GT (1, 640, 480, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×64, `blur` ×32, `gaussian_noise` ×32, `jpeg` ×32, `hflip` ×14, `color_jitter` ×12, `color_jitter_pt` ×9, `hue` ×9 … (12 functions)
- `5.80 s` ⬅️ DDC called sample(loader, 2) → input (1, 640, 480, 3) float32 in [-0.7412, 0.1294]; GT (1, 640, 480, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×66, `blur` ×33, `gaussian_noise` ×33, `jpeg` ×33, `hflip` ×14, `color_jitter` ×12, `color_jitter_pt` ×9, `hue` ×9 … (12 functions)
- `5.83 s` ⬅️ DDC called sample(loader, 3) → input (1, 640, 480, 3) float32 in [-0.6157, 0.4118]; GT (1, 640, 480, 3) float32 in [-1, 1] (0.04 s)
  - operations recorded: `resize` ×68, `blur` ×34, `gaussian_noise` ×34, `jpeg` ×34, `hflip` ×14, `color_jitter` ×13, `color_jitter_pt` ×9, `hue` ×9 … (12 functions)
- `5.85 s` ⬅️ DDC called sample(loader, 4) → input (1, 640, 480, 3) float32 in [-1, 1]; GT (1, 640, 480, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×70, `blur` ×35, `gaussian_noise` ×35, `jpeg` ×35, `hflip` ×14, `color_jitter` ×13, `color_jitter_pt` ×9, `hue` ×9 … (12 functions)
- `5.91 s` ⬅️ DDC called sample(loader, 5) → input (1, 640, 480, 3) float32 in [-0.8039, -0.0588]; GT (1, 640, 480, 3) float32 in [-1, 1] (0.05 s)
  - operations recorded: `resize` ×72, `blur` ×36, `gaussian_noise` ×36, `jpeg` ×36, `hflip` ×14, `color_jitter` ×13, `color_jitter_pt` ×10, `hue` ×10 … (12 functions)
- `5.93 s` ⬅️ DDC called sample(loader, 6) → input (1, 640, 480, 3) float32 in [-0.9451, 0.1765]; GT (1, 640, 480, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×74, `blur` ×37, `gaussian_noise` ×37, `jpeg` ×37, `hflip` ×15, `color_jitter` ×14, `color_jitter_pt` ×10, `hue` ×10 … (12 functions)
- `5.95 s` ⬅️ DDC called sample(loader, 7) → input (1, 640, 480, 3) float32 in [-0.8588, 0.3569]; GT (1, 640, 480, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×76, `blur` ×38, `gaussian_noise` ×38, `jpeg` ×38, `color_jitter` ×15, `hflip` ×15, `color_jitter_pt` ×10, `hue` ×10 … (12 functions)
- `6.37 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpc1lwggrs/c/w916_6/GT/clip_000`
- `6.79 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpc1lwggrs/c/w916_6/LQ/clip_000`
- `6.79 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 100 item(s) (0.00 s)
- `6.81 s` ⬅️ DDC called sample(loader, 0) → input (1, 854, 480, 3) float32 in [-0.4902, 0.2]; GT (1, 854, 480, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×78, `blur` ×39, `gaussian_noise` ×39, `jpeg` ×39, `hflip` ×16, `color_jitter` ×15, `color_jitter_pt` ×10, `hue` ×10 … (12 functions)
- `6.82 s` 🔎 source 854×480, bars every 6/10 px: delivered 854×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `6.84 s` ⬅️ DDC called sample(loader, 0) → input (1, 854, 480, 3) float32 in [-0.5059, 0.1608]; GT (1, 854, 480, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×80, `blur` ×40, `gaussian_noise` ×40, `jpeg` ×40, `hflip` ×16, `color_jitter` ×15, `color_jitter_pt` ×10, `hue` ×10 … (12 functions)
- `6.89 s` ⬅️ DDC called sample(loader, 1) → input (1, 854, 480, 3) float32 in [-0.9765, 0.8039]; GT (1, 854, 480, 3) float32 in [-1, 1] (0.05 s)
  - operations recorded: `resize` ×82, `blur` ×41, `gaussian_noise` ×41, `jpeg` ×41, `hflip` ×16, `color_jitter` ×15, `color_jitter_pt` ×11, `hue` ×11 … (12 functions)
- `6.92 s` ⬅️ DDC called sample(loader, 2) → input (1, 854, 480, 3) float32 in [-0.5686, 0.2314]; GT (1, 854, 480, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×84, `blur` ×42, `gaussian_noise` ×42, `jpeg` ×42, `hflip` ×16, `color_jitter` ×15, `color_jitter_pt` ×11, `hue` ×11 … (12 functions)
- `6.94 s` ⬅️ DDC called sample(loader, 3) → input (1, 854, 480, 3) float32 in [-0.6784, 0.3098]; GT (1, 854, 480, 3) float32 in [-1, 1] (0.02 s)
  - operations recorded: `resize` ×86, `blur` ×43, `gaussian_noise` ×43, `jpeg` ×43, `hflip` ×16, `color_jitter` ×15, `color_jitter_pt` ×11, `hue` ×11 … (12 functions)
- `6.97 s` ⬅️ DDC called sample(loader, 4) → input (1, 854, 480, 3) float32 in [-0.4824, 0.2235]; GT (1, 854, 480, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×88, `blur` ×44, `gaussian_noise` ×44, `jpeg` ×44, `hflip` ×16, `color_jitter` ×15, `color_jitter_pt` ×11, `hue` ×11 … (12 functions)
- `7.00 s` ⬅️ DDC called sample(loader, 5) → input (1, 854, 480, 3) float32 in [-0.4588, 0.1451]; GT (1, 854, 480, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×90, `blur` ×45, `gaussian_noise` ×45, `jpeg` ×45, `hflip` ×16, `color_jitter` ×15, `color_jitter_pt` ×11, `hue` ×11 … (12 functions)
- `7.03 s` ⬅️ DDC called sample(loader, 6) → input (1, 854, 480, 3) float32 in [-0.4824, 0.4039]; GT (1, 854, 480, 3) float32 in [-1, 1] (0.03 s)
  - operations recorded: `resize` ×92, `blur` ×46, `gaussian_noise` ×46, `jpeg` ×46, `color_jitter` ×16, `hflip` ×16, `color_jitter_pt` ×11, `hue` ×11 … (12 functions)
- `7.10 s` ⬅️ DDC called sample(loader, 7) → input (1, 854, 480, 3) float32 in [-0.6392, 0.5216]; GT (1, 854, 480, 3) float32 in [-1, 1] (0.07 s)
  - operations recorded: `resize` ×94, `blur` ×47, `gaussian_noise` ×47, `jpeg` ×47, `color_jitter` ×17, `hflip` ×16, `color_jitter_pt` ×12, `hue` ×12 … (12 functions)
- `7.87 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `7.88 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `7.88 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpc1lwggrs/w/GT/clip_000`
- `7.89 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpc1lwggrs/w/LQ/clip_000`
- `7.89 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 128 item(s) (0.00 s)
- `7.89 s` ⬅️ DDC called sample(loader, 0) → input (1, 64, 64, 3) float32 in [-0.3804, -0.2784]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×96, `blur` ×48, `gaussian_noise` ×48, `jpeg` ×48, `color_jitter` ×18, `hflip` ×16, `color_jitter_pt` ×13, `hue` ×13 … (12 functions)
- `7.89 s` 🔎 draw 1: DDC read the frame numbers [127] in the delivered frames
- `7.89 s` ⬅️ DDC called sample(loader, 1) → input (1, 64, 64, 3) float32 in [-0.5216, -0.451]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×98, `blur` ×49, `gaussian_noise` ×49, `jpeg` ×49, `color_jitter` ×18, `hflip` ×17, `color_jitter_pt` ×14, `hue` ×14 … (12 functions)
- `7.89 s` 🔎 draw 2: DDC read the frame numbers [126] in the delivered frames
- `7.89 s` ⬅️ DDC called sample(loader, 2) → input (1, 64, 64, 3) float32 in [-0.1686, 0.1137]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×100, `blur` ×50, `gaussian_noise` ×50, `jpeg` ×50, `color_jitter` ×18, `hflip` ×17, `color_jitter_pt` ×14, `hue` ×14 … (12 functions)
- `7.89 s` 🔎 draw 3: DDC read the frame numbers [125] in the delivered frames
- `7.89 s` ⬅️ DDC called sample(loader, 3) → input (1, 64, 64, 3) float32 in [-0.1059, 0.1373]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×102, `blur` ×51, `gaussian_noise` ×51, `jpeg` ×51, `color_jitter` ×19, `hflip` ×17, `color_jitter_pt` ×14, `hue` ×14 … (12 functions)
- `7.89 s` 🔎 draw 4: DDC read the frame numbers [124] in the delivered frames
- `7.89 s` ⬅️ DDC called sample(loader, 4) → input (1, 64, 64, 3) float32 in [-0.1137, 0.0275]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×104, `blur` ×52, `gaussian_noise` ×52, `jpeg` ×52, `color_jitter` ×19, `hflip` ×18, `color_jitter_pt` ×14, `hue` ×14 … (12 functions)
- `7.89 s` 🔎 draw 5: DDC read the frame numbers [123] in the delivered frames
- `7.89 s` ⬅️ DDC called sample(loader, 5) → input (1, 64, 64, 3) float32 in [-0.0667, -0.0039]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×106, `blur` ×53, `gaussian_noise` ×53, `jpeg` ×53, `color_jitter` ×19, `hflip` ×18, `color_jitter_pt` ×14, `hue` ×14 … (12 functions)
- `7.89 s` 🔎 draw 6: DDC read the frame numbers [122] in the delivered frames
- `7.89 s` ⬅️ DDC called sample(loader, 6) → input (1, 64, 64, 3) float32 in [-0.098, 0.0039]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×108, `blur` ×54, `gaussian_noise` ×54, `jpeg` ×54, `color_jitter` ×19, `hflip` ×19, `color_jitter_pt` ×14, `hue` ×14 … (12 functions)
- `7.89 s` 🔎 draw 7: DDC read the frame numbers [121] in the delivered frames
- `7.89 s` ⬅️ DDC called sample(loader, 7) → input (1, 64, 64, 3) float32 in [-0.3725, -0.2078]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×110, `blur` ×55, `gaussian_noise` ×55, `jpeg` ×55, `color_jitter` ×19, `hflip` ×19, `color_jitter_pt` ×15, `hue` ×15 … (12 functions)
- `7.90 s` 🔎 draw 8: DDC read the frame numbers [120] in the delivered frames
- `7.90 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `7.90 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `7.90 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpc1lwggrs/i/GT/clip_000`
- `7.92 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpc1lwggrs/i/LQ/clip_000`
- `7.92 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → FFHQDegradationDataset with 128 item(s) (0.00 s)
- `7.92 s` ⬅️ DDC called sample(loader, 0) → input (1, 128, 128, 3) float32 in [-0.1451, 0.1686]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×112, `blur` ×56, `gaussian_noise` ×56, `jpeg` ×56, `color_jitter` ×19, `hflip` ×19, `color_jitter_pt` ×15, `hue` ×15 … (12 functions)
- `7.92 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `7.92 s` ⬅️ DDC called sample(loader, 1) → input (1, 128, 128, 3) float32 in [-0.1608, 0.1843]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×114, `blur` ×57, `gaussian_noise` ×57, `jpeg` ×57, `color_jitter` ×20, `hflip` ×20, `color_jitter_pt` ×15, `hue` ×15 … (12 functions)
- `7.92 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `7.92 s` ⬅️ DDC called sample(loader, 2) → input (1, 128, 128, 3) float32 in [-0.1843, 0.2235]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×116, `blur` ×58, `gaussian_noise` ×58, `jpeg` ×58, `color_jitter` ×20, `hflip` ×20, `color_jitter_pt` ×15, `hue` ×15 … (12 functions)
- `7.92 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `7.92 s` ⬅️ DDC called sample(loader, 3) → input (1, 128, 128, 3) float32 in [-0.5137, -0.3961]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×118, `blur` ×59, `gaussian_noise` ×59, `jpeg` ×59, `color_jitter` ×21, `hflip` ×20, `color_jitter_pt` ×16, `hue` ×16 … (12 functions)
- `7.92 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `7.92 s` ⬅️ DDC called sample(loader, 4) → input (1, 128, 128, 3) float32 in [-0.1294, 0.0196]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×120, `blur` ×60, `gaussian_noise` ×60, `jpeg` ×60, `color_jitter` ×22, `hflip` ×21, `color_jitter_pt` ×16, `hue` ×16 … (12 functions)
- `7.92 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `7.93 s` ⬅️ DDC called sample(loader, 5) → input (1, 128, 128, 3) float32 in [-0.1608, 0.1608]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×122, `blur` ×61, `gaussian_noise` ×61, `jpeg` ×61, `color_jitter` ×22, `hflip` ×21, `color_jitter_pt` ×16, `hue` ×16 … (12 functions)
- `7.93 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `7.93 s` ⬅️ DDC called sample(loader, 6) → input (1, 128, 128, 3) float32 in [-0.0824, 0.0745]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×124, `blur` ×62, `gaussian_noise` ×62, `jpeg` ×62, `color_jitter` ×22, `hflip` ×22, `color_jitter_pt` ×16, `hue` ×16 … (12 functions)
- `7.93 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `7.93 s` ⬅️ DDC called sample(loader, 7) → input (1, 128, 128, 3) float32 in [-0.0353, 0.0824]; GT (1, 128, 128, 3) float32 in [0.0039, 0.0039] (0.00 s)
  - operations recorded: `resize` ×126, `blur` ×63, `gaussian_noise` ×63, `jpeg` ×63, `color_jitter` ×22, `hflip` ×22, `color_jitter_pt` ×16, `hue` ×16 … (12 functions)
- `7.93 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `7.93 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `7.93 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpc1lwggrs/r/GT/clip_000`
- `7.94 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpc1lwggrs/r/LQ/clip_000`
- `7.94 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `7.94 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 128 item(s) (0.00 s)
- `7.94 s` ⬅️ DDC called sample(loader, 0) → input (1, 64, 64, 3) float32 in [-0.3804, -0.2784]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×128, `blur` ×64, `gaussian_noise` ×64, `jpeg` ×64, `color_jitter` ×23, `hflip` ×22, `color_jitter_pt` ×17, `hue` ×17 … (12 functions)
- `7.94 s` ⬅️ DDC called sample(loader, 1) → input (1, 64, 64, 3) float32 in [-0.5216, -0.451]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×130, `blur` ×65, `gaussian_noise` ×65, `jpeg` ×65, `color_jitter` ×23, `hflip` ×23, `color_jitter_pt` ×18, `hue` ×18 … (12 functions)
- `7.94 s` ⬅️ DDC called sample(loader, 2) → input (1, 64, 64, 3) float32 in [-0.1686, 0.1137]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×132, `blur` ×66, `gaussian_noise` ×66, `jpeg` ×66, `color_jitter` ×23, `hflip` ×23, `color_jitter_pt` ×18, `hue` ×18 … (12 functions)
- `7.94 s` ⬅️ DDC called sample(loader, 3) → input (1, 64, 64, 3) float32 in [-0.1059, 0.1373]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×134, `blur` ×67, `gaussian_noise` ×67, `jpeg` ×67, `color_jitter` ×24, `hflip` ×23, `color_jitter_pt` ×18, `hue` ×18 … (12 functions)
- `7.94 s` ⬅️ DDC called sample(loader, 4) → input (1, 64, 64, 3) float32 in [-0.1137, 0.0275]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×136, `blur` ×68, `gaussian_noise` ×68, `jpeg` ×68, `color_jitter` ×24, `hflip` ×24, `color_jitter_pt` ×18, `hue` ×18 … (12 functions)
- `7.94 s` ⬅️ DDC called sample(loader, 5) → input (1, 64, 64, 3) float32 in [-0.0667, -0.0039]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×138, `blur` ×69, `gaussian_noise` ×69, `jpeg` ×69, `color_jitter` ×24, `hflip` ×24, `color_jitter_pt` ×18, `hue` ×18 … (12 functions)
- `7.94 s` ⬅️ DDC called sample(loader, 6) → input (1, 64, 64, 3) float32 in [-0.098, 0.0039]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×140, `blur` ×70, `gaussian_noise` ×70, `jpeg` ×70, `hflip` ×25, `color_jitter` ×24, `color_jitter_pt` ×18, `hue` ×18 … (12 functions)
- `7.94 s` ⬅️ DDC called sample(loader, 7) → input (1, 64, 64, 3) float32 in [-0.3725, -0.2078]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×142, `blur` ×71, `gaussian_noise` ×71, `jpeg` ×71, `hflip` ×25, `color_jitter` ×24, `color_jitter_pt` ×19, `hue` ×19 … (12 functions)
- `7.94 s` 🔎 run 1: fingerprint of the 8 items delivered: 2b3fd3666fda1722
- `7.94 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `7.95 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → FFHQDegradationDataset with 128 item(s) (0.00 s)
- `7.95 s` ⬅️ DDC called sample(loader, 0) → input (1, 64, 64, 3) float32 in [-0.3804, -0.2784]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×144, `blur` ×72, `gaussian_noise` ×72, `jpeg` ×72, `color_jitter` ×25, `hflip` ×25, `color_jitter_pt` ×20, `hue` ×20 … (12 functions)
- `7.95 s` ⬅️ DDC called sample(loader, 1) → input (1, 64, 64, 3) float32 in [-0.5216, -0.451]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×146, `blur` ×73, `gaussian_noise` ×73, `jpeg` ×73, `hflip` ×26, `color_jitter` ×25, `color_jitter_pt` ×21, `hue` ×21 … (12 functions)
- `7.95 s` ⬅️ DDC called sample(loader, 2) → input (1, 64, 64, 3) float32 in [-0.1686, 0.1137]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×148, `blur` ×74, `gaussian_noise` ×74, `jpeg` ×74, `hflip` ×26, `color_jitter` ×25, `color_jitter_pt` ×21, `hue` ×21 … (12 functions)
- `7.95 s` ⬅️ DDC called sample(loader, 3) → input (1, 64, 64, 3) float32 in [-0.1059, 0.1373]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×150, `blur` ×75, `gaussian_noise` ×75, `jpeg` ×75, `color_jitter` ×26, `hflip` ×26, `color_jitter_pt` ×21, `hue` ×21 … (12 functions)
- `7.95 s` ⬅️ DDC called sample(loader, 4) → input (1, 64, 64, 3) float32 in [-0.1137, 0.0275]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×152, `blur` ×76, `gaussian_noise` ×76, `jpeg` ×76, `hflip` ×27, `color_jitter` ×26, `color_jitter_pt` ×21, `hue` ×21 … (12 functions)
- `7.95 s` ⬅️ DDC called sample(loader, 5) → input (1, 64, 64, 3) float32 in [-0.0667, -0.0039]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×154, `blur` ×77, `gaussian_noise` ×77, `jpeg` ×77, `hflip` ×27, `color_jitter` ×26, `color_jitter_pt` ×21, `hue` ×21 … (12 functions)
- `7.95 s` ⬅️ DDC called sample(loader, 6) → input (1, 64, 64, 3) float32 in [-0.098, 0.0039]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×156, `blur` ×78, `gaussian_noise` ×78, `jpeg` ×78, `hflip` ×28, `color_jitter` ×26, `color_jitter_pt` ×21, `hue` ×21 … (12 functions)
- `7.95 s` ⬅️ DDC called sample(loader, 7) → input (1, 64, 64, 3) float32 in [-0.3725, -0.2078]; GT (1, 64, 64, 3) float32 in [-1, 1] (0.00 s)
  - operations recorded: `resize` ×158, `blur` ×79, `gaussian_noise` ×79, `jpeg` ×79, `hflip` ×28, `color_jitter` ×26, `color_jitter_pt` ×22, `hue` ×22 … (12 functions)
- `7.95 s` 🔎 run 2: fingerprint of the 8 items delivered: 2b3fd3666fda1722
- `7.95 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

<a id="step-7"></a>
## 7. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. patch = 512 (from studies/loaders/gfpgan/contract.yml).

- `7.97 s` ❌ FAIL · requirement:patch: patch: declared 512 (studies/loaders/gfpgan/contract.yml); stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [854, 480] delivered [854, 480]

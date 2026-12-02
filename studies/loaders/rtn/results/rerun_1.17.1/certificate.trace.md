# What DDC did, step by step: RTN

Run with `python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter --adapter-args '{"name": "RTN", "repo": "/home/DATA/laura/02ImproveData/ddc_wizard_projects/Bringing-Old-Films-Back-to-Life", "channels": 3, "texture_bank": "/home/DATA/laura/02ImproveData/zMambaOFR/noise_data"}' --contract studies/loaders/rtn/contract.yml --out studies/loaders/rtn/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 7 steps in 18.2 s: DDC wrote 50 fixture(s), called your loader's `build` 26 time(s) and `sample` 65 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 3 | [Profile · content scale](#step-3) | 40 | 20 | 20 |  |
| 4 | [Profile · frame window](#step-4) | 2 | 1 | 8 |  |
| 5 | [Profile · input source](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · same items twice](#step-6) | 2 | 2 | 16 |  |
| 7 | [Requirements judged on the profile](#step-7) | 0 | 0 | 0 | ❌ FAIL `requirement:window`, ❌ FAIL `requirement:operator_order` |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `0.92 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.28 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpg9t2zev4/s/GT/clip_000`
- `1.65 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpg9t2zev4/s/LQ/clip_000`
- `1.65 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.65 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (1.00 s)
- `2.75 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-0.9216, 0.6941]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `2.75 s` 🔎 input: one frame [64, 64, 3], 5 frame(s), values from -0.247 to 0.639, 3 channel(s), channels identical
- `2.75 s` 🔎 GT: one frame [64, 64, 3], 5 frame(s), values from -1.0 to 1.0, 3 channel(s), channels identical

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.75 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.76 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmpg9t2zev4/o/GT/clip_000`
- `2.77 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmpg9t2zev4/o/LQ/clip_000`
- `2.77 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.77 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `2.85 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 0.898]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.07 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `2.85 s` 🔎 draw 1: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `2.92 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [-0.1451, 0.4039]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.07 s)
  - frames the loader says it selected: `[90, 91, 92, 93, 94]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `2.92 s` 🔎 draw 2: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `2.98 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [-1, 0.9529]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.06 s)
  - frames the loader says it selected: `[0, 1, 2, 3, 4]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `2.98 s` 🔎 draw 3: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `3.04 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [-0.8039, 0.9843]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.05 s)
  - frames the loader says it selected: `[1, 2, 3, 4, 5]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `3.04 s` 🔎 draw 4: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `3.10 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [-0.9216, 0.8353]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.06 s)
  - frames the loader says it selected: `[2, 3, 4, 5, 6]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `3.10 s` 🔎 draw 5: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `3.15 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [-0.2157, 0.5137]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.05 s)
  - frames the loader says it selected: `[3, 4, 5, 6, 7]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `3.15 s` 🔎 draw 6: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `3.23 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [-0.8745, 0.851]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.08 s)
  - frames the loader says it selected: `[4, 5, 6, 7, 8]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `3.23 s` 🔎 draw 7: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `3.41 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [-0.3725, 0.2706]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.17 s)
  - frames the loader says it selected: `[5, 6, 7, 8, 9]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `3.41 s` 🔎 draw 8: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `3.51 s` ⬅️ DDC called sample(loader, 8) → input (5, 3, 64, 64) float32 in [-0.8745, 0.8588]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.10 s)
  - frames the loader says it selected: `[6, 7, 8, 9, 10]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `3.51 s` 🔎 draw 9: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `3.56 s` ⬅️ DDC called sample(loader, 9) → input (5, 3, 64, 64) float32 in [-1, 0.3647]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.05 s)
  - frames the loader says it selected: `[7, 8, 9, 10, 11]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `3.56 s` 🔎 draw 10: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `3.62 s` ⬅️ DDC called sample(loader, 10) → input (5, 3, 64, 64) float32 in [-0.9843, 0.5216]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.06 s)
  - frames the loader says it selected: `[8, 9, 10, 11, 12]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `3.62 s` 🔎 draw 11: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `3.71 s` ⬅️ DDC called sample(loader, 11) → input (5, 3, 64, 64) float32 in [-0.2549, 0.9451]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.09 s)
  - frames the loader says it selected: `[9, 10, 11, 12, 13]`
  - operations recorded: `sharpen` ×5, `blur` ×5, `downsample` ×5, `noise` ×5, `jpeg` ×5, `color_jitter` ×5
- `3.71 s` 🔎 draw 12: operations in this order: sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter
- `3.71 s` 📝 profile, operators: every draw realised the same order

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `3.71 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.12 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpg9t2zev4/c/w169_6/GT/clip_000`
- `4.54 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpg9t2zev4/c/w169_6/LQ/clip_000`
- `4.55 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.55 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `4.65 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×10, `blur` ×10, `downsample` ×10, `noise` ×10, `jpeg` ×10, `color_jitter` ×10
- `4.95 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpg9t2zev4/c/w169_12/GT/clip_000`
- `5.25 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpg9t2zev4/c/w169_12/LQ/clip_000`
- `5.25 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.25 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `5.35 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×15, `blur` ×15, `downsample` ×15, `noise` ×15, `jpeg` ×15, `color_jitter` ×15
- `5.58 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpg9t2zev4/c/w169_24/GT/clip_000`
- `5.82 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpg9t2zev4/c/w169_24/LQ/clip_000`
- `5.82 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.82 s` ➡️ DDC called build(gt_root=…/w169_24/GT, lq_root=…/w169_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `5.91 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×20, `blur` ×20, `downsample` ×20, `noise` ×20, `jpeg` ×20, `color_jitter` ×20
- `6.11 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpg9t2zev4/c/w169_40/GT/clip_000`
- `6.32 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpg9t2zev4/c/w169_40/LQ/clip_000`
- `6.32 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `6.32 s` ➡️ DDC called build(gt_root=…/w169_40/GT, lq_root=…/w169_40/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `6.41 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×25, `blur` ×25, `downsample` ×25, `noise` ×25, `jpeg` ×25, `color_jitter` ×25
- `6.72 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpg9t2zev4/c/w43_6/GT/clip_000`
- `7.04 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpg9t2zev4/c/w43_6/LQ/clip_000`
- `7.04 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `7.04 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `7.14 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 0.9216]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×30, `blur` ×30, `downsample` ×30, `noise` ×30, `jpeg` ×30, `color_jitter` ×30
- `7.36 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpg9t2zev4/c/w43_12/GT/clip_000`
- `7.58 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpg9t2zev4/c/w43_12/LQ/clip_000`
- `7.58 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `7.59 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `7.68 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×35, `blur` ×35, `downsample` ×35, `noise` ×35, `jpeg` ×35, `color_jitter` ×35
- `7.85 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpg9t2zev4/c/w43_24/GT/clip_000`
- `8.03 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpg9t2zev4/c/w43_24/LQ/clip_000`
- `8.03 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `8.03 s` ➡️ DDC called build(gt_root=…/w43_24/GT, lq_root=…/w43_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `8.12 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×40, `blur` ×40, `downsample` ×40, `noise` ×40, `jpeg` ×40, `color_jitter` ×40
- `8.27 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpg9t2zev4/c/w43_40/GT/clip_000`
- `8.42 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpg9t2zev4/c/w43_40/LQ/clip_000`
- `8.43 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `8.43 s` ➡️ DDC called build(gt_root=…/w43_40/GT, lq_root=…/w43_40/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `8.52 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×45, `blur` ×45, `downsample` ×45, `noise` ×45, `jpeg` ×45, `color_jitter` ×45
- `8.77 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpg9t2zev4/c/w11_6/GT/clip_000`
- `9.02 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpg9t2zev4/c/w11_6/LQ/clip_000`
- `9.02 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.03 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `9.12 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-0.9686, 0.9843]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×50, `blur` ×50, `downsample` ×50, `noise` ×50, `jpeg` ×50, `color_jitter` ×50
- `9.29 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpg9t2zev4/c/w11_12/GT/clip_000`
- `9.46 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpg9t2zev4/c/w11_12/LQ/clip_000`
- `9.46 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.46 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `9.55 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×55, `blur` ×55, `downsample` ×55, `noise` ×55, `jpeg` ×55, `color_jitter` ×55
- `9.69 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpg9t2zev4/c/w11_24/GT/clip_000`
- `9.82 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpg9t2zev4/c/w11_24/LQ/clip_000`
- `9.83 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.83 s` ➡️ DDC called build(gt_root=…/w11_24/GT, lq_root=…/w11_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `9.91 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×60, `blur` ×60, `downsample` ×60, `noise` ×60, `jpeg` ×60, `color_jitter` ×60
- `10.03 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpg9t2zev4/c/w11_40/GT/clip_000`
- `10.14 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpg9t2zev4/c/w11_40/LQ/clip_000`
- `10.14 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.15 s` ➡️ DDC called build(gt_root=…/w11_40/GT, lq_root=…/w11_40/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `10.23 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×65, `blur` ×65, `downsample` ×65, `noise` ×65, `jpeg` ×65, `color_jitter` ×65
- `10.56 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpg9t2zev4/c/w34_6/GT/clip_000`
- `10.90 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpg9t2zev4/c/w34_6/LQ/clip_000`
- `10.90 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `10.90 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `11.00 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 0.6471]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×70, `blur` ×70, `downsample` ×70, `noise` ×70, `jpeg` ×70, `color_jitter` ×70
- `11.22 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpg9t2zev4/c/w34_12/GT/clip_000`
- `11.44 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpg9t2zev4/c/w34_12/LQ/clip_000`
- `11.44 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `11.45 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `11.54 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×75, `blur` ×75, `downsample` ×75, `noise` ×75, `jpeg` ×75, `color_jitter` ×75
- `11.71 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpg9t2zev4/c/w34_24/GT/clip_000`
- `11.89 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpg9t2zev4/c/w34_24/LQ/clip_000`
- `11.89 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `11.89 s` ➡️ DDC called build(gt_root=…/w34_24/GT, lq_root=…/w34_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `11.98 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×80, `blur` ×80, `downsample` ×80, `noise` ×80, `jpeg` ×80, `color_jitter` ×80
- `12.14 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpg9t2zev4/c/w34_40/GT/clip_000`
- `12.29 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpg9t2zev4/c/w34_40/LQ/clip_000`
- `12.29 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `12.30 s` ➡️ DDC called build(gt_root=…/w34_40/GT, lq_root=…/w34_40/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `12.39 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×85, `blur` ×85, `downsample` ×85, `noise` ×85, `jpeg` ×85, `color_jitter` ×85
- `12.83 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpg9t2zev4/c/w916_6/GT/clip_000`
- `13.27 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpg9t2zev4/c/w916_6/LQ/clip_000`
- `13.27 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.27 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `13.37 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 0.6471]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×90, `blur` ×90, `downsample` ×90, `noise` ×90, `jpeg` ×90, `color_jitter` ×90
- `13.66 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpg9t2zev4/c/w916_12/GT/clip_000`
- `13.96 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpg9t2zev4/c/w916_12/LQ/clip_000`
- `13.97 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.97 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `14.06 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-0.9922, 0.9529]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×95, `blur` ×95, `downsample` ×95, `noise` ×95, `jpeg` ×95, `color_jitter` ×95
- `14.30 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpg9t2zev4/c/w916_24/GT/clip_000`
- `14.56 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpg9t2zev4/c/w916_24/LQ/clip_000`
- `14.56 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `14.56 s` ➡️ DDC called build(gt_root=…/w916_24/GT, lq_root=…/w916_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `14.66 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×100, `blur` ×100, `downsample` ×100, `noise` ×100, `jpeg` ×100, `color_jitter` ×100
- `14.87 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpg9t2zev4/c/w916_40/GT/clip_000`
- `15.07 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpg9t2zev4/c/w916_40/LQ/clip_000`
- `15.07 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `15.08 s` ➡️ DDC called build(gt_root=…/w916_40/GT, lq_root=…/w916_40/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 100 item(s) (0.00 s)
- `15.17 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, 1]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.09 s)
  - frames the loader says it selected: `[53, 54, 55, 56, 57]`
  - operations recorded: `sharpen` ×105, `blur` ×105, `downsample` ×105, `noise` ×105, `jpeg` ×105, `color_jitter` ×105
- `15.17 s` 📝 profile, content: no probe delivered a tile large enough, or a pattern fine enough, for a period to be read on both axes; nothing is claimed rather than something the measurement cannot support

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `15.17 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `15.17 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpg9t2zev4/w/GT/clip_000`
- `15.17 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpg9t2zev4/w/LQ/clip_000`
- `15.17 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `15.18 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 128 item(s) (0.00 s)
- `15.28 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, -0.6157]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[97, 98, 99, 100, 101]`
  - operations recorded: `sharpen` ×110, `blur` ×110, `downsample` ×110, `noise` ×110, `jpeg` ×110, `color_jitter` ×110
- `15.28 s` 🔎 draw 1: DDC read the frame numbers [0, 1, 2, 3, 4] in the delivered frames
- `15.32 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [-1, -0.8745]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[31, 32, 33, 34, 35]`
  - operations recorded: `sharpen` ×115, `blur` ×115, `downsample` ×115, `noise` ×115, `jpeg` ×115, `color_jitter` ×115
- `15.32 s` 🔎 draw 2: DDC read the frame numbers [0, 1, 2, 3, 4] in the delivered frames
- `15.40 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [-1, -0.2706]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[0, 1, 2, 3, 4]`
  - operations recorded: `sharpen` ×120, `blur` ×120, `downsample` ×120, `noise` ×120, `jpeg` ×120, `color_jitter` ×120
- `15.40 s` 🔎 draw 3: DDC read the frame numbers [0, 1, 2, 3, 4] in the delivered frames
- `15.52 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [-1, 0.6784]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.12 s)
  - frames the loader says it selected: `[1, 2, 3, 4, 5]`
  - operations recorded: `sharpen` ×125, `blur` ×125, `downsample` ×125, `noise` ×125, `jpeg` ×125, `color_jitter` ×125
- `15.52 s` 🔎 draw 4: DDC read the frame numbers [0, 1, 2, 3, 4] in the delivered frames
- `15.55 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [-0.9843, 0.4745]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[2, 3, 4, 5, 6]`
  - operations recorded: `sharpen` ×130, `blur` ×130, `downsample` ×130, `noise` ×130, `jpeg` ×130, `color_jitter` ×130
- `15.55 s` 🔎 draw 5: DDC read the frame numbers [0, 1, 2, 3, 4] in the delivered frames
- `15.70 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [-1, 0.5922]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.15 s)
  - frames the loader says it selected: `[3, 4, 5, 6, 7]`
  - operations recorded: `sharpen` ×135, `blur` ×135, `downsample` ×135, `noise` ×135, `jpeg` ×135, `color_jitter` ×135
- `15.71 s` 🔎 draw 6: DDC read the frame numbers [0, 1, 2, 3, 4] in the delivered frames
- `15.82 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [-1, -0.5529]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.12 s)
  - frames the loader says it selected: `[4, 5, 6, 7, 8]`
  - operations recorded: `sharpen` ×140, `blur` ×140, `downsample` ×140, `noise` ×140, `jpeg` ×140, `color_jitter` ×140
- `15.82 s` 🔎 draw 7: DDC read the frame numbers [0, 1, 2, 3, 4] in the delivered frames
- `15.93 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [-1, 0.6784]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.11 s)
  - frames the loader says it selected: `[5, 6, 7, 8, 9]`
  - operations recorded: `sharpen` ×145, `blur` ×145, `downsample` ×145, `noise` ×145, `jpeg` ×145, `color_jitter` ×145
- `15.93 s` 🔎 draw 8: DDC read the frame numbers [0, 1, 2, 3, 4] in the delivered frames
- `15.93 s` 📝 profile, window: 5 frame(s) per item; the same window in all 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `15.93 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `15.94 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpg9t2zev4/i/GT/clip_000`
- `15.95 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpg9t2zev4/i/LQ/clip_000`
- `15.95 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `15.96 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → Film_dataset_1 with 128 item(s) (0.00 s)
- `16.05 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-0.7569, 0.3569]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.10 s)
  - frames the loader says it selected: `[97, 98, 99, 100, 101]`
  - operations recorded: `sharpen` ×150, `blur` ×150, `downsample` ×150, `noise` ×150, `jpeg` ×150, `color_jitter` ×150
- `16.05 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.09 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [-0.3333, 0.1765]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.04 s)
  - frames the loader says it selected: `[31, 32, 33, 34, 35]`
  - operations recorded: `sharpen` ×155, `blur` ×155, `downsample` ×155, `noise` ×155, `jpeg` ×155, `color_jitter` ×155
- `16.09 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.17 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [-0.8275, 0.4431]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.08 s)
  - frames the loader says it selected: `[0, 1, 2, 3, 4]`
  - operations recorded: `sharpen` ×160, `blur` ×160, `downsample` ×160, `noise` ×160, `jpeg` ×160, `color_jitter` ×160
- `16.18 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.29 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [-0.5294, 0.9451]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.12 s)
  - frames the loader says it selected: `[1, 2, 3, 4, 5]`
  - operations recorded: `sharpen` ×165, `blur` ×165, `downsample` ×165, `noise` ×165, `jpeg` ×165, `color_jitter` ×165
- `16.29 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.32 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0.0039, 0.9529]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.03 s)
  - frames the loader says it selected: `[2, 3, 4, 5, 6]`
  - operations recorded: `sharpen` ×170, `blur` ×170, `downsample` ×170, `noise` ×170, `jpeg` ×170, `color_jitter` ×170
- `16.32 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.48 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [-0.1765, 0.6706]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.15 s)
  - frames the loader says it selected: `[3, 4, 5, 6, 7]`
  - operations recorded: `sharpen` ×175, `blur` ×175, `downsample` ×175, `noise` ×175, `jpeg` ×175, `color_jitter` ×175
- `16.48 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.60 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [-0.6549, 0.3725]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.12 s)
  - frames the loader says it selected: `[4, 5, 6, 7, 8]`
  - operations recorded: `sharpen` ×180, `blur` ×180, `downsample` ×180, `noise` ×180, `jpeg` ×180, `color_jitter` ×180
- `16.60 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.70 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [-0.2, 1]; GT (5, 3, 64, 64) float32 in [0.0039, 0.0039] (0.11 s)
  - frames the loader says it selected: `[5, 6, 7, 8, 9]`
  - operations recorded: `sharpen` ×185, `blur` ×185, `downsample` ×185, `noise` ×185, `jpeg` ×185, `color_jitter` ×185
- `16.70 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.70 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `16.71 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpg9t2zev4/r/GT/clip_000`
- `16.71 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpg9t2zev4/r/LQ/clip_000`
- `16.71 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.71 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.71 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 128 item(s) (0.00 s)
- `16.81 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, -0.6157]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[97, 98, 99, 100, 101]`
  - operations recorded: `sharpen` ×190, `blur` ×190, `downsample` ×190, `noise` ×190, `jpeg` ×190, `color_jitter` ×190
- `16.85 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [-1, -0.898]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[31, 32, 33, 34, 35]`
  - operations recorded: `sharpen` ×195, `blur` ×195, `downsample` ×195, `noise` ×195, `jpeg` ×195, `color_jitter` ×195
- `16.93 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [-1, -0.2471]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[0, 1, 2, 3, 4]`
  - operations recorded: `sharpen` ×200, `blur` ×200, `downsample` ×200, `noise` ×200, `jpeg` ×200, `color_jitter` ×200
- `17.05 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [-1, 0.9843]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.12 s)
  - frames the loader says it selected: `[1, 2, 3, 4, 5]`
  - operations recorded: `sharpen` ×205, `blur` ×205, `downsample` ×205, `noise` ×205, `jpeg` ×205, `color_jitter` ×205
- `17.08 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [-0.9843, 0.4275]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[2, 3, 4, 5, 6]`
  - operations recorded: `sharpen` ×210, `blur` ×210, `downsample` ×210, `noise` ×210, `jpeg` ×210, `color_jitter` ×210
- `17.23 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [-1, 0.5922]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.15 s)
  - frames the loader says it selected: `[3, 4, 5, 6, 7]`
  - operations recorded: `sharpen` ×215, `blur` ×215, `downsample` ×215, `noise` ×215, `jpeg` ×215, `color_jitter` ×215
- `17.35 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [-1, -0.5922]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.12 s)
  - frames the loader says it selected: `[4, 5, 6, 7, 8]`
  - operations recorded: `sharpen` ×220, `blur` ×220, `downsample` ×220, `noise` ×220, `jpeg` ×220, `color_jitter` ×220
- `17.46 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [-1, 0.4039]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.11 s)
  - frames the loader says it selected: `[5, 6, 7, 8, 9]`
  - operations recorded: `sharpen` ×225, `blur` ×225, `downsample` ×225, `noise` ×225, `jpeg` ×225, `color_jitter` ×225
- `17.46 s` 🔎 run 1: fingerprint of the 8 items delivered: 782625bc9b456eda
- `17.46 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `17.46 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `17.46 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → Film_dataset_1 with 128 item(s) (0.00 s)
- `17.57 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [-1, -0.6157]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.10 s)
  - frames the loader says it selected: `[97, 98, 99, 100, 101]`
  - operations recorded: `sharpen` ×230, `blur` ×230, `downsample` ×230, `noise` ×230, `jpeg` ×230, `color_jitter` ×230
- `17.61 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [-1, -0.9137]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.04 s)
  - frames the loader says it selected: `[31, 32, 33, 34, 35]`
  - operations recorded: `sharpen` ×235, `blur` ×235, `downsample` ×235, `noise` ×235, `jpeg` ×235, `color_jitter` ×235
- `17.69 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [-1, -0.2706]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.08 s)
  - frames the loader says it selected: `[0, 1, 2, 3, 4]`
  - operations recorded: `sharpen` ×240, `blur` ×240, `downsample` ×240, `noise` ×240, `jpeg` ×240, `color_jitter` ×240
- `17.80 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [-1, 0.7961]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.12 s)
  - frames the loader says it selected: `[1, 2, 3, 4, 5]`
  - operations recorded: `sharpen` ×245, `blur` ×245, `downsample` ×245, `noise` ×245, `jpeg` ×245, `color_jitter` ×245
- `17.83 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [-0.9922, 0.2941]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.03 s)
  - frames the loader says it selected: `[2, 3, 4, 5, 6]`
  - operations recorded: `sharpen` ×250, `blur` ×250, `downsample` ×250, `noise` ×250, `jpeg` ×250, `color_jitter` ×250
- `17.98 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [-1, 0.498]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.15 s)
  - frames the loader says it selected: `[3, 4, 5, 6, 7]`
  - operations recorded: `sharpen` ×255, `blur` ×255, `downsample` ×255, `noise` ×255, `jpeg` ×255, `color_jitter` ×255
- `18.10 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [-1, -0.6]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.12 s)
  - frames the loader says it selected: `[4, 5, 6, 7, 8]`
  - operations recorded: `sharpen` ×260, `blur` ×260, `downsample` ×260, `noise` ×260, `jpeg` ×260, `color_jitter` ×260
- `18.21 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [-1, 0.6784]; GT (5, 3, 64, 64) float32 in [-1, 1] (0.11 s)
  - frames the loader says it selected: `[5, 6, 7, 8, 9]`
  - operations recorded: `sharpen` ×265, `blur` ×265, `downsample` ×265, `noise` ×265, `jpeg` ×265, `color_jitter` ×265
- `18.21 s` 🔎 run 2: fingerprint of the 8 items delivered: e2c11747c09156fd
- `18.21 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back different: something in the loader draws at random outside the generators DDC fixes
- `18.24 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back different: something in the loader draws at random outside the generators DDC fixes; probable cause: albumentations, which keeps a random generator of its own, loaded by the loader (its calls were not recorded)

<a id="step-7"></a>
## 7. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. window = 'moves' (from studies/loaders/rtn/contract.yml); operator_order = 'random' (from studies/loaders/rtn/contract.yml).

- `18.24 s` ❌ FAIL · requirement:window: window: declared 'moves' (studies/loaders/rtn/contract.yml); 5 frame(s) per item; the same window in all 8 draws
- `18.24 s` ❌ FAIL · requirement:operator_order: operator_order: declared 'random' (studies/loaders/rtn/contract.yml); every draw realised the same order

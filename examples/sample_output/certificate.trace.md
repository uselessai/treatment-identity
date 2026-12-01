# What DDC did, step by step: toy_project.ClipDataset

Run with `python 02_check.py`, from `<treatment-identity>/examples`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.0 (git bce58e162ed5). 9 steps in 5.7 s: DDC wrote 22 fixture(s), called your loader's `build` 11 time(s) and `sample` 72 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 2 | [Profile · operations](#step-2) | 0 | 0 | 0 |  |
| 3 | [Profile · content scale](#step-3) | 10 | 5 | 45 |  |
| 4 | [Profile · frame window](#step-4) | 2 | 1 | 8 |  |
| 5 | [Profile · input source](#step-5) | 2 | 1 | 8 |  |
| 6 | [Requirements judged on the profile](#step-6) | 0 | 0 | 0 | ✅ PASS `requirement:frames`, ✅ PASS `requirement:window`, ✅ PASS `requirement:input`, ✅ PASS `requirement:content`, ✅ PASS `requirement:value_range`, ✅ PASS `requirement:channels` |
| 7 | [Check · temporal_window](#step-7) | 2 | 1 | 8 | ✅ PASS `temporal_window` |
| 8 | [Check · value_range](#step-8) | 2 | 1 | 1 | ✅ PASS `value_range` |
| 9 | [Check · channel_content](#step-9) | 2 | 1 | 1 | ✅ PASS `channel_content` |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `0.59 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `0.95 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp3_pvz98u/s/GT/clip_000`
- `1.30 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp3_pvz98u/s/LQ/clip_000`
- `1.31 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `1.34 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0005_lq.png) GT: ![gt](certificate.trace/0005_gt.png)
- `1.34 s` 🔎 input: one frame [128, 128, 3], 5 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `1.34 s` 🔎 GT: one frame [128, 128, 3], 5 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `1.34 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `1.34 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `1.76 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp3_pvz98u/c/w169_6/GT/clip_000`
- `2.18 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp3_pvz98u/c/w169_6/LQ/clip_000`
- `2.18 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `2.22 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
  - input: ![lq](certificate.trace/0015_lq.png) GT: ![gt](certificate.trace/0015_gt.png)
- `2.22 s` 🔎 source 480×854, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `2.25 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0017_lq.png) GT: ![gt](certificate.trace/0017_gt.png)
- `2.29 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0018_lq.png) GT: ![gt](certificate.trace/0018_gt.png)
- `2.32 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0019_lq.png) GT: ![gt](certificate.trace/0019_gt.png)
- `2.36 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0020_lq.png) GT: ![gt](certificate.trace/0020_gt.png)
- `2.39 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0021_lq.png) GT: ![gt](certificate.trace/0021_gt.png)
- `2.43 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0022_lq.png) GT: ![gt](certificate.trace/0022_gt.png)
- `2.46 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
  - input: ![lq](certificate.trace/0023_lq.png) GT: ![gt](certificate.trace/0023_gt.png)
- `2.50 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0024_lq.png) GT: ![gt](certificate.trace/0024_gt.png)
- `2.80 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp3_pvz98u/c/w43_6/GT/clip_000`
- `3.11 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp3_pvz98u/c/w43_6/LQ/clip_000`
- `3.11 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `3.14 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0028_lq.png) GT: ![gt](certificate.trace/0028_gt.png)
- `3.14 s` 🔎 source 480×640, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `3.17 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0030_lq.png) GT: ![gt](certificate.trace/0030_gt.png)
- `3.19 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0031_lq.png) GT: ![gt](certificate.trace/0031_gt.png)
- `3.22 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0032_lq.png) GT: ![gt](certificate.trace/0032_gt.png)
- `3.25 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0033_lq.png) GT: ![gt](certificate.trace/0033_gt.png)
- `3.27 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0034_lq.png) GT: ![gt](certificate.trace/0034_gt.png)
- `3.30 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0035_lq.png) GT: ![gt](certificate.trace/0035_gt.png)
- `3.32 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0036_lq.png) GT: ![gt](certificate.trace/0036_gt.png)
- `3.35 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0037_lq.png) GT: ![gt](certificate.trace/0037_gt.png)
- `3.60 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp3_pvz98u/c/w11_6/GT/clip_000`
- `3.85 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp3_pvz98u/c/w11_6/LQ/clip_000`
- `3.85 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `3.87 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
  - input: ![lq](certificate.trace/0041_lq.png) GT: ![gt](certificate.trace/0041_gt.png)
- `3.87 s` 🔎 source 480×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `3.89 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
  - input: ![lq](certificate.trace/0043_lq.png) GT: ![gt](certificate.trace/0043_gt.png)
- `3.91 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
  - input: ![lq](certificate.trace/0044_lq.png) GT: ![gt](certificate.trace/0044_gt.png)
- `3.93 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
  - input: ![lq](certificate.trace/0045_lq.png) GT: ![gt](certificate.trace/0045_gt.png)
- `3.95 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
  - input: ![lq](certificate.trace/0046_lq.png) GT: ![gt](certificate.trace/0046_gt.png)
- `3.97 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
  - input: ![lq](certificate.trace/0047_lq.png) GT: ![gt](certificate.trace/0047_gt.png)
- `3.99 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
  - input: ![lq](certificate.trace/0048_lq.png) GT: ![gt](certificate.trace/0048_gt.png)
- `4.01 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
  - input: ![lq](certificate.trace/0049_lq.png) GT: ![gt](certificate.trace/0049_gt.png)
- `4.03 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
  - input: ![lq](certificate.trace/0050_lq.png) GT: ![gt](certificate.trace/0050_gt.png)
- `4.35 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp3_pvz98u/c/w34_6/GT/clip_000`
- `4.67 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp3_pvz98u/c/w34_6/LQ/clip_000`
- `4.68 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `4.70 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0054_lq.png) GT: ![gt](certificate.trace/0054_gt.png)
- `4.70 s` 🔎 source 640×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `4.73 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0056_lq.png) GT: ![gt](certificate.trace/0056_gt.png)
- `4.75 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0057_lq.png) GT: ![gt](certificate.trace/0057_gt.png)
- `4.78 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0058_lq.png) GT: ![gt](certificate.trace/0058_gt.png)
- `4.81 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0059_lq.png) GT: ![gt](certificate.trace/0059_gt.png)
- `4.83 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0060_lq.png) GT: ![gt](certificate.trace/0060_gt.png)
- `4.86 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0061_lq.png) GT: ![gt](certificate.trace/0061_gt.png)
- `4.89 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0062_lq.png) GT: ![gt](certificate.trace/0062_gt.png)
- `4.91 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0063_lq.png) GT: ![gt](certificate.trace/0063_gt.png)
- `5.35 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp3_pvz98u/c/w916_6/GT/clip_000`
- `5.77 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp3_pvz98u/c/w916_6/LQ/clip_000`
- `5.78 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `5.82 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
  - input: ![lq](certificate.trace/0067_lq.png) GT: ![gt](certificate.trace/0067_gt.png)
- `5.82 s` 🔎 source 854×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `5.85 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0069_lq.png) GT: ![gt](certificate.trace/0069_gt.png)
- `5.88 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0070_lq.png) GT: ![gt](certificate.trace/0070_gt.png)
- `5.92 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
  - input: ![lq](certificate.trace/0071_lq.png) GT: ![gt](certificate.trace/0071_gt.png)
- `5.96 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
  - input: ![lq](certificate.trace/0072_lq.png) GT: ![gt](certificate.trace/0072_gt.png)
- `5.99 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0073_lq.png) GT: ![gt](certificate.trace/0073_gt.png)
- `6.03 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
  - input: ![lq](certificate.trace/0074_lq.png) GT: ![gt](certificate.trace/0074_gt.png)
- `6.06 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0075_lq.png) GT: ![gt](certificate.trace/0075_gt.png)
- `6.09 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
  - input: ![lq](certificate.trace/0076_lq.png) GT: ![gt](certificate.trace/0076_gt.png)
- `6.14 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `6.14 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `6.14 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp3_pvz98u/w/GT/clip_000`
- `6.14 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp3_pvz98u/w/LQ/clip_000`
- `6.14 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `6.15 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0083_lq.png) GT: ![gt](certificate.trace/0083_gt.png)
- `6.15 s` 🔎 draw 1: DDC read the frame numbers [108, 109, 110, 111, 112] in the delivered frames
- `6.15 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0085_lq.png) GT: ![gt](certificate.trace/0085_gt.png)
- `6.15 s` 🔎 draw 2: DDC read the frame numbers [123, 124, 125, 126, 127] in the delivered frames
- `6.15 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0087_lq.png) GT: ![gt](certificate.trace/0087_gt.png)
- `6.15 s` 🔎 draw 3: DDC read the frame numbers [106, 107, 108, 109, 110] in the delivered frames
- `6.15 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0089_lq.png) GT: ![gt](certificate.trace/0089_gt.png)
- `6.15 s` 🔎 draw 4: DDC read the frame numbers [114, 115, 116, 117, 118] in the delivered frames
- `6.15 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0091_lq.png) GT: ![gt](certificate.trace/0091_gt.png)
- `6.15 s` 🔎 draw 5: DDC read the frame numbers [96, 97, 98, 99, 100] in the delivered frames
- `6.15 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0093_lq.png) GT: ![gt](certificate.trace/0093_gt.png)
- `6.16 s` 🔎 draw 6: DDC read the frame numbers [68, 69, 70, 71, 72] in the delivered frames
- `6.16 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0095_lq.png) GT: ![gt](certificate.trace/0095_gt.png)
- `6.16 s` 🔎 draw 7: DDC read the frame numbers [9, 10, 11, 12, 13] in the delivered frames
- `6.16 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0097_lq.png) GT: ![gt](certificate.trace/0097_gt.png)
- `6.16 s` 🔎 draw 8: DDC read the frame numbers [45, 46, 47, 48, 49] in the delivered frames
- `6.16 s` 📝 profile, window: 5 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `6.16 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `6.17 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp3_pvz98u/i/GT/clip_000`
- `6.18 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp3_pvz98u/i/LQ/clip_000`
- `6.18 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `6.18 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - input: ![lq](certificate.trace/0105_lq.png) GT: ![gt](certificate.trace/0105_gt.png)
- `6.18 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `6.18 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - input: ![lq](certificate.trace/0107_lq.png) GT: ![gt](certificate.trace/0107_gt.png)
- `6.18 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `6.19 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - input: ![lq](certificate.trace/0109_lq.png) GT: ![gt](certificate.trace/0109_gt.png)
- `6.19 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `6.19 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - input: ![lq](certificate.trace/0111_lq.png) GT: ![gt](certificate.trace/0111_gt.png)
- `6.19 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `6.19 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - input: ![lq](certificate.trace/0113_lq.png) GT: ![gt](certificate.trace/0113_gt.png)
- `6.19 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `6.20 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - input: ![lq](certificate.trace/0115_lq.png) GT: ![gt](certificate.trace/0115_gt.png)
- `6.20 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `6.20 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - input: ![lq](certificate.trace/0117_lq.png) GT: ![gt](certificate.trace/0117_gt.png)
- `6.20 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `6.20 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
  - input: ![lq](certificate.trace/0119_lq.png) GT: ![gt](certificate.trace/0119_gt.png)
- `6.20 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `6.20 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-6"></a>
## 6. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. frames = 5 (from contract.yml); window = 'moves' (from contract.yml); input = 'stored' (from contract.yml); content = 'crop' (from contract.yml); value_range = [0, 1] (from contract.yml); channels = 3 (from contract.yml).

- `6.22 s` ✅ PASS · requirement:frames: frames: declared 5 (contract.yml); 5 frame(s) per item
- `6.22 s` ✅ PASS · requirement:window: window: declared 'moves' (contract.yml); 5 frame(s) per item; 8 distinct windows over 8 draws
- `6.22 s` ✅ PASS · requirement:input: input: declared 'stored' (contract.yml); the stored checkerboard was delivered in all 8 draws
- `6.22 s` ✅ PASS · requirement:content: content: declared 'crop' (contract.yml); the content arrives at its original scale: the loader crops it or passes it through whole
- `6.22 s` ✅ PASS · requirement:value_range: value_range: declared [0, 1] (contract.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]}
- `6.22 s` ✅ PASS · requirement:channels: channels: declared 3 (contract.yml); 3 channel(s)

<a id="step-7"></a>
## 7. Check · temporal_window

- `6.22 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 32 frame(s) of 64×64 px — `/tmp/ddc_example_u2e5aqap/g2/GT/clip_000`
- `6.22 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 32 frame(s) of 64×64 px — `/tmp/ddc_example_u2e5aqap/g2/LQ/clip_000`
- `6.22 s` ➡️ DDC called build(gt_root=…/g2/GT, lq_root=…/g2/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `6.22 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `6.22 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0134_lq.png) GT: ![gt](certificate.trace/0134_gt.png)
- `6.23 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0135_lq.png) GT: ![gt](certificate.trace/0135_gt.png)
- `6.23 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0136_lq.png) GT: ![gt](certificate.trace/0136_gt.png)
- `6.23 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0137_lq.png) GT: ![gt](certificate.trace/0137_gt.png)
- `6.23 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0138_lq.png) GT: ![gt](certificate.trace/0138_gt.png)
- `6.23 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0139_lq.png) GT: ![gt](certificate.trace/0139_gt.png)
- `6.23 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0140_lq.png) GT: ![gt](certificate.trace/0140_gt.png)
- `6.24 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0141_lq.png) GT: ![gt](certificate.trace/0141_gt.png)
- `6.24 s` ✅ PASS · temporal_window: 7 distinct windows; 24/32 frames (75.0% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set

<a id="step-8"></a>
## 8. Check · value_range

- `6.24 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 16 frame(s) of 64×64 px — `/tmp/ddc_example_u2e5aqap/g6_range/content/GT/clip_000`
- `6.24 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 16 frame(s) of 64×64 px — `/tmp/ddc_example_u2e5aqap/g6_range/content/LQ/clip_000`
- `6.24 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `6.24 s` ➡️ DDC called build(gt_root=…/content/GT, lq_root=…/content/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `6.24 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0148_lq.png) GT: ![gt](certificate.trace/0148_gt.png)
- `6.24 s` ✅ PASS · value_range: 2 delivered stream(s) satisfy the declared finite range and fixture anchors

<a id="step-9"></a>
## 9. Check · channel_content

- `6.24 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 16 frame(s) of 64×64 px — `/tmp/ddc_example_u2e5aqap/g7_channels/content/GT/clip_000`
- `6.24 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 16 frame(s) of 64×64 px — `/tmp/ddc_example_u2e5aqap/g7_channels/content/LQ/clip_000`
- `6.24 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `6.24 s` ➡️ DDC called build(gt_root=…/content/GT, lq_root=…/content/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `6.24 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
  - input: ![lq](certificate.trace/0155_lq.png) GT: ![gt](certificate.trace/0155_gt.png)
- `6.24 s` ✅ PASS · channel_content: 2 delivered stream(s) retain the declared channel content

# What DDC did, step by step: toy_project.ClipDataset [fixed_frames]

Run with `python 03_mutants.py`, from `<treatment-identity>/examples`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 63debf166953). 7 steps in 5.0 s: DDC wrote 18 fixture(s), called your loader's `build` 9 time(s) and `sample` 63 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 6 | [Requirements judged on the profile](#step-6) | 0 | 0 | 0 | ❌ FAIL `requirement:frames`, ✅ PASS `requirement:window`, ✅ PASS `requirement:input`, ✅ PASS `requirement:content`, ✅ PASS `requirement:value_range`, ✅ PASS `requirement:channels` |
| 7 | [Check · channel_content](#step-7) | 2 | 1 | 1 | ✅ PASS `channel_content` |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `33.15 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `33.50 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmppc5bub8b/s/GT/clip_000`
- `33.85 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmppc5bub8b/s/LQ/clip_000`
- `33.85 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `33.87 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `33.87 s` 🔎 input: one frame [128, 128, 3], 3 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `33.87 s` 🔎 GT: one frame [128, 128, 3], 3 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `33.87 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `33.87 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `34.28 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmppc5bub8b/c/w169_6/GT/clip_000`
- `34.70 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmppc5bub8b/c/w169_6/LQ/clip_000`
- `34.70 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `34.72 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `34.72 s` 🔎 source 480×854, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `34.74 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `34.76 s` ⬅️ DDC called sample(loader, 1) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `34.78 s` ⬅️ DDC called sample(loader, 2) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `34.80 s` ⬅️ DDC called sample(loader, 3) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `34.82 s` ⬅️ DDC called sample(loader, 4) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `34.84 s` ⬅️ DDC called sample(loader, 5) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `34.87 s` ⬅️ DDC called sample(loader, 6) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `34.89 s` ⬅️ DDC called sample(loader, 7) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `35.19 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmppc5bub8b/c/w43_6/GT/clip_000`
- `35.50 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmppc5bub8b/c/w43_6/LQ/clip_000`
- `35.51 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `35.52 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `35.52 s` 🔎 source 480×640, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `35.54 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `35.55 s` ⬅️ DDC called sample(loader, 1) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `35.57 s` ⬅️ DDC called sample(loader, 2) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `35.58 s` ⬅️ DDC called sample(loader, 3) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `35.60 s` ⬅️ DDC called sample(loader, 4) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `35.61 s` ⬅️ DDC called sample(loader, 5) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `35.63 s` ⬅️ DDC called sample(loader, 6) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `35.64 s` ⬅️ DDC called sample(loader, 7) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `35.89 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmppc5bub8b/c/w11_6/GT/clip_000`
- `36.13 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmppc5bub8b/c/w11_6/LQ/clip_000`
- `36.14 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `36.15 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.15 s` 🔎 source 480×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `36.16 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.17 s` ⬅️ DDC called sample(loader, 1) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.19 s` ⬅️ DDC called sample(loader, 2) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.20 s` ⬅️ DDC called sample(loader, 3) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.21 s` ⬅️ DDC called sample(loader, 4) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.22 s` ⬅️ DDC called sample(loader, 5) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.23 s` ⬅️ DDC called sample(loader, 6) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.24 s` ⬅️ DDC called sample(loader, 7) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.57 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmppc5bub8b/c/w34_6/GT/clip_000`
- `36.89 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmppc5bub8b/c/w34_6/LQ/clip_000`
- `36.89 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `36.91 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `36.91 s` 🔎 source 640×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `36.93 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `36.94 s` ⬅️ DDC called sample(loader, 1) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.96 s` ⬅️ DDC called sample(loader, 2) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `36.97 s` ⬅️ DDC called sample(loader, 3) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `36.99 s` ⬅️ DDC called sample(loader, 4) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `37.00 s` ⬅️ DDC called sample(loader, 5) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `37.02 s` ⬅️ DDC called sample(loader, 6) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `37.03 s` ⬅️ DDC called sample(loader, 7) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `37.46 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmppc5bub8b/c/w916_6/GT/clip_000`
- `37.89 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmppc5bub8b/c/w916_6/LQ/clip_000`
- `37.90 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `37.92 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `37.92 s` 🔎 source 854×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `37.94 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `37.96 s` ⬅️ DDC called sample(loader, 1) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `37.98 s` ⬅️ DDC called sample(loader, 2) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `38.00 s` ⬅️ DDC called sample(loader, 3) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `38.02 s` ⬅️ DDC called sample(loader, 4) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `38.04 s` ⬅️ DDC called sample(loader, 5) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `38.06 s` ⬅️ DDC called sample(loader, 6) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `38.08 s` ⬅️ DDC called sample(loader, 7) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `38.12 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `38.12 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `38.12 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmppc5bub8b/w/GT/clip_000`
- `38.13 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmppc5bub8b/w/LQ/clip_000`
- `38.13 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `38.13 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 64, 64) float32 in [0, 1]; GT (3, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `38.13 s` 🔎 draw 1: DDC read the frame numbers [108, 109, 110] in the delivered frames
- `38.13 s` ⬅️ DDC called sample(loader, 1) → input (3, 3, 64, 64) float32 in [0, 1]; GT (3, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `38.13 s` 🔎 draw 2: DDC read the frame numbers [123, 124, 125] in the delivered frames
- `38.13 s` ⬅️ DDC called sample(loader, 2) → input (3, 3, 64, 64) float32 in [0, 1]; GT (3, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `38.13 s` 🔎 draw 3: DDC read the frame numbers [106, 107, 108] in the delivered frames
- `38.13 s` ⬅️ DDC called sample(loader, 3) → input (3, 3, 64, 64) float32 in [0, 1]; GT (3, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `38.13 s` 🔎 draw 4: DDC read the frame numbers [114, 115, 116] in the delivered frames
- `38.13 s` ⬅️ DDC called sample(loader, 4) → input (3, 3, 64, 64) float32 in [0, 1]; GT (3, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `38.13 s` 🔎 draw 5: DDC read the frame numbers [96, 97, 98] in the delivered frames
- `38.13 s` ⬅️ DDC called sample(loader, 5) → input (3, 3, 64, 64) float32 in [0, 1]; GT (3, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `38.13 s` 🔎 draw 6: DDC read the frame numbers [68, 69, 70] in the delivered frames
- `38.13 s` ⬅️ DDC called sample(loader, 6) → input (3, 3, 64, 64) float32 in [0, 1]; GT (3, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `38.13 s` 🔎 draw 7: DDC read the frame numbers [9, 10, 11] in the delivered frames
- `38.13 s` ⬅️ DDC called sample(loader, 7) → input (3, 3, 64, 64) float32 in [0, 1]; GT (3, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `38.13 s` 🔎 draw 8: DDC read the frame numbers [45, 46, 47] in the delivered frames
- `38.13 s` 📝 profile, window: 3 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `38.13 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `38.14 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmppc5bub8b/i/GT/clip_000`
- `38.15 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmppc5bub8b/i/LQ/clip_000`
- `38.15 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `38.16 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `38.16 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `38.16 s` ⬅️ DDC called sample(loader, 1) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `38.16 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `38.16 s` ⬅️ DDC called sample(loader, 2) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `38.16 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `38.16 s` ⬅️ DDC called sample(loader, 3) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `38.16 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `38.16 s` ⬅️ DDC called sample(loader, 4) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `38.16 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `38.16 s` ⬅️ DDC called sample(loader, 5) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `38.16 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `38.16 s` ⬅️ DDC called sample(loader, 6) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `38.16 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `38.17 s` ⬅️ DDC called sample(loader, 7) → input (3, 3, 128, 128) float32 in [0, 1]; GT (3, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `38.17 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `38.17 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-6"></a>
## 6. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. frames = 5 (from contract.yml); window = 'moves' (from contract.yml); input = 'stored' (from contract.yml); content = 'crop' (from contract.yml); value_range = [0, 1] (from contract.yml); channels = 3 (from contract.yml).

- `38.18 s` ❌ FAIL · requirement:frames: frames: declared 5 (contract.yml); 3 frame(s) per item
- `38.18 s` ✅ PASS · requirement:window: window: declared 'moves' (contract.yml); 3 frame(s) per item; 8 distinct windows over 8 draws
- `38.18 s` ✅ PASS · requirement:input: input: declared 'stored' (contract.yml); the stored checkerboard was delivered in all 8 draws
- `38.18 s` ✅ PASS · requirement:content: content: declared 'crop' (contract.yml); the content arrives at its original scale: the loader crops it or passes it through whole
- `38.18 s` ✅ PASS · requirement:value_range: value_range: declared [0, 1] (contract.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]}
- `38.18 s` ✅ PASS · requirement:channels: channels: declared 3 (contract.yml); 3 channel(s)

<a id="step-7"></a>
## 7. Check · channel_content

- `38.18 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 16 frame(s) of 64×64 px — `/tmp/tmp9tj6nn8r/g7_channels/content/GT/clip_000`
- `38.18 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 16 frame(s) of 64×64 px — `/tmp/tmp9tj6nn8r/g7_channels/content/LQ/clip_000`
- `38.18 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `38.18 s` ➡️ DDC called build(gt_root=…/content/GT, lq_root=…/content/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `38.18 s` ⬅️ DDC called sample(loader, 0) → input (3, 3, 64, 64) float32 in [0, 1]; GT (3, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `38.19 s` ✅ PASS · channel_content: 2 delivered stream(s) retain the declared channel content

# What DDC did, step by step: toy_project.ClipDataset [made_input]

Run with `python 03_mutants.py`, from `<treatment-identity>/examples`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.0 (git 471d4cf1522d). 7 steps in 5.3 s: DDC wrote 18 fixture(s), called your loader's `build` 9 time(s) and `sample` 63 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 6 | [Requirements judged on the profile](#step-6) | 0 | 0 | 0 | ✅ PASS `requirement:frames`, ✅ PASS `requirement:window`, ❌ FAIL `requirement:input`, ✅ PASS `requirement:content`, ✅ PASS `requirement:value_range`, ✅ PASS `requirement:channels` |
| 7 | [Check · channel_content](#step-7) | 2 | 1 | 1 | ✅ PASS `channel_content` |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `13.54 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `13.91 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp9s26n_ln/s/GT/clip_000`
- `14.28 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp9s26n_ln/s/LQ/clip_000`
- `14.29 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `14.31 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0.2235, 0.7765]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `14.31 s` 🔎 input: one frame [128, 128, 3], 5 frame(s), values from 0.224 to 0.776, 3 channel(s)
- `14.31 s` 🔎 GT: one frame [128, 128, 3], 5 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `14.31 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `14.31 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `14.74 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp9s26n_ln/c/w169_6/GT/clip_000`
- `15.17 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp9s26n_ln/c/w169_6/LQ/clip_000`
- `15.18 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `15.20 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `15.20 s` 🔎 source 480×854, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `15.22 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `15.25 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `15.27 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `15.29 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `15.31 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `15.34 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `15.36 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `15.38 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `15.71 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp9s26n_ln/c/w43_6/GT/clip_000`
- `16.03 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp9s26n_ln/c/w43_6/LQ/clip_000`
- `16.03 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `16.05 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `16.05 s` 🔎 source 480×640, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `16.07 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `16.08 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `16.10 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `16.12 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `16.14 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `16.15 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `16.17 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `16.18 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `16.44 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp9s26n_ln/c/w11_6/GT/clip_000`
- `16.69 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp9s26n_ln/c/w11_6/LQ/clip_000`
- `16.70 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `16.71 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `16.71 s` 🔎 source 480×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `16.72 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `16.73 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `16.75 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `16.76 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `16.77 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `16.78 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `16.80 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `16.81 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `17.14 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp9s26n_ln/c/w34_6/GT/clip_000`
- `17.49 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp9s26n_ln/c/w34_6/LQ/clip_000`
- `17.50 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `17.52 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `17.52 s` 🔎 source 640×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `17.54 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `17.55 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `17.57 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `17.59 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `17.61 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `17.62 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `17.64 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `17.66 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `18.11 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp9s26n_ln/c/w916_6/GT/clip_000`
- `18.55 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp9s26n_ln/c/w916_6/LQ/clip_000`
- `18.56 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `18.58 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `18.58 s` 🔎 source 854×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `18.60 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `18.62 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `18.64 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `18.67 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `18.69 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `18.71 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `18.73 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `18.75 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 0.6941]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `18.80 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `18.80 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `18.80 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp9s26n_ln/w/GT/clip_000`
- `18.80 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp9s26n_ln/w/LQ/clip_000`
- `18.81 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `18.81 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0.4078, 0.4745]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `18.81 s` 🔎 draw 1: DDC read the frame numbers [108, 109, 110, 111, 112] in the delivered frames
- `18.81 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0.4627, 0.5216]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `18.81 s` 🔎 draw 2: DDC read the frame numbers [123, 124, 125, 126, 127] in the delivered frames
- `18.81 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0.4, 0.4667]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `18.81 s` 🔎 draw 3: DDC read the frame numbers [106, 107, 108, 109, 110] in the delivered frames
- `18.81 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0.4314, 0.4941]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `18.81 s` 🔎 draw 4: DDC read the frame numbers [114, 115, 116, 117, 118] in the delivered frames
- `18.81 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0.3608, 0.4353]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `18.81 s` 🔎 draw 5: DDC read the frame numbers [96, 97, 98, 99, 100] in the delivered frames
- `18.81 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0.2549, 0.3451]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `18.81 s` 🔎 draw 6: DDC read the frame numbers [68, 69, 70, 71, 72] in the delivered frames
- `18.82 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0.0353, 0.1529]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `18.82 s` 🔎 draw 7: DDC read the frame numbers [9, 10, 11, 12, 13] in the delivered frames
- `18.82 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0.1686, 0.2706]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `18.82 s` 🔎 draw 8: DDC read the frame numbers [45, 46, 47, 48, 49] in the delivered frames
- `18.82 s` 📝 profile, window: 5 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `18.82 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `18.82 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp9s26n_ln/i/GT/clip_000`
- `18.84 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp9s26n_ln/i/LQ/clip_000`
- `18.84 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `18.84 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0.502, 0.502]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `18.84 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.84 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0.502, 0.502]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `18.84 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.84 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0.502, 0.502]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `18.84 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.85 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0.502, 0.502]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `18.85 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.85 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0.502, 0.502]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `18.85 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.85 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0.502, 0.502]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `18.85 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.85 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0.502, 0.502]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `18.85 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.86 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0.502, 0.502]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `18.86 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `18.86 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-6"></a>
## 6. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. frames = 5 (from contract.yml); window = 'moves' (from contract.yml); input = 'stored' (from contract.yml); content = 'crop' (from contract.yml); value_range = [0, 1] (from contract.yml); channels = 3 (from contract.yml).

- `18.87 s` ✅ PASS · requirement:frames: frames: declared 5 (contract.yml); 5 frame(s) per item
- `18.87 s` ✅ PASS · requirement:window: window: declared 'moves' (contract.yml); 5 frame(s) per item; 8 distinct windows over 8 draws
- `18.87 s` ❌ FAIL · requirement:input: input: declared 'stored' (contract.yml); the stored checkerboard was delivered in none of 8 draws
- `18.87 s` ✅ PASS · requirement:content: content: declared 'crop' (contract.yml); the content arrives at its original scale: the loader crops it or passes it through whole
- `18.87 s` ✅ PASS · requirement:value_range: value_range: declared [0, 1] (contract.yml); delivered {'lq': [0.224, 0.776], 'gt': [0.0, 1.0]}
- `18.87 s` ✅ PASS · requirement:channels: channels: declared 3 (contract.yml); 3 channel(s)

<a id="step-7"></a>
## 7. Check · channel_content

- `18.87 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 16 frame(s) of 64×64 px — `/tmp/tmppgq9axly/g7_channels/content/GT/clip_000`
- `18.87 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 16 frame(s) of 64×64 px — `/tmp/tmppgq9axly/g7_channels/content/LQ/clip_000`
- `18.87 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `18.88 s` ➡️ DDC called build(gt_root=…/content/GT, lq_root=…/content/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `18.88 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0.2235, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `18.88 s` ✅ PASS · channel_content: 2 delivered stream(s) retain the declared channel content

# What DDC did, step by step: mprnet.DataLoaderTrain

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_mprnet.py:MprnetAdapter --adapter-args '{"root": "/home/laura/02ImproveData/zMPRNet"}' --out studies/loaders/mprnet/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 6 steps in 4.9 s: DDC wrote 18 fixture(s), called your loader's `build` 10 time(s) and `sample` 78 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 6 | [Profile · same items twice](#step-6) | 2 | 2 | 16 |  |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.13 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.49 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpwumwvtqx/s/GT/clip_000`
- `1.86 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpwumwvtqx/s/LQ/clip_000`
- `1.87 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 100 item(s) (0.01 s)
- `1.88 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `1.88 s` 🔎 input: one frame [128, 128, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)
- `1.88 s` 🔎 GT: one frame [128, 128, 3], 1 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `1.88 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `1.88 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.33 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpwumwvtqx/c/w169_6/GT/clip_000`
- `2.75 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpwumwvtqx/c/w169_6/LQ/clip_000`
- `2.77 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 100 item(s) (0.01 s)
- `2.78 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `2.78 s` 🔎 source 480×854, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `2.79 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `2.80 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `2.81 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `2.82 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `2.84 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.02 s)
- `2.85 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `2.87 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `2.88 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `3.19 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpwumwvtqx/c/w43_6/GT/clip_000`
- `3.50 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpwumwvtqx/c/w43_6/LQ/clip_000`
- `3.51 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 100 item(s) (0.01 s)
- `3.52 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `3.52 s` 🔎 source 480×640, bars every 6/10 px: delivered 128×128, periods measured 9.9/6.1 px → scale across ×1.64, down ×0.61
- `3.53 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `3.53 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `3.54 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `3.55 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `3.55 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `3.56 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `3.57 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `3.57 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `3.82 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpwumwvtqx/c/w11_6/GT/clip_000`
- `4.07 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpwumwvtqx/c/w11_6/LQ/clip_000`
- `4.08 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 100 item(s) (0.01 s)
- `4.08 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.08 s` 🔎 source 480×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `4.09 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.09 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.10 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.11 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.11 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.12 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.12 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.12 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.47 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpwumwvtqx/c/w34_6/GT/clip_000`
- `4.80 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpwumwvtqx/c/w34_6/LQ/clip_000`
- `4.82 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 100 item(s) (0.01 s)
- `4.82 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.83 s` 🔎 source 640×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `4.83 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.84 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.84 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.85 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.86 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.87 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.87 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `4.88 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `5.31 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpwumwvtqx/c/w916_6/GT/clip_000`
- `5.75 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpwumwvtqx/c/w916_6/LQ/clip_000`
- `5.76 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 100 item(s) (0.01 s)
- `5.78 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `5.78 s` 🔎 source 854×480, bars every 6/10 px: delivered 128×128, periods measured 6.1/9.9 px → scale across ×1.01, down ×0.99
- `5.79 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `5.80 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `5.81 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `5.83 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `5.84 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `5.85 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `5.86 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `5.87 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0, 1] (0.01 s)
- `5.90 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 1 of 5 probes arrive rotated (by 90 degrees)

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `5.90 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.90 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwumwvtqx/w/GT/clip_000`
- `5.91 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwumwvtqx/w/LQ/clip_000`
- `5.91 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 128 item(s) (0.01 s)
- `5.91 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.91 s` 🔎 draw 1: DDC read the frame numbers [0] in the delivered frames
- `5.91 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.91 s` 🔎 draw 2: DDC read the frame numbers [1] in the delivered frames
- `5.91 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.91 s` 🔎 draw 3: DDC read the frame numbers [2] in the delivered frames
- `5.91 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.91 s` 🔎 draw 4: DDC read the frame numbers [3] in the delivered frames
- `5.91 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.92 s` 🔎 draw 5: DDC read the frame numbers [4] in the delivered frames
- `5.92 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.92 s` 🔎 draw 6: DDC read the frame numbers [5] in the delivered frames
- `5.92 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.92 s` 🔎 draw 7: DDC read the frame numbers [6] in the delivered frames
- `5.92 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.92 s` 🔎 draw 8: DDC read the frame numbers [7] in the delivered frames
- `5.92 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `5.92 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.92 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpwumwvtqx/i/GT/clip_000`
- `5.94 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpwumwvtqx/i/LQ/clip_000`
- `5.94 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → DataLoaderTrain with 128 item(s) (0.01 s)
- `5.94 s` ⬅️ DDC called sample(loader, 0) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `5.94 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `5.94 s` ⬅️ DDC called sample(loader, 1) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `5.94 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `5.94 s` ⬅️ DDC called sample(loader, 2) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `5.94 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `5.95 s` ⬅️ DDC called sample(loader, 3) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `5.95 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `5.95 s` ⬅️ DDC called sample(loader, 4) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `5.95 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `5.95 s` ⬅️ DDC called sample(loader, 5) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `5.95 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `5.95 s` ⬅️ DDC called sample(loader, 6) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `5.95 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `5.95 s` ⬅️ DDC called sample(loader, 7) → input (3, 128, 128) float32 in [0, 1]; GT (3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `5.95 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `5.95 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `5.95 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwumwvtqx/r/GT/clip_000`
- `5.95 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpwumwvtqx/r/LQ/clip_000`
- `5.95 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.96 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 128 item(s) (0.01 s)
- `5.96 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.96 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.96 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.96 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.96 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.96 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.96 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.96 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.96 s` 🔎 run 1: fingerprint of the 8 items delivered: d9d73d68866f7b66
- `5.96 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.96 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → DataLoaderTrain with 128 item(s) (0.00 s)
- `5.97 s` ⬅️ DDC called sample(loader, 0) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.97 s` ⬅️ DDC called sample(loader, 1) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.97 s` ⬅️ DDC called sample(loader, 2) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.97 s` ⬅️ DDC called sample(loader, 3) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.97 s` ⬅️ DDC called sample(loader, 4) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.97 s` ⬅️ DDC called sample(loader, 5) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.97 s` ⬅️ DDC called sample(loader, 6) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.97 s` ⬅️ DDC called sample(loader, 7) → input (3, 64, 64) float32 in [0, 1]; GT (3, 64, 64) float32 in [0, 1] (0.00 s)
- `5.97 s` 🔎 run 2: fingerprint of the 8 items delivered: d9d73d68866f7b66
- `5.97 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

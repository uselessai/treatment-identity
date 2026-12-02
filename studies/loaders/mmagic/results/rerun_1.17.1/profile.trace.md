# What DDC did, step by step: mmagic.BasicFramesDataset

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_mmagic.py:MmagicFramesAdapter --adapter-args '{"root": "/home/laura/02ImproveData/zmmagic"}' --out studies/loaders/mmagic/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 6 steps in 10.7 s: DDC wrote 20 fixture(s), called your loader's `build` 11 time(s) and `sample` 79 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 3 | [Profile · content scale](#step-3) | 12 | 6 | 46 |  |
| 4 | [Profile · frame window](#step-4) | 2 | 1 | 8 |  |
| 5 | [Profile · input source](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · same items twice](#step-6) | 2 | 2 | 16 |  |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `6.33 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `6.70 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpqw_mop4_/s/GT/clip_000`
- `7.07 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpqw_mop4_/s/LQ/clip_000`
- `7.11 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 1 item(s) (0.04 s)
- `7.16 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 512, 3) uint8 in [0, 255]; GT (5, 512, 512, 3) uint8 in [0, 255] (0.05 s)
- `7.16 s` 🔎 input: one frame [512, 512, 3], 5 frame(s), values from 0.0 to 255.0, 3 channel(s)
- `7.19 s` 🔎 GT: one frame [512, 512, 3], 5 frame(s), values from 0.0 to 255.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `7.19 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `7.19 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `7.61 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpqw_mop4_/c/w169_6/GT/clip_000`
- `8.03 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpqw_mop4_/c/w169_6/LQ/clip_000`
- `8.08 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 1 item(s) (0.05 s)
- `8.20 s` ⬅️ DDC called sample(loader, 0) → input (5, 480, 854, 3) uint8 in [0, 255]; GT (5, 480, 854, 3) uint8 in [0, 255] (0.11 s)
- `8.22 s` 🔎 source 480×854, bars every 6/10 px: delivered 480×854, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `8.33 s` ⬅️ DDC called sample(loader, 0) → input (5, 480, 854, 3) uint8 in [0, 255]; GT (5, 480, 854, 3) uint8 in [0, 255] (0.11 s)
- `8.44 s` ⬅️ DDC called sample(loader, 1) → input (5, 480, 854, 3) uint8 in [0, 255]; GT (5, 480, 854, 3) uint8 in [0, 255] (0.11 s)
- `8.53 s` ⬅️ DDC called sample(loader, 2) → input (5, 480, 854, 3) uint8 in [0, 255]; GT (5, 480, 854, 3) uint8 in [0, 255] (0.09 s)
- `8.63 s` ⬅️ DDC called sample(loader, 3) → input (5, 480, 854, 3) uint8 in [0, 255]; GT (5, 480, 854, 3) uint8 in [0, 255] (0.10 s)
- `8.75 s` ⬅️ DDC called sample(loader, 4) → input (5, 480, 854, 3) uint8 in [0, 255]; GT (5, 480, 854, 3) uint8 in [0, 255] (0.12 s)
- `8.87 s` ⬅️ DDC called sample(loader, 5) → input (5, 480, 854, 3) uint8 in [0, 255]; GT (5, 480, 854, 3) uint8 in [0, 255] (0.12 s)
- `8.96 s` ⬅️ DDC called sample(loader, 6) → input (5, 480, 854, 3) uint8 in [0, 255]; GT (5, 480, 854, 3) uint8 in [0, 255] (0.09 s)
- `9.05 s` ⬅️ DDC called sample(loader, 7) → input (5, 480, 854, 3) uint8 in [0, 255]; GT (5, 480, 854, 3) uint8 in [0, 255] (0.09 s)
- `9.37 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpqw_mop4_/c/w43_6/GT/clip_000`
- `9.68 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpqw_mop4_/c/w43_6/LQ/clip_000`
- `9.71 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 1 item(s) (0.04 s)
- `9.81 s` ⬅️ DDC called sample(loader, 0) → input (5, 480, 640, 3) uint8 in [0, 255]; GT (5, 480, 640, 3) uint8 in [0, 255] (0.10 s)
- `10.06 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpqw_mop4_/c/w43_12/GT/clip_000`
- `10.29 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpqw_mop4_/c/w43_12/LQ/clip_000`
- `10.33 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 1 item(s) (0.04 s)
- `10.38 s` ⬅️ DDC called sample(loader, 0) → input (5, 480, 640, 3) uint8 in [0, 255]; GT (5, 480, 640, 3) uint8 in [0, 255] (0.05 s)
- `10.42 s` 🔎 source 480×640, bars every 12/20 px: delivered 480×640, periods measured 12.1/20.0 px → scale across ×1.00, down ×1.00
- `10.49 s` ⬅️ DDC called sample(loader, 0) → input (5, 480, 640, 3) uint8 in [0, 255]; GT (5, 480, 640, 3) uint8 in [0, 255] (0.07 s)
- `10.54 s` ⬅️ DDC called sample(loader, 1) → input (5, 480, 640, 3) uint8 in [0, 255]; GT (5, 480, 640, 3) uint8 in [0, 255] (0.05 s)
- `10.60 s` ⬅️ DDC called sample(loader, 2) → input (5, 480, 640, 3) uint8 in [0, 255]; GT (5, 480, 640, 3) uint8 in [0, 255] (0.06 s)
- `10.70 s` ⬅️ DDC called sample(loader, 3) → input (5, 480, 640, 3) uint8 in [0, 255]; GT (5, 480, 640, 3) uint8 in [0, 255] (0.10 s)
- `10.77 s` ⬅️ DDC called sample(loader, 4) → input (5, 480, 640, 3) uint8 in [0, 255]; GT (5, 480, 640, 3) uint8 in [0, 255] (0.07 s)
- `10.86 s` ⬅️ DDC called sample(loader, 5) → input (5, 480, 640, 3) uint8 in [0, 255]; GT (5, 480, 640, 3) uint8 in [0, 255] (0.08 s)
- `10.92 s` ⬅️ DDC called sample(loader, 6) → input (5, 480, 640, 3) uint8 in [0, 255]; GT (5, 480, 640, 3) uint8 in [0, 255] (0.07 s)
- `11.00 s` ⬅️ DDC called sample(loader, 7) → input (5, 480, 640, 3) uint8 in [0, 255]; GT (5, 480, 640, 3) uint8 in [0, 255] (0.08 s)
- `11.26 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpqw_mop4_/c/w11_6/GT/clip_000`
- `11.50 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpqw_mop4_/c/w11_6/LQ/clip_000`
- `11.55 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 1 item(s) (0.05 s)
- `11.58 s` ⬅️ DDC called sample(loader, 0) → input (5, 480, 480, 3) uint8 in [0, 255]; GT (5, 480, 480, 3) uint8 in [0, 255] (0.03 s)
- `11.58 s` 🔎 source 480×480, bars every 6/10 px: delivered 480×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `11.61 s` ⬅️ DDC called sample(loader, 0) → input (5, 480, 480, 3) uint8 in [0, 255]; GT (5, 480, 480, 3) uint8 in [0, 255] (0.03 s)
- `11.64 s` ⬅️ DDC called sample(loader, 1) → input (5, 480, 480, 3) uint8 in [0, 255]; GT (5, 480, 480, 3) uint8 in [0, 255] (0.03 s)
- `11.67 s` ⬅️ DDC called sample(loader, 2) → input (5, 480, 480, 3) uint8 in [0, 255]; GT (5, 480, 480, 3) uint8 in [0, 255] (0.03 s)
- `11.69 s` ⬅️ DDC called sample(loader, 3) → input (5, 480, 480, 3) uint8 in [0, 255]; GT (5, 480, 480, 3) uint8 in [0, 255] (0.03 s)
- `11.72 s` ⬅️ DDC called sample(loader, 4) → input (5, 480, 480, 3) uint8 in [0, 255]; GT (5, 480, 480, 3) uint8 in [0, 255] (0.03 s)
- `11.75 s` ⬅️ DDC called sample(loader, 5) → input (5, 480, 480, 3) uint8 in [0, 255]; GT (5, 480, 480, 3) uint8 in [0, 255] (0.03 s)
- `11.78 s` ⬅️ DDC called sample(loader, 6) → input (5, 480, 480, 3) uint8 in [0, 255]; GT (5, 480, 480, 3) uint8 in [0, 255] (0.03 s)
- `11.81 s` ⬅️ DDC called sample(loader, 7) → input (5, 480, 480, 3) uint8 in [0, 255]; GT (5, 480, 480, 3) uint8 in [0, 255] (0.03 s)
- `12.14 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpqw_mop4_/c/w34_6/GT/clip_000`
- `12.47 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpqw_mop4_/c/w34_6/LQ/clip_000`
- `12.51 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 1 item(s) (0.04 s)
- `12.55 s` ⬅️ DDC called sample(loader, 0) → input (5, 640, 480, 3) uint8 in [0, 255]; GT (5, 640, 480, 3) uint8 in [0, 255] (0.05 s)
- `12.61 s` 🔎 source 640×480, bars every 6/10 px: delivered 640×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `12.66 s` ⬅️ DDC called sample(loader, 0) → input (5, 640, 480, 3) uint8 in [0, 255]; GT (5, 640, 480, 3) uint8 in [0, 255] (0.05 s)
- `12.71 s` ⬅️ DDC called sample(loader, 1) → input (5, 640, 480, 3) uint8 in [0, 255]; GT (5, 640, 480, 3) uint8 in [0, 255] (0.04 s)
- `12.78 s` ⬅️ DDC called sample(loader, 2) → input (5, 640, 480, 3) uint8 in [0, 255]; GT (5, 640, 480, 3) uint8 in [0, 255] (0.07 s)
- `12.83 s` ⬅️ DDC called sample(loader, 3) → input (5, 640, 480, 3) uint8 in [0, 255]; GT (5, 640, 480, 3) uint8 in [0, 255] (0.04 s)
- `12.88 s` ⬅️ DDC called sample(loader, 4) → input (5, 640, 480, 3) uint8 in [0, 255]; GT (5, 640, 480, 3) uint8 in [0, 255] (0.06 s)
- `12.93 s` ⬅️ DDC called sample(loader, 5) → input (5, 640, 480, 3) uint8 in [0, 255]; GT (5, 640, 480, 3) uint8 in [0, 255] (0.05 s)
- `13.01 s` ⬅️ DDC called sample(loader, 6) → input (5, 640, 480, 3) uint8 in [0, 255]; GT (5, 640, 480, 3) uint8 in [0, 255] (0.08 s)
- `13.06 s` ⬅️ DDC called sample(loader, 7) → input (5, 640, 480, 3) uint8 in [0, 255]; GT (5, 640, 480, 3) uint8 in [0, 255] (0.05 s)
- `13.50 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpqw_mop4_/c/w916_6/GT/clip_000`
- `13.93 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpqw_mop4_/c/w916_6/LQ/clip_000`
- `13.97 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 1 item(s) (0.04 s)
- `14.06 s` ⬅️ DDC called sample(loader, 0) → input (5, 854, 480, 3) uint8 in [0, 255]; GT (5, 854, 480, 3) uint8 in [0, 255] (0.10 s)
- `14.13 s` 🔎 source 854×480, bars every 6/10 px: delivered 854×480, periods measured 6.0/10.0 px → scale across ×1.00, down ×1.00
- `14.24 s` ⬅️ DDC called sample(loader, 0) → input (5, 854, 480, 3) uint8 in [0, 255]; GT (5, 854, 480, 3) uint8 in [0, 255] (0.11 s)
- `14.36 s` ⬅️ DDC called sample(loader, 1) → input (5, 854, 480, 3) uint8 in [0, 255]; GT (5, 854, 480, 3) uint8 in [0, 255] (0.13 s)
- `14.47 s` ⬅️ DDC called sample(loader, 2) → input (5, 854, 480, 3) uint8 in [0, 255]; GT (5, 854, 480, 3) uint8 in [0, 255] (0.11 s)
- `14.58 s` ⬅️ DDC called sample(loader, 3) → input (5, 854, 480, 3) uint8 in [0, 255]; GT (5, 854, 480, 3) uint8 in [0, 255] (0.11 s)
- `14.70 s` ⬅️ DDC called sample(loader, 4) → input (5, 854, 480, 3) uint8 in [0, 255]; GT (5, 854, 480, 3) uint8 in [0, 255] (0.11 s)
- `14.79 s` ⬅️ DDC called sample(loader, 5) → input (5, 854, 480, 3) uint8 in [0, 255]; GT (5, 854, 480, 3) uint8 in [0, 255] (0.10 s)
- `14.90 s` ⬅️ DDC called sample(loader, 6) → input (5, 854, 480, 3) uint8 in [0, 255]; GT (5, 854, 480, 3) uint8 in [0, 255] (0.11 s)
- `15.02 s` ⬅️ DDC called sample(loader, 7) → input (5, 854, 480, 3) uint8 in [0, 255]; GT (5, 854, 480, 3) uint8 in [0, 255] (0.12 s)
- `16.79 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `16.79 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.79 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpqw_mop4_/w/GT/clip_000`
- `16.80 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpqw_mop4_/w/LQ/clip_000`
- `16.84 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 1 item(s) (0.04 s)
- `16.84 s` ⬅️ DDC called sample(loader, 0) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.84 s` 🔎 draw 1: DDC read the frame numbers [44, 45, 46, 47, 48] in the delivered frames
- `16.84 s` ⬅️ DDC called sample(loader, 1) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.84 s` 🔎 draw 2: DDC read the frame numbers [47, 48, 49, 50, 51] in the delivered frames
- `16.84 s` ⬅️ DDC called sample(loader, 2) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.84 s` 🔎 draw 3: DDC read the frame numbers [117, 118, 119, 120, 121] in the delivered frames
- `16.84 s` ⬅️ DDC called sample(loader, 3) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.84 s` 🔎 draw 4: DDC read the frame numbers [64, 65, 66, 67, 68] in the delivered frames
- `16.84 s` ⬅️ DDC called sample(loader, 4) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.84 s` 🔎 draw 5: DDC read the frame numbers [67, 68, 69, 70, 71] in the delivered frames
- `16.84 s` ⬅️ DDC called sample(loader, 5) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.85 s` 🔎 draw 6: DDC read the frame numbers [123, 124, 125, 126, 127] in the delivered frames
- `16.85 s` ⬅️ DDC called sample(loader, 6) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.85 s` 🔎 draw 7: DDC read the frame numbers [67, 68, 69, 70, 71] in the delivered frames
- `16.85 s` ⬅️ DDC called sample(loader, 7) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.85 s` 🔎 draw 8: DDC read the frame numbers [103, 104, 105, 106, 107] in the delivered frames
- `16.85 s` 📝 profile, window: 5 frame(s) per item; 7 distinct windows over 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `16.85 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.86 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpqw_mop4_/i/GT/clip_000`
- `16.87 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpqw_mop4_/i/LQ/clip_000`
- `16.90 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → BasicFramesDataset with 1 item(s) (0.04 s)
- `16.91 s` ⬅️ DDC called sample(loader, 0) → input (5, 128, 128, 3) uint8 in [0, 255]; GT (5, 128, 128, 3) uint8 in [128, 128] (0.00 s)
- `16.91 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `16.91 s` ⬅️ DDC called sample(loader, 1) → input (5, 128, 128, 3) uint8 in [0, 255]; GT (5, 128, 128, 3) uint8 in [128, 128] (0.00 s)
- `16.91 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `16.91 s` ⬅️ DDC called sample(loader, 2) → input (5, 128, 128, 3) uint8 in [0, 255]; GT (5, 128, 128, 3) uint8 in [128, 128] (0.00 s)
- `16.91 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `16.91 s` ⬅️ DDC called sample(loader, 3) → input (5, 128, 128, 3) uint8 in [0, 255]; GT (5, 128, 128, 3) uint8 in [128, 128] (0.00 s)
- `16.91 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `16.91 s` ⬅️ DDC called sample(loader, 4) → input (5, 128, 128, 3) uint8 in [0, 255]; GT (5, 128, 128, 3) uint8 in [128, 128] (0.00 s)
- `16.91 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `16.92 s` ⬅️ DDC called sample(loader, 5) → input (5, 128, 128, 3) uint8 in [0, 255]; GT (5, 128, 128, 3) uint8 in [128, 128] (0.00 s)
- `16.92 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `16.92 s` ⬅️ DDC called sample(loader, 6) → input (5, 128, 128, 3) uint8 in [0, 255]; GT (5, 128, 128, 3) uint8 in [128, 128] (0.00 s)
- `16.92 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `16.92 s` ⬅️ DDC called sample(loader, 7) → input (5, 128, 128, 3) uint8 in [0, 255]; GT (5, 128, 128, 3) uint8 in [128, 128] (0.00 s)
- `16.92 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `16.92 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `16.92 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpqw_mop4_/r/GT/clip_000`
- `16.93 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpqw_mop4_/r/LQ/clip_000`
- `16.93 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.96 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 1 item(s) (0.03 s)
- `16.96 s` ⬅️ DDC called sample(loader, 0) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.96 s` ⬅️ DDC called sample(loader, 1) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.96 s` ⬅️ DDC called sample(loader, 2) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.97 s` ⬅️ DDC called sample(loader, 3) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.97 s` ⬅️ DDC called sample(loader, 4) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.97 s` ⬅️ DDC called sample(loader, 5) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.97 s` ⬅️ DDC called sample(loader, 6) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.97 s` ⬅️ DDC called sample(loader, 7) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `16.97 s` 🔎 run 1: fingerprint of the 8 items delivered: f4caa6f287970244
- `16.97 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `17.00 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → BasicFramesDataset with 1 item(s) (0.03 s)
- `17.00 s` ⬅️ DDC called sample(loader, 0) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `17.00 s` ⬅️ DDC called sample(loader, 1) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `17.01 s` ⬅️ DDC called sample(loader, 2) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `17.01 s` ⬅️ DDC called sample(loader, 3) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `17.01 s` ⬅️ DDC called sample(loader, 4) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `17.01 s` ⬅️ DDC called sample(loader, 5) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `17.01 s` ⬅️ DDC called sample(loader, 6) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `17.01 s` ⬅️ DDC called sample(loader, 7) → input (5, 64, 64, 3) uint8 in [0, 255]; GT (5, 64, 64, 3) uint8 in [0, 255] (0.00 s)
- `17.01 s` 🔎 run 2: fingerprint of the 8 items delivered: f4caa6f287970244
- `17.01 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

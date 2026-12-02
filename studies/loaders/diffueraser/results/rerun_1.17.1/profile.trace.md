# What DDC did, step by step: diffueraser.TrainDataset

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_diffueraser.py:DiffuEraserAdapter --adapter-args '{"root": "/home/laura/02ImproveData/zDiffuEraser/repo"}' --out studies/loaders/diffueraser/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 6 steps in 35.7 s: DDC wrote 18 fixture(s), called your loader's `build` 10 time(s) and `sample` 78 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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

- `3.61 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.98 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpltxn_yxr/s/GT/clip_000`
- `4.35 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpltxn_yxr/s/LQ/clip_000`
- `4.97 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.62 s)
- `5.32 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 512, 3) float32 in [-1, 1]; GT (5, 512, 512, 3) float32 in [-1, 1] (0.35 s)
- `5.32 s` 🔎 input: one frame [512, 512, 3], 5 frame(s), values from -1.0 to 1.0, 3 channel(s)
- `5.33 s` 🔎 GT: one frame [512, 512, 3], 5 frame(s), values from -1.0 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `5.33 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `5.33 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `5.74 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpltxn_yxr/c/w169_6/GT/clip_000`
- `6.18 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpltxn_yxr/c/w169_6/LQ/clip_000`
- `7.01 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.83 s)
- `7.58 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 910, 3) float32 in [-1, 1]; GT (5, 512, 910, 3) float32 in [-1, 1] (0.57 s)
- `7.66 s` 🔎 source 480×854, bars every 6/10 px: delivered 512×910, periods measured 6.4/10.7 px → scale across ×1.07, down ×1.07
- `8.32 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 910, 3) float32 in [-1, 1]; GT (5, 512, 910, 3) float32 in [-1, 1] (0.66 s)
- `8.82 s` ⬅️ DDC called sample(loader, 1) → input (5, 512, 910, 3) float32 in [-1, 1]; GT (5, 512, 910, 3) float32 in [-1, 1] (0.49 s)
- `9.36 s` ⬅️ DDC called sample(loader, 2) → input (5, 512, 910, 3) float32 in [-1, 1]; GT (5, 512, 910, 3) float32 in [-1, 1] (0.54 s)
- `9.83 s` ⬅️ DDC called sample(loader, 3) → input (5, 512, 910, 3) float32 in [-1, 1]; GT (5, 512, 910, 3) float32 in [-1, 1] (0.47 s)
- `10.13 s` ⬅️ DDC called sample(loader, 4) → input (5, 512, 910, 3) float32 in [-1, 1]; GT (5, 512, 910, 3) float32 in [-1, 1] (0.29 s)
- `10.84 s` ⬅️ DDC called sample(loader, 5) → input (5, 512, 910, 3) float32 in [-1, 1]; GT (5, 512, 910, 3) float32 in [-1, 1] (0.71 s)
- `11.32 s` ⬅️ DDC called sample(loader, 6) → input (5, 512, 910, 3) float32 in [-1, 1]; GT (5, 512, 910, 3) float32 in [-1, 1] (0.49 s)
- `11.87 s` ⬅️ DDC called sample(loader, 7) → input (5, 512, 910, 3) float32 in [-1, 1]; GT (5, 512, 910, 3) float32 in [-1, 1] (0.55 s)
- `12.17 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpltxn_yxr/c/w43_6/GT/clip_000`
- `12.47 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpltxn_yxr/c/w43_6/LQ/clip_000`
- `13.07 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.61 s)
- `13.60 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 682, 3) float32 in [-1, 1]; GT (5, 512, 682, 3) float32 in [-1, 1] (0.53 s)
- `13.66 s` 🔎 source 480×640, bars every 6/10 px: delivered 512×682, periods measured 6.4/10.7 px → scale across ×1.06, down ×1.07
- `14.19 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 682, 3) float32 in [-1, 1]; GT (5, 512, 682, 3) float32 in [-1, 1] (0.53 s)
- `14.71 s` ⬅️ DDC called sample(loader, 1) → input (5, 512, 682, 3) float32 in [-1, 1]; GT (5, 512, 682, 3) float32 in [-1, 1] (0.52 s)
- `14.93 s` ⬅️ DDC called sample(loader, 2) → input (5, 512, 682, 3) float32 in [-1, 1]; GT (5, 512, 682, 3) float32 in [-1, 1] (0.22 s)
- `15.48 s` ⬅️ DDC called sample(loader, 3) → input (5, 512, 682, 3) float32 in [-1, 1]; GT (5, 512, 682, 3) float32 in [-1, 1] (0.56 s)
- `15.78 s` ⬅️ DDC called sample(loader, 4) → input (5, 512, 682, 3) float32 in [-1, 1]; GT (5, 512, 682, 3) float32 in [-1, 1] (0.29 s)
- `16.30 s` ⬅️ DDC called sample(loader, 5) → input (5, 512, 682, 3) float32 in [-1, 1]; GT (5, 512, 682, 3) float32 in [-1, 1] (0.53 s)
- `16.84 s` ⬅️ DDC called sample(loader, 6) → input (5, 512, 682, 3) float32 in [-1, 1]; GT (5, 512, 682, 3) float32 in [-1, 1] (0.53 s)
- `17.15 s` ⬅️ DDC called sample(loader, 7) → input (5, 512, 682, 3) float32 in [-1, 1]; GT (5, 512, 682, 3) float32 in [-1, 1] (0.31 s)
- `17.39 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpltxn_yxr/c/w11_6/GT/clip_000`
- `17.62 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpltxn_yxr/c/w11_6/LQ/clip_000`
- `18.08 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.45 s)
- `18.27 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 512, 3) float32 in [-1, 1]; GT (5, 512, 512, 3) float32 in [-1, 1] (0.19 s)
- `18.27 s` 🔎 source 480×480, bars every 6/10 px: delivered 512×512, periods measured 6.4/10.7 px → scale across ×1.07, down ×1.07
- `18.57 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 512, 3) float32 in [-1, 1]; GT (5, 512, 512, 3) float32 in [-1, 1] (0.30 s)
- `18.84 s` ⬅️ DDC called sample(loader, 1) → input (5, 512, 512, 3) float32 in [-1, 1]; GT (5, 512, 512, 3) float32 in [-1, 1] (0.27 s)
- `19.22 s` ⬅️ DDC called sample(loader, 2) → input (5, 512, 512, 3) float32 in [-1, 1]; GT (5, 512, 512, 3) float32 in [-1, 1] (0.38 s)
- `19.41 s` ⬅️ DDC called sample(loader, 3) → input (5, 512, 512, 3) float32 in [-1, 1]; GT (5, 512, 512, 3) float32 in [-1, 1] (0.19 s)
- `19.82 s` ⬅️ DDC called sample(loader, 4) → input (5, 512, 512, 3) float32 in [-1, 1]; GT (5, 512, 512, 3) float32 in [-1, 1] (0.41 s)
- `19.96 s` ⬅️ DDC called sample(loader, 5) → input (5, 512, 512, 3) float32 in [-1, 1]; GT (5, 512, 512, 3) float32 in [-1, 1] (0.14 s)
- `20.23 s` ⬅️ DDC called sample(loader, 6) → input (5, 512, 512, 3) float32 in [-1, 1]; GT (5, 512, 512, 3) float32 in [-1, 1] (0.27 s)
- `20.55 s` ⬅️ DDC called sample(loader, 7) → input (5, 512, 512, 3) float32 in [-1, 1]; GT (5, 512, 512, 3) float32 in [-1, 1] (0.32 s)
- `20.86 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpltxn_yxr/c/w34_6/GT/clip_000`
- `21.17 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpltxn_yxr/c/w34_6/LQ/clip_000`
- `21.77 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.60 s)
- `22.19 s` ⬅️ DDC called sample(loader, 0) → input (5, 682, 512, 3) float32 in [-1, 1]; GT (5, 682, 512, 3) float32 in [-1, 1] (0.41 s)
- `22.21 s` 🔎 source 640×480, bars every 6/10 px: delivered 682×512, periods measured 6.4/10.7 px → scale across ×1.07, down ×1.07
- `22.63 s` ⬅️ DDC called sample(loader, 0) → input (5, 682, 512, 3) float32 in [-1, 1]; GT (5, 682, 512, 3) float32 in [-1, 1] (0.42 s)
- `23.03 s` ⬅️ DDC called sample(loader, 1) → input (5, 682, 512, 3) float32 in [-1, 1]; GT (5, 682, 512, 3) float32 in [-1, 1] (0.40 s)
- `23.54 s` ⬅️ DDC called sample(loader, 2) → input (5, 682, 512, 3) float32 in [-1, 1]; GT (5, 682, 512, 3) float32 in [-1, 1] (0.51 s)
- `24.07 s` ⬅️ DDC called sample(loader, 3) → input (5, 682, 512, 3) float32 in [-1, 1]; GT (5, 682, 512, 3) float32 in [-1, 1] (0.54 s)
- `24.51 s` ⬅️ DDC called sample(loader, 4) → input (5, 682, 512, 3) float32 in [-1, 1]; GT (5, 682, 512, 3) float32 in [-1, 1] (0.44 s)
- `25.03 s` ⬅️ DDC called sample(loader, 5) → input (5, 682, 512, 3) float32 in [-1, 1]; GT (5, 682, 512, 3) float32 in [-1, 1] (0.52 s)
- `25.43 s` ⬅️ DDC called sample(loader, 6) → input (5, 682, 512, 3) float32 in [-1, 1]; GT (5, 682, 512, 3) float32 in [-1, 1] (0.40 s)
- `25.66 s` ⬅️ DDC called sample(loader, 7) → input (5, 682, 512, 3) float32 in [-1, 1]; GT (5, 682, 512, 3) float32 in [-1, 1] (0.24 s)
- `26.08 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpltxn_yxr/c/w916_6/GT/clip_000`
- `26.50 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpltxn_yxr/c/w916_6/LQ/clip_000`
- `27.31 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.81 s)
- `28.01 s` ⬅️ DDC called sample(loader, 0) → input (5, 910, 512, 3) float32 in [-1, 1]; GT (5, 910, 512, 3) float32 in [-1, 1] (0.70 s)
- `28.07 s` 🔎 source 854×480, bars every 6/10 px: delivered 910×512, periods measured 6.4/10.7 px → scale across ×1.07, down ×1.07
- `28.78 s` ⬅️ DDC called sample(loader, 0) → input (5, 910, 512, 3) float32 in [-1, 1]; GT (5, 910, 512, 3) float32 in [-1, 1] (0.70 s)
- `29.31 s` ⬅️ DDC called sample(loader, 1) → input (5, 910, 512, 3) float32 in [-1, 1]; GT (5, 910, 512, 3) float32 in [-1, 1] (0.54 s)
- `29.64 s` ⬅️ DDC called sample(loader, 2) → input (5, 910, 512, 3) float32 in [-1, 1]; GT (5, 910, 512, 3) float32 in [-1, 1] (0.33 s)
- `30.17 s` ⬅️ DDC called sample(loader, 3) → input (5, 910, 512, 3) float32 in [-1, 1]; GT (5, 910, 512, 3) float32 in [-1, 1] (0.54 s)
- `30.77 s` ⬅️ DDC called sample(loader, 4) → input (5, 910, 512, 3) float32 in [-1, 1]; GT (5, 910, 512, 3) float32 in [-1, 1] (0.60 s)
- `31.25 s` ⬅️ DDC called sample(loader, 5) → input (5, 910, 512, 3) float32 in [-1, 1]; GT (5, 910, 512, 3) float32 in [-1, 1] (0.48 s)
- `31.74 s` ⬅️ DDC called sample(loader, 6) → input (5, 910, 512, 3) float32 in [-1, 1]; GT (5, 910, 512, 3) float32 in [-1, 1] (0.49 s)
- `32.40 s` ⬅️ DDC called sample(loader, 7) → input (5, 910, 512, 3) float32 in [-1, 1]; GT (5, 910, 512, 3) float32 in [-1, 1] (0.66 s)
- `36.44 s` 📝 profile, content: the content is rescaled by 1.066 and keeps its proportions

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `36.44 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `36.44 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpltxn_yxr/w/GT/clip_000`
- `36.45 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpltxn_yxr/w/LQ/clip_000`
- `36.46 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `36.50 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 512, 3) float32 in [-1, 0.9294]; GT (5, 512, 512, 3) float32 in [-1, 0.9294] (0.04 s)
- `36.57 s` 🔎 draw 1: DDC read the frame numbers [108, 109, 110, 111, 112] in the delivered frames
- `36.62 s` ⬅️ DDC called sample(loader, 1) → input (5, 512, 512, 3) float32 in [-1, 0.9059]; GT (5, 512, 512, 3) float32 in [-1, 0.9059] (0.05 s)
- `36.69 s` 🔎 draw 2: DDC read the frame numbers [65, 64, 63, 62, 61] in the delivered frames
- `36.74 s` ⬅️ DDC called sample(loader, 2) → input (5, 512, 512, 3) float32 in [-1, 0.9373]; GT (5, 512, 512, 3) float32 in [-1, 0.9373] (0.04 s)
- `36.81 s` 🔎 draw 3: DDC read the frame numbers [116, 117, 118, 119, 120] in the delivered frames
- `36.86 s` ⬅️ DDC called sample(loader, 3) → input (5, 512, 512, 3) float32 in [-1, 0.8824]; GT (5, 512, 512, 3) float32 in [-1, 0.8824] (0.05 s)
- `36.94 s` 🔎 draw 4: DDC read the frame numbers [16, 15, 14, 13, 12] in the delivered frames
- `36.99 s` ⬅️ DDC called sample(loader, 4) → input (5, 512, 512, 3) float32 in [-1, 0.8902]; GT (5, 512, 512, 3) float32 in [-1, 0.8902] (0.05 s)
- `37.06 s` 🔎 draw 5: DDC read the frame numbers [33, 34, 35, 36, 37] in the delivered frames
- `37.10 s` ⬅️ DDC called sample(loader, 5) → input (5, 512, 512, 3) float32 in [-1, 0.9137]; GT (5, 512, 512, 3) float32 in [-1, 0.9137] (0.05 s)
- `37.18 s` 🔎 draw 6: DDC read the frame numbers [82, 81, 80, 79, 78] in the delivered frames
- `37.23 s` ⬅️ DDC called sample(loader, 6) → input (5, 512, 512, 3) float32 in [-1, 0.8902]; GT (5, 512, 512, 3) float32 in [-1, 0.8902] (0.05 s)
- `37.30 s` 🔎 draw 7: DDC read the frame numbers [30, 31, 32, 33, 34] in the delivered frames
- `37.35 s` ⬅️ DDC called sample(loader, 7) → input (5, 512, 512, 3) float32 in [-1, 0.898]; GT (5, 512, 512, 3) float32 in [-1, 0.898] (0.05 s)
- `37.42 s` 🔎 draw 8: DDC read the frame numbers [38, 39, 40, 41, 42] in the delivered frames
- `37.42 s` 📝 profile, window: 5 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `37.42 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `37.43 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpltxn_yxr/i/GT/clip_000`
- `37.44 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpltxn_yxr/i/LQ/clip_000`
- `37.47 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → TrainDataset with 1 item(s) (0.03 s)
- `37.52 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 512, 3) float32 in [-1, 0.0039]; GT (5, 512, 512, 3) float32 in [0.0039, 0.0039] (0.05 s)
- `37.54 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `37.61 s` ⬅️ DDC called sample(loader, 1) → input (5, 512, 512, 3) float32 in [-1, 0.0039]; GT (5, 512, 512, 3) float32 in [0.0039, 0.0039] (0.06 s)
- `37.62 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `37.67 s` ⬅️ DDC called sample(loader, 2) → input (5, 512, 512, 3) float32 in [-1, 0.0039]; GT (5, 512, 512, 3) float32 in [0.0039, 0.0039] (0.05 s)
- `37.69 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `37.77 s` ⬅️ DDC called sample(loader, 3) → input (5, 512, 512, 3) float32 in [-1, 0.0039]; GT (5, 512, 512, 3) float32 in [0.0039, 0.0039] (0.08 s)
- `37.79 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `37.86 s` ⬅️ DDC called sample(loader, 4) → input (5, 512, 512, 3) float32 in [-1, 0.0039]; GT (5, 512, 512, 3) float32 in [0.0039, 0.0039] (0.07 s)
- `37.88 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `37.96 s` ⬅️ DDC called sample(loader, 5) → input (5, 512, 512, 3) float32 in [-1, 0.0039]; GT (5, 512, 512, 3) float32 in [0.0039, 0.0039] (0.08 s)
- `37.98 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `38.05 s` ⬅️ DDC called sample(loader, 6) → input (5, 512, 512, 3) float32 in [-1, 0.0039]; GT (5, 512, 512, 3) float32 in [0.0039, 0.0039] (0.07 s)
- `38.07 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `38.13 s` ⬅️ DDC called sample(loader, 7) → input (5, 512, 512, 3) float32 in [-1, 0.0039]; GT (5, 512, 512, 3) float32 in [0.0039, 0.0039] (0.07 s)
- `38.16 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `38.16 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `38.16 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpltxn_yxr/r/GT/clip_000`
- `38.16 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpltxn_yxr/r/LQ/clip_000`
- `38.16 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `38.17 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `38.22 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 512, 3) float32 in [-1, 0.9294]; GT (5, 512, 512, 3) float32 in [-1, 0.9294] (0.04 s)
- `38.29 s` ⬅️ DDC called sample(loader, 1) → input (5, 512, 512, 3) float32 in [-1, 0.9059]; GT (5, 512, 512, 3) float32 in [-1, 0.9059] (0.05 s)
- `38.35 s` ⬅️ DDC called sample(loader, 2) → input (5, 512, 512, 3) float32 in [-1, 0.9373]; GT (5, 512, 512, 3) float32 in [-1, 0.9373] (0.04 s)
- `38.42 s` ⬅️ DDC called sample(loader, 3) → input (5, 512, 512, 3) float32 in [-1, 0.8824]; GT (5, 512, 512, 3) float32 in [-1, 0.8824] (0.05 s)
- `38.50 s` ⬅️ DDC called sample(loader, 4) → input (5, 512, 512, 3) float32 in [-1, 0.8902]; GT (5, 512, 512, 3) float32 in [-1, 0.8902] (0.06 s)
- `38.58 s` ⬅️ DDC called sample(loader, 5) → input (5, 512, 512, 3) float32 in [-1, 0.9137]; GT (5, 512, 512, 3) float32 in [-1, 0.9137] (0.05 s)
- `38.66 s` ⬅️ DDC called sample(loader, 6) → input (5, 512, 512, 3) float32 in [-1, 0.8902]; GT (5, 512, 512, 3) float32 in [-1, 0.8902] (0.05 s)
- `38.73 s` ⬅️ DDC called sample(loader, 7) → input (5, 512, 512, 3) float32 in [-1, 0.898]; GT (5, 512, 512, 3) float32 in [-1, 0.898] (0.05 s)
- `38.75 s` 🔎 run 1: fingerprint of the 8 items delivered: 254515081918cdbd
- `38.75 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `38.76 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → TrainDataset with 1 item(s) (0.01 s)
- `38.80 s` ⬅️ DDC called sample(loader, 0) → input (5, 512, 512, 3) float32 in [-1, 0.9294]; GT (5, 512, 512, 3) float32 in [-1, 0.9294] (0.04 s)
- `38.87 s` ⬅️ DDC called sample(loader, 1) → input (5, 512, 512, 3) float32 in [-1, 0.9059]; GT (5, 512, 512, 3) float32 in [-1, 0.9059] (0.05 s)
- `38.94 s` ⬅️ DDC called sample(loader, 2) → input (5, 512, 512, 3) float32 in [-1, 0.9373]; GT (5, 512, 512, 3) float32 in [-1, 0.9373] (0.04 s)
- `39.01 s` ⬅️ DDC called sample(loader, 3) → input (5, 512, 512, 3) float32 in [-1, 0.8824]; GT (5, 512, 512, 3) float32 in [-1, 0.8824] (0.05 s)
- `39.09 s` ⬅️ DDC called sample(loader, 4) → input (5, 512, 512, 3) float32 in [-1, 0.8902]; GT (5, 512, 512, 3) float32 in [-1, 0.8902] (0.05 s)
- `39.16 s` ⬅️ DDC called sample(loader, 5) → input (5, 512, 512, 3) float32 in [-1, 0.9137]; GT (5, 512, 512, 3) float32 in [-1, 0.9137] (0.05 s)
- `39.23 s` ⬅️ DDC called sample(loader, 6) → input (5, 512, 512, 3) float32 in [-1, 0.8902]; GT (5, 512, 512, 3) float32 in [-1, 0.8902] (0.05 s)
- `39.31 s` ⬅️ DDC called sample(loader, 7) → input (5, 512, 512, 3) float32 in [-1, 0.898]; GT (5, 512, 512, 3) float32 in [-1, 0.898] (0.06 s)
- `39.33 s` 🔎 run 2: fingerprint of the 8 items delivered: 254515081918cdbd
- `39.33 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

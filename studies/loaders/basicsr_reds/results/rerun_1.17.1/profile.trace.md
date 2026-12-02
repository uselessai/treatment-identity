# What DDC did, step by step: basicsr.REDSDataset

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_basicsr_reds.py:BasicSRRedsAdapter --adapter-args '{"basicsr_root": "/home/laura/02ImproveData/zBasicSR"}' --out studies/loaders/basicsr_reds/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 6 steps in 7.9 s: DDC wrote 28 fixture(s), called your loader's `build` 15 time(s) and `sample` 83 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 3 | [Profile · content scale](#step-3) | 20 | 10 | 50 |  |
| 4 | [Profile · frame window](#step-4) | 2 | 1 | 8 |  |
| 5 | [Profile · input source](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · same items twice](#step-6) | 2 | 2 | 16 |  |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.81 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.18 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpvucerbnk/s/GT/clip_000`
- `2.56 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpvucerbnk/s/LQ/clip_000`
- `2.57 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.01 s)
- `2.60 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.03 s)
- `2.60 s` 🔎 input: one frame [256, 256, 3], 5 frame(s), values from 0.0 to 255.0, 3 channel(s)
- `2.60 s` 🔎 GT: one frame [256, 256, 3], 5 frame(s), values from 0.0 to 255.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.60 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.60 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.02 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvucerbnk/c/w169_6/GT/clip_000`
- `3.44 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvucerbnk/c/w169_6/LQ/clip_000`
- `3.45 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.01 s)
- `3.48 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.03 s)
- `3.78 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvucerbnk/c/w169_12/GT/clip_000`
- `4.08 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvucerbnk/c/w169_12/LQ/clip_000`
- `4.09 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.01 s)
- `4.11 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `4.11 s` 🔎 source 480×854, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.8 px → scale across ×1.01, down ×0.99
- `4.13 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `4.15 s` ⬅️ DDC called sample(loader, 1) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `4.17 s` ⬅️ DDC called sample(loader, 2) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `4.19 s` ⬅️ DDC called sample(loader, 3) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `4.21 s` ⬅️ DDC called sample(loader, 4) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `4.23 s` ⬅️ DDC called sample(loader, 5) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `4.25 s` ⬅️ DDC called sample(loader, 6) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `4.29 s` ⬅️ DDC called sample(loader, 7) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.04 s)
- `4.60 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvucerbnk/c/w43_6/GT/clip_000`
- `4.92 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvucerbnk/c/w43_6/LQ/clip_000`
- `4.92 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.01 s)
- `4.94 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `5.16 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvucerbnk/c/w43_12/GT/clip_000`
- `5.38 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvucerbnk/c/w43_12/LQ/clip_000`
- `5.38 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.00 s)
- `5.40 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `5.40 s` 🔎 source 480×640, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.8 px → scale across ×1.01, down ×0.99
- `5.42 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `5.43 s` ⬅️ DDC called sample(loader, 1) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `5.45 s` ⬅️ DDC called sample(loader, 2) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `5.46 s` ⬅️ DDC called sample(loader, 3) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `5.48 s` ⬅️ DDC called sample(loader, 4) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `5.49 s` ⬅️ DDC called sample(loader, 5) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `5.51 s` ⬅️ DDC called sample(loader, 6) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `5.52 s` ⬅️ DDC called sample(loader, 7) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `5.77 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpvucerbnk/c/w11_6/GT/clip_000`
- `6.01 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpvucerbnk/c/w11_6/LQ/clip_000`
- `6.02 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.01 s)
- `6.04 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `6.20 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpvucerbnk/c/w11_12/GT/clip_000`
- `6.36 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpvucerbnk/c/w11_12/LQ/clip_000`
- `6.36 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.00 s)
- `6.37 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `6.37 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `6.38 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `6.39 s` ⬅️ DDC called sample(loader, 1) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `6.41 s` ⬅️ DDC called sample(loader, 2) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `6.42 s` ⬅️ DDC called sample(loader, 3) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `6.43 s` ⬅️ DDC called sample(loader, 4) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `6.45 s` ⬅️ DDC called sample(loader, 5) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `6.46 s` ⬅️ DDC called sample(loader, 6) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `6.48 s` ⬅️ DDC called sample(loader, 7) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `6.81 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpvucerbnk/c/w34_6/GT/clip_000`
- `7.15 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpvucerbnk/c/w34_6/LQ/clip_000`
- `7.16 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.01 s)
- `7.18 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `7.41 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpvucerbnk/c/w34_12/GT/clip_000`
- `7.63 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpvucerbnk/c/w34_12/LQ/clip_000`
- `7.64 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.00 s)
- `7.65 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `7.65 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.8 px → scale across ×1.01, down ×0.99
- `7.67 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `7.69 s` ⬅️ DDC called sample(loader, 1) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `7.70 s` ⬅️ DDC called sample(loader, 2) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `7.72 s` ⬅️ DDC called sample(loader, 3) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `7.73 s` ⬅️ DDC called sample(loader, 4) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `7.75 s` ⬅️ DDC called sample(loader, 5) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `7.76 s` ⬅️ DDC called sample(loader, 6) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `7.78 s` ⬅️ DDC called sample(loader, 7) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.01 s)
- `8.21 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpvucerbnk/c/w916_6/GT/clip_000`
- `8.64 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpvucerbnk/c/w916_6/LQ/clip_000`
- `8.65 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.01 s)
- `8.68 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.03 s)
- `8.97 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpvucerbnk/c/w916_12/GT/clip_000`
- `9.27 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpvucerbnk/c/w916_12/LQ/clip_000`
- `9.28 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 100 item(s) (0.01 s)
- `9.30 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.03 s)
- `9.30 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.8 px → scale across ×1.01, down ×0.99
- `9.33 s` ⬅️ DDC called sample(loader, 0) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.03 s)
- `9.35 s` ⬅️ DDC called sample(loader, 1) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.03 s)
- `9.38 s` ⬅️ DDC called sample(loader, 2) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `9.40 s` ⬅️ DDC called sample(loader, 3) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `9.42 s` ⬅️ DDC called sample(loader, 4) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `9.44 s` ⬅️ DDC called sample(loader, 5) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `9.46 s` ⬅️ DDC called sample(loader, 6) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `9.48 s` ⬅️ DDC called sample(loader, 7) → input (5, 256, 256, 3) float32 in [0, 255]; GT (5, 256, 256, 3) float32 in [0, 255] (0.02 s)
- `9.63 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `9.63 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.64 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpvucerbnk/w/GT/clip_000`
- `9.65 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpvucerbnk/w/LQ/clip_000`
- `9.65 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 128 item(s) (0.00 s)
- `9.65 s` ⬅️ DDC called sample(loader, 0) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.65 s` 🔎 draw 1: DDC read the frame numbers [97, 97, 97, 97, 97] in the delivered frames
- `9.65 s` ⬅️ DDC called sample(loader, 1) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.65 s` 🔎 draw 2: DDC read the frame numbers [65, 65, 65, 65, 65] in the delivered frames
- `9.65 s` ⬅️ DDC called sample(loader, 2) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.65 s` 🔎 draw 3: DDC read the frame numbers [2, 2, 2, 2, 2] in the delivered frames
- `9.65 s` ⬅️ DDC called sample(loader, 3) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.65 s` 🔎 draw 4: DDC read the frame numbers [3, 3, 3, 3, 3] in the delivered frames
- `9.65 s` ⬅️ DDC called sample(loader, 4) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.65 s` 🔎 draw 5: DDC read the frame numbers [4, 4, 4, 4, 4] in the delivered frames
- `9.65 s` ⬅️ DDC called sample(loader, 5) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.66 s` 🔎 draw 6: DDC read the frame numbers [5, 5, 5, 5, 5] in the delivered frames
- `9.66 s` ⬅️ DDC called sample(loader, 6) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.66 s` 🔎 draw 7: DDC read the frame numbers [6, 6, 6, 6, 6] in the delivered frames
- `9.66 s` ⬅️ DDC called sample(loader, 7) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.66 s` 🔎 draw 8: DDC read the frame numbers [7, 7, 7, 7, 7] in the delivered frames
- `9.66 s` 📝 profile, window: 5 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `9.66 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.67 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpvucerbnk/i/GT/clip_000`
- `9.68 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpvucerbnk/i/LQ/clip_000`
- `9.68 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → REDSDataset with 128 item(s) (0.00 s)
- `9.68 s` ⬅️ DDC called sample(loader, 0) → input (5, 128, 128, 3) float32 in [0, 255]; GT (5, 128, 128, 3) float32 in [128, 128] (0.00 s)
- `9.68 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.68 s` ⬅️ DDC called sample(loader, 1) → input (5, 128, 128, 3) float32 in [0, 255]; GT (5, 128, 128, 3) float32 in [128, 128] (0.00 s)
- `9.68 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.69 s` ⬅️ DDC called sample(loader, 2) → input (5, 128, 128, 3) float32 in [0, 255]; GT (5, 128, 128, 3) float32 in [128, 128] (0.00 s)
- `9.69 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.69 s` ⬅️ DDC called sample(loader, 3) → input (5, 128, 128, 3) float32 in [0, 255]; GT (5, 128, 128, 3) float32 in [128, 128] (0.00 s)
- `9.69 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.69 s` ⬅️ DDC called sample(loader, 4) → input (5, 128, 128, 3) float32 in [0, 255]; GT (5, 128, 128, 3) float32 in [128, 128] (0.00 s)
- `9.69 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.69 s` ⬅️ DDC called sample(loader, 5) → input (5, 128, 128, 3) float32 in [0, 255]; GT (5, 128, 128, 3) float32 in [128, 128] (0.00 s)
- `9.69 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.69 s` ⬅️ DDC called sample(loader, 6) → input (5, 128, 128, 3) float32 in [0, 255]; GT (5, 128, 128, 3) float32 in [128, 128] (0.00 s)
- `9.69 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.69 s` ⬅️ DDC called sample(loader, 7) → input (5, 128, 128, 3) float32 in [0, 255]; GT (5, 128, 128, 3) float32 in [128, 128] (0.00 s)
- `9.70 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `9.70 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `9.70 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpvucerbnk/r/GT/clip_000`
- `9.70 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpvucerbnk/r/LQ/clip_000`
- `9.70 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.70 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 128 item(s) (0.00 s)
- `9.70 s` ⬅️ DDC called sample(loader, 0) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.70 s` ⬅️ DDC called sample(loader, 1) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.70 s` ⬅️ DDC called sample(loader, 2) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 3) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 4) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 5) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 6) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 7) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` 🔎 run 1: fingerprint of the 8 items delivered: 026cfb36b4ed941c
- `9.71 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.71 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → REDSDataset with 128 item(s) (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 0) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 1) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 2) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 3) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 4) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 5) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 6) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` ⬅️ DDC called sample(loader, 7) → input (5, 64, 64, 3) float32 in [0, 255]; GT (5, 64, 64, 3) float32 in [0, 255] (0.00 s)
- `9.71 s` 🔎 run 2: fingerprint of the 8 items delivered: 026cfb36b4ed941c
- `9.71 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

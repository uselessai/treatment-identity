# What DDC did, step by step: zerodce.lowlight_loader

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_zerodce.py:ZeroDceAdapter --adapter-args '{"root": "/home/laura/02ImproveData/zZero-DCE/Zero-DCE_code"}' --out studies/loaders/zerodce/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 6 steps in 12.8 s: DDC wrote 34 fixture(s), called your loader's `build` 18 time(s) and `sample` 86 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 3 | [Profile · content scale](#step-3) | 26 | 13 | 53 |  |
| 4 | [Profile · frame window](#step-4) | 2 | 1 | 8 |  |
| 5 | [Profile · input source](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · same items twice](#step-6) | 2 | 2 | 16 |  |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `0.62 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `0.99 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpo8cy5kn7/s/GT/clip_000`
- `1.36 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpo8cy5kn7/s/LQ/clip_000`
- `1.70 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.34 s)
- `1.70 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0.1373, 1]; GT none (0.00 s)
- `1.70 s` 🔎 input: one frame [256, 256, 3], 1 frame(s), values from 0.137 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `1.70 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `1.71 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.14 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpo8cy5kn7/c/w169_6/GT/clip_000`
- `2.58 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpo8cy5kn7/c/w169_6/LQ/clip_000`
- `3.03 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.45 s)
- `3.04 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `3.34 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpo8cy5kn7/c/w169_12/GT/clip_000`
- `3.64 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpo8cy5kn7/c/w169_12/LQ/clip_000`
- `3.98 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.33 s)
- `3.98 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `4.21 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpo8cy5kn7/c/w169_24/GT/clip_000`
- `4.45 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpo8cy5kn7/c/w169_24/LQ/clip_000`
- `4.71 s` ➡️ DDC called build(gt_root=…/w169_24/GT, lq_root=…/w169_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.25 s)
- `4.71 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `4.71 s` 🔎 source 480×854, bars every 24/40 px: delivered 256×256, periods measured 7.2/21.3 px → scale across ×0.30, down ×0.53
- `4.72 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `4.72 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `4.72 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `4.73 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `4.73 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `4.74 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `4.74 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `4.74 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `5.06 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpo8cy5kn7/c/w43_6/GT/clip_000`
- `5.38 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpo8cy5kn7/c/w43_6/LQ/clip_000`
- `5.72 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.33 s)
- `5.72 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `5.95 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpo8cy5kn7/c/w43_12/GT/clip_000`
- `6.18 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpo8cy5kn7/c/w43_12/LQ/clip_000`
- `6.44 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.25 s)
- `6.44 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `6.62 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpo8cy5kn7/c/w43_24/GT/clip_000`
- `6.80 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpo8cy5kn7/c/w43_24/LQ/clip_000`
- `7.00 s` ➡️ DDC called build(gt_root=…/w43_24/GT, lq_root=…/w43_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.20 s)
- `7.00 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `7.00 s` 🔎 source 480×640, bars every 24/40 px: delivered 256×256, periods measured 9.5/21.3 px → scale across ×0.40, down ×0.53
- `7.01 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `7.01 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `7.01 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `7.02 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `7.02 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `7.02 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `7.03 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `7.03 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `7.29 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpo8cy5kn7/c/w11_6/GT/clip_000`
- `7.55 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpo8cy5kn7/c/w11_6/LQ/clip_000`
- `7.81 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.26 s)
- `7.82 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `7.98 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpo8cy5kn7/c/w11_12/GT/clip_000`
- `8.14 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpo8cy5kn7/c/w11_12/LQ/clip_000`
- `8.34 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.19 s)
- `8.34 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `8.34 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 6.4/10.7 px → scale across ×0.53, down ×0.53
- `8.34 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `8.35 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `8.35 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `8.35 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `8.36 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `8.36 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `8.36 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `8.37 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `8.70 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpo8cy5kn7/c/w34_6/GT/clip_000`
- `9.03 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpo8cy5kn7/c/w34_6/LQ/clip_000`
- `9.37 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.34 s)
- `9.37 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `9.60 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpo8cy5kn7/c/w34_12/GT/clip_000`
- `9.82 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpo8cy5kn7/c/w34_12/LQ/clip_000`
- `10.07 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.25 s)
- `10.08 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `10.08 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 6.4/8.0 px → scale across ×0.53, down ×0.40
- `10.08 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `10.09 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `10.09 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `10.09 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `10.10 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `10.10 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `10.11 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `10.11 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `10.55 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpo8cy5kn7/c/w916_6/GT/clip_000`
- `10.99 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpo8cy5kn7/c/w916_6/LQ/clip_000`
- `11.44 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.45 s)
- `11.45 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 0.9765]; GT none (0.01 s)
- `11.75 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpo8cy5kn7/c/w916_12/GT/clip_000`
- `12.05 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpo8cy5kn7/c/w916_12/LQ/clip_000`
- `12.39 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.34 s)
- `12.40 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `12.64 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpo8cy5kn7/c/w916_24/GT/clip_000`
- `12.88 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpo8cy5kn7/c/w916_24/LQ/clip_000`
- `13.14 s` ➡️ DDC called build(gt_root=…/w916_24/GT, lq_root=…/w916_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 100 item(s) (0.26 s)
- `13.14 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `13.14 s` 🔎 source 854×480, bars every 24/40 px: delivered 256×256, periods measured 12.8/12.1 px → scale across ×0.53, down ×0.30
- `13.15 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `13.15 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `13.15 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `13.16 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `13.16 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `13.17 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `13.17 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `13.18 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.01 s)
- `13.30 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `13.30 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.30 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpo8cy5kn7/w/GT/clip_000`
- `13.30 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpo8cy5kn7/w/LQ/clip_000`
- `13.32 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 128 item(s) (0.01 s)
- `13.32 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.32 s` 🔎 draw 1: DDC read the frame numbers [79] in the delivered frames
- `13.32 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.33 s` 🔎 draw 2: DDC read the frame numbers [84] in the delivered frames
- `13.33 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.33 s` 🔎 draw 3: DDC read the frame numbers [19] in the delivered frames
- `13.33 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.33 s` 🔎 draw 4: DDC read the frame numbers [55] in the delivered frames
- `13.33 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.34 s` 🔎 draw 5: DDC read the frame numbers [98] in the delivered frames
- `13.34 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.34 s` 🔎 draw 6: DDC read the frame numbers [113] in the delivered frames
- `13.34 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.34 s` 🔎 draw 7: DDC read the frame numbers [73] in the delivered frames
- `13.34 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.34 s` 🔎 draw 8: DDC read the frame numbers [104] in the delivered frames
- `13.34 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `13.34 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.35 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpo8cy5kn7/i/GT/clip_000`
- `13.36 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpo8cy5kn7/i/LQ/clip_000`
- `13.39 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → lowlight_loader with 128 item(s) (0.02 s)
- `13.39 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.39 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `13.39 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.39 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `13.39 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.39 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `13.39 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.39 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `13.39 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.39 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `13.40 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.40 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `13.40 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.40 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `13.40 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.40 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.77 (not the checkerboard)
- `13.40 s` 📝 profile, input_source: zero-reference: no target exists for the comparison

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `13.40 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpo8cy5kn7/r/GT/clip_000`
- `13.41 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpo8cy5kn7/r/LQ/clip_000`
- `13.41 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.42 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 128 item(s) (0.01 s)
- `13.42 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.42 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.42 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.43 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.43 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.43 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.43 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.43 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.43 s` 🔎 run 1: fingerprint of the 8 items delivered: 53cd9c2e5d45b448
- `13.43 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `13.43 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → lowlight_loader with 128 item(s) (0.00 s)
- `13.43 s` ⬅️ DDC called sample(loader, 0) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.43 s` ⬅️ DDC called sample(loader, 1) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.44 s` ⬅️ DDC called sample(loader, 2) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.44 s` ⬅️ DDC called sample(loader, 3) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.44 s` ⬅️ DDC called sample(loader, 4) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.44 s` ⬅️ DDC called sample(loader, 5) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.44 s` ⬅️ DDC called sample(loader, 6) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.44 s` ⬅️ DDC called sample(loader, 7) → input (3, 256, 256) float32 in [0, 1]; GT none (0.00 s)
- `13.44 s` 🔎 run 2: fingerprint of the 8 items delivered: 53cd9c2e5d45b448
- `13.44 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

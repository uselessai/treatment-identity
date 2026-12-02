# What DDC did, step by step: vrt.VideoRecurrentTrainDataset(kair)

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_vrt.py:VrtTrainAdapter --adapter-args '{"kair_root": "/home/laura/02ImproveData/zKAIR"}' --out studies/loaders/vrt/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 6 steps in 17.0 s: DDC wrote 28 fixture(s), called your loader's `build` 15 time(s) and `sample` 83 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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

- `2.48 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.84 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpxbp_rn36/s/GT/clip_000`
- `3.21 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpxbp_rn36/s/LQ/clip_000`
- `4.16 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (0.95 s)
- `4.18 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0.5922, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `4.18 s` 🔎 input: one frame [64, 64, 3], 5 frame(s), values from 0.592 to 1.0, 3 channel(s)
- `4.18 s` 🔎 GT: one frame [256, 256, 3], 5 frame(s), values from 0.0 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `4.18 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `4.18 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.60 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpxbp_rn36/c/w169_6/GT/clip_000`
- `5.02 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpxbp_rn36/c/w169_6/LQ/clip_000`
- `6.16 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (1.14 s)
- `6.18 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.03 s)
- `6.48 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpxbp_rn36/c/w169_12/GT/clip_000`
- `6.78 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpxbp_rn36/c/w169_12/LQ/clip_000`
- `7.56 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (0.77 s)
- `7.58 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `7.58 s` 🔎 source 480×854, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `7.59 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `7.61 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `7.63 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `7.65 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `7.67 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `7.68 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `7.70 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `7.72 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `8.03 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpxbp_rn36/c/w43_6/GT/clip_000`
- `8.34 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpxbp_rn36/c/w43_6/LQ/clip_000`
- `9.17 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (0.83 s)
- `9.19 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `9.40 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpxbp_rn36/c/w43_12/GT/clip_000`
- `9.62 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpxbp_rn36/c/w43_12/LQ/clip_000`
- `10.21 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (0.59 s)
- `10.22 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `10.23 s` 🔎 source 480×640, bars every 12/20 px: delivered 256×256, periods measured 19.8/12.1 px → scale across ×1.65, down ×0.61
- `10.24 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `10.25 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `10.27 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `10.28 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `10.29 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `10.31 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `10.32 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `10.34 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `10.58 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpxbp_rn36/c/w11_6/GT/clip_000`
- `10.83 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpxbp_rn36/c/w11_6/LQ/clip_000`
- `11.46 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (0.64 s)
- `11.48 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `11.64 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpxbp_rn36/c/w11_12/GT/clip_000`
- `11.80 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpxbp_rn36/c/w11_12/LQ/clip_000`
- `12.24 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (0.44 s)
- `12.25 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `12.25 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 12.1/19.7 px → scale across ×1.01, down ×0.99
- `12.26 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `12.27 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `12.28 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `12.29 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `12.30 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `12.31 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `12.32 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `12.33 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `12.66 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpxbp_rn36/c/w34_6/GT/clip_000`
- `13.00 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpxbp_rn36/c/w34_6/LQ/clip_000`
- `13.85 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (0.86 s)
- `13.87 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `14.10 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpxbp_rn36/c/w34_12/GT/clip_000`
- `14.31 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpxbp_rn36/c/w34_12/LQ/clip_000`
- `14.90 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (0.58 s)
- `14.91 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `14.91 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `14.93 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `14.94 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `14.95 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `14.97 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `14.98 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `14.99 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `15.01 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `15.02 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `15.46 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpxbp_rn36/c/w916_6/GT/clip_000`
- `15.89 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpxbp_rn36/c/w916_6/LQ/clip_000`
- `17.03 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (1.13 s)
- `17.05 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `17.37 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpxbp_rn36/c/w916_12/GT/clip_000`
- `17.68 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpxbp_rn36/c/w916_12/LQ/clip_000`
- `18.46 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 100 item(s) (0.78 s)
- `18.48 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `18.48 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 19.7/12.1 px → scale across ×1.64, down ×0.61
- `18.50 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `18.52 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `18.53 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `18.55 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `18.57 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `18.59 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `18.60 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `18.62 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.02 s)
- `18.75 s` 📝 profile, content: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees)

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `18.75 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `18.75 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpxbp_rn36/w/GT/clip_000`
- `18.76 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpxbp_rn36/w/LQ/clip_000`
- `18.82 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 128 item(s) (0.06 s)
- `18.82 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.01 s)
- `18.83 s` 🔎 draw 1: DDC read the frame numbers [0, 1, 2, 3, 4] in the delivered frames
- `18.84 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `18.85 s` 🔎 draw 2: DDC read the frame numbers [1, 2, 3, 4, 5] in the delivered frames
- `18.85 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `18.86 s` 🔎 draw 3: DDC read the frame numbers [2, 3, 4, 5, 6] in the delivered frames
- `18.86 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `18.87 s` 🔎 draw 4: DDC read the frame numbers [3, 4, 5, 6, 7] in the delivered frames
- `18.88 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `18.89 s` 🔎 draw 5: DDC read the frame numbers [4, 5, 6, 7, 8] in the delivered frames
- `18.89 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `18.90 s` 🔎 draw 6: DDC read the frame numbers [5, 6, 7, 8, 9] in the delivered frames
- `18.90 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `18.91 s` 🔎 draw 7: DDC read the frame numbers [6, 7, 8, 9, 10] in the delivered frames
- `18.92 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `18.93 s` 🔎 draw 8: DDC read the frame numbers [7, 8, 9, 10, 11] in the delivered frames
- `18.93 s` 📝 profile, window: 5 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `18.93 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `18.93 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpxbp_rn36/i/GT/clip_000`
- `18.95 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpxbp_rn36/i/LQ/clip_000`
- `19.16 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → VideoRecurrentTrainDataset with 128 item(s) (0.21 s)
- `19.17 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
- `19.17 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `19.18 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
- `19.18 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `19.18 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
- `19.18 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `19.19 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
- `19.19 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `19.20 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
- `19.20 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `19.21 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
- `19.21 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `19.22 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
- `19.22 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `19.22 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0.502, 0.502] (0.01 s)
- `19.22 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `19.22 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `19.23 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpxbp_rn36/r/GT/clip_000`
- `19.23 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpxbp_rn36/r/LQ/clip_000`
- `19.23 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `19.29 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 128 item(s) (0.06 s)
- `19.29 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.30 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.30 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.31 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.31 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.32 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.32 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.33 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.33 s` 🔎 run 1: fingerprint of the 8 items delivered: fd7c6d7763af4d3e
- `19.33 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `19.39 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → VideoRecurrentTrainDataset with 128 item(s) (0.06 s)
- `19.39 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.40 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.41 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.41 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.41 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.42 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.43 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.43 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 256, 256) float32 in [0, 1] (0.00 s)
- `19.43 s` 🔎 run 2: fingerprint of the 8 items delivered: fd7c6d7763af4d3e
- `19.43 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

# What DDC did, step by step: ddcolor.LabDataset

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_ddcolor_lab.py:DDColorLabAdapter --adapter-args '{"root": "/home/laura/02ImproveData/zDDColor"}' --out studies/loaders/ddcolor_lab/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 6 steps in 15.4 s: DDC wrote 34 fixture(s), called your loader's `build` 18 time(s) and `sample` 86 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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

- `1.03 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.41 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp0m_o8jef/s/GT/clip_000`
- `1.78 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp0m_o8jef/s/LQ/clip_000`
- `2.41 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.63 s)
- `2.42 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [36.6312, 78.1985]; GT (256, 256, 2) float64 in [-100.564, 90.5788] (0.01 s)
- `2.42 s` 🔎 input: one frame [256, 256, 1], 1 frame(s), values from 36.631 to 78.198, 1 channel(s)
- `2.42 s` 🔎 GT: one frame [256, 256, 2], 1 frame(s), values from -100.564 to 90.579, 2 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.42 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.42 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.85 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp0m_o8jef/c/w169_6/GT/clip_000`
- `3.28 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp0m_o8jef/c/w169_6/LQ/clip_000`
- `4.00 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.72 s)
- `4.01 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `4.31 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp0m_o8jef/c/w169_12/GT/clip_000`
- `4.64 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp0m_o8jef/c/w169_12/LQ/clip_000`
- `5.15 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.51 s)
- `5.16 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `5.40 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp0m_o8jef/c/w169_24/GT/clip_000`
- `5.66 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp0m_o8jef/c/w169_24/LQ/clip_000`
- `6.04 s` ➡️ DDC called build(gt_root=…/w169_24/GT, lq_root=…/w169_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.38 s)
- `6.05 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `6.05 s` 🔎 source 480×854, bars every 24/40 px: delivered 256×256, periods measured 7.2/21.3 px → scale across ×0.30, down ×0.53
- `6.06 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `6.06 s` ⬅️ DDC called sample(loader, 1) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `6.07 s` ⬅️ DDC called sample(loader, 2) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `6.07 s` ⬅️ DDC called sample(loader, 3) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `6.08 s` ⬅️ DDC called sample(loader, 4) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `6.08 s` ⬅️ DDC called sample(loader, 5) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `6.09 s` ⬅️ DDC called sample(loader, 6) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `6.09 s` ⬅️ DDC called sample(loader, 7) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `6.44 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp0m_o8jef/c/w43_6/GT/clip_000`
- `6.75 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp0m_o8jef/c/w43_6/LQ/clip_000`
- `7.28 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.53 s)
- `7.29 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `7.52 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp0m_o8jef/c/w43_12/GT/clip_000`
- `7.74 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp0m_o8jef/c/w43_12/LQ/clip_000`
- `8.11 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.37 s)
- `8.12 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `8.33 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp0m_o8jef/c/w43_24/GT/clip_000`
- `8.51 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp0m_o8jef/c/w43_24/LQ/clip_000`
- `8.79 s` ➡️ DDC called build(gt_root=…/w43_24/GT, lq_root=…/w43_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.28 s)
- `8.80 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `8.80 s` 🔎 source 480×640, bars every 24/40 px: delivered 256×256, periods measured 9.5/21.3 px → scale across ×0.40, down ×0.53
- `8.81 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `8.81 s` ⬅️ DDC called sample(loader, 1) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `8.82 s` ⬅️ DDC called sample(loader, 2) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `8.82 s` ⬅️ DDC called sample(loader, 3) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `8.83 s` ⬅️ DDC called sample(loader, 4) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `8.83 s` ⬅️ DDC called sample(loader, 5) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `8.84 s` ⬅️ DDC called sample(loader, 6) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `8.84 s` ⬅️ DDC called sample(loader, 7) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `9.11 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp0m_o8jef/c/w11_6/GT/clip_000`
- `9.37 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp0m_o8jef/c/w11_6/LQ/clip_000`
- `9.79 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.42 s)
- `9.80 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `9.96 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp0m_o8jef/c/w11_12/GT/clip_000`
- `10.13 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp0m_o8jef/c/w11_12/LQ/clip_000`
- `10.41 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.28 s)
- `10.41 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `10.41 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 6.4/10.7 px → scale across ×0.53, down ×0.53
- `10.42 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `10.42 s` ⬅️ DDC called sample(loader, 1) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `10.43 s` ⬅️ DDC called sample(loader, 2) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `10.43 s` ⬅️ DDC called sample(loader, 3) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `10.44 s` ⬅️ DDC called sample(loader, 4) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `10.44 s` ⬅️ DDC called sample(loader, 5) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `10.44 s` ⬅️ DDC called sample(loader, 6) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `10.45 s` ⬅️ DDC called sample(loader, 7) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `10.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp0m_o8jef/c/w34_6/GT/clip_000`
- `11.11 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp0m_o8jef/c/w34_6/LQ/clip_000`
- `11.66 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.55 s)
- `11.67 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `11.89 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp0m_o8jef/c/w34_12/GT/clip_000`
- `12.12 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp0m_o8jef/c/w34_12/LQ/clip_000`
- `12.48 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.36 s)
- `12.49 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `12.49 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 6.4/8.0 px → scale across ×0.53, down ×0.40
- `12.49 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `12.50 s` ⬅️ DDC called sample(loader, 1) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `12.51 s` ⬅️ DDC called sample(loader, 2) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `12.51 s` ⬅️ DDC called sample(loader, 3) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `12.52 s` ⬅️ DDC called sample(loader, 4) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `12.52 s` ⬅️ DDC called sample(loader, 5) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `12.53 s` ⬅️ DDC called sample(loader, 6) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `12.53 s` ⬅️ DDC called sample(loader, 7) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `12.97 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp0m_o8jef/c/w916_6/GT/clip_000`
- `13.43 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp0m_o8jef/c/w916_6/LQ/clip_000`
- `14.17 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.74 s)
- `14.18 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `14.48 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp0m_o8jef/c/w916_12/GT/clip_000`
- `14.77 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp0m_o8jef/c/w916_12/LQ/clip_000`
- `15.26 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.48 s)
- `15.27 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `15.50 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp0m_o8jef/c/w916_24/GT/clip_000`
- `15.73 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp0m_o8jef/c/w916_24/LQ/clip_000`
- `16.11 s` ➡️ DDC called build(gt_root=…/w916_24/GT, lq_root=…/w916_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 100 item(s) (0.37 s)
- `16.12 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `16.12 s` 🔎 source 854×480, bars every 24/40 px: delivered 256×256, periods measured 12.8/12.1 px → scale across ×0.53, down ×0.30
- `16.12 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `16.13 s` ⬅️ DDC called sample(loader, 1) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `16.13 s` ⬅️ DDC called sample(loader, 2) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `16.14 s` ⬅️ DDC called sample(loader, 3) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `16.14 s` ⬅️ DDC called sample(loader, 4) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `16.15 s` ⬅️ DDC called sample(loader, 5) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `16.15 s` ⬅️ DDC called sample(loader, 6) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `16.16 s` ⬅️ DDC called sample(loader, 7) → input (256, 256, 1) float64 in [0, 100]; GT (256, 256, 2) float64 in [-93.4962, 85.7803] (0.01 s)
- `16.25 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `16.25 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.25 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp0m_o8jef/w/GT/clip_000`
- `16.25 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp0m_o8jef/w/LQ/clip_000`
- `16.26 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 128 item(s) (0.01 s)
- `16.26 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 88.8679]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.26 s` 🔎 draw 1: DDC read the frame numbers [128] in the delivered frames
- `16.27 s` ⬅️ DDC called sample(loader, 1) → input (256, 256, 1) float64 in [0, 88.9121]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.27 s` 🔎 draw 2: DDC read the frame numbers [128] in the delivered frames
- `16.27 s` ⬅️ DDC called sample(loader, 2) → input (256, 256, 1) float64 in [0, 88.9563]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.27 s` 🔎 draw 3: DDC read the frame numbers [128] in the delivered frames
- `16.27 s` ⬅️ DDC called sample(loader, 3) → input (256, 256, 1) float64 in [0, 89.0005]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.27 s` 🔎 draw 4: DDC read the frame numbers [128] in the delivered frames
- `16.27 s` ⬅️ DDC called sample(loader, 4) → input (256, 256, 1) float64 in [0, 89.0447]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.27 s` 🔎 draw 5: DDC read the frame numbers [128] in the delivered frames
- `16.27 s` ⬅️ DDC called sample(loader, 5) → input (256, 256, 1) float64 in [0, 89.0889]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.28 s` 🔎 draw 6: DDC read the frame numbers [128] in the delivered frames
- `16.28 s` ⬅️ DDC called sample(loader, 6) → input (256, 256, 1) float64 in [0, 89.1331]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.28 s` 🔎 draw 7: DDC read the frame numbers [128] in the delivered frames
- `16.28 s` ⬅️ DDC called sample(loader, 7) → input (256, 256, 1) float64 in [0, 89.1773]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.28 s` 🔎 draw 8: DDC read the frame numbers [128] in the delivered frames
- `16.28 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `16.28 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.29 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp0m_o8jef/i/GT/clip_000`
- `16.30 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp0m_o8jef/i/LQ/clip_000`
- `16.32 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → LabDataset with 128 item(s) (0.02 s)
- `16.32 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [53.585, 53.585]; GT (256, 256, 2) float64 in [-0.0015, 0.0028] (0.00 s)
- `16.32 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.32 s` ⬅️ DDC called sample(loader, 1) → input (256, 256, 1) float64 in [53.585, 53.585]; GT (256, 256, 2) float64 in [-0.0015, 0.0028] (0.00 s)
- `16.32 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.33 s` ⬅️ DDC called sample(loader, 2) → input (256, 256, 1) float64 in [53.585, 53.585]; GT (256, 256, 2) float64 in [-0.0015, 0.0028] (0.00 s)
- `16.33 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.33 s` ⬅️ DDC called sample(loader, 3) → input (256, 256, 1) float64 in [53.585, 53.585]; GT (256, 256, 2) float64 in [-0.0015, 0.0028] (0.00 s)
- `16.33 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.34 s` ⬅️ DDC called sample(loader, 4) → input (256, 256, 1) float64 in [53.585, 53.585]; GT (256, 256, 2) float64 in [-0.0015, 0.0028] (0.00 s)
- `16.34 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.34 s` ⬅️ DDC called sample(loader, 5) → input (256, 256, 1) float64 in [53.585, 53.585]; GT (256, 256, 2) float64 in [-0.0015, 0.0028] (0.00 s)
- `16.34 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.34 s` ⬅️ DDC called sample(loader, 6) → input (256, 256, 1) float64 in [53.585, 53.585]; GT (256, 256, 2) float64 in [-0.0015, 0.0028] (0.00 s)
- `16.34 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.34 s` ⬅️ DDC called sample(loader, 7) → input (256, 256, 1) float64 in [53.585, 53.585]; GT (256, 256, 2) float64 in [-0.0015, 0.0028] (0.00 s)
- `16.34 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `16.34 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `16.35 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp0m_o8jef/r/GT/clip_000`
- `16.35 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp0m_o8jef/r/LQ/clip_000`
- `16.35 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.36 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 128 item(s) (0.01 s)
- `16.36 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 88.8679]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.36 s` ⬅️ DDC called sample(loader, 1) → input (256, 256, 1) float64 in [0, 88.9121]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.36 s` ⬅️ DDC called sample(loader, 2) → input (256, 256, 1) float64 in [0, 88.9563]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.37 s` ⬅️ DDC called sample(loader, 3) → input (256, 256, 1) float64 in [0, 89.0005]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.37 s` ⬅️ DDC called sample(loader, 4) → input (256, 256, 1) float64 in [0, 89.0447]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.37 s` ⬅️ DDC called sample(loader, 5) → input (256, 256, 1) float64 in [0, 89.0889]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.37 s` ⬅️ DDC called sample(loader, 6) → input (256, 256, 1) float64 in [0, 89.1331]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.38 s` ⬅️ DDC called sample(loader, 7) → input (256, 256, 1) float64 in [0, 89.1773]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.38 s` 🔎 run 1: fingerprint of the 8 items delivered: 0773f0ec5ed99f58
- `16.38 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `16.38 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → LabDataset with 128 item(s) (0.00 s)
- `16.38 s` ⬅️ DDC called sample(loader, 0) → input (256, 256, 1) float64 in [0, 88.8679]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.38 s` ⬅️ DDC called sample(loader, 1) → input (256, 256, 1) float64 in [0, 88.9121]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.38 s` ⬅️ DDC called sample(loader, 2) → input (256, 256, 1) float64 in [0, 88.9563]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.39 s` ⬅️ DDC called sample(loader, 3) → input (256, 256, 1) float64 in [0, 89.0005]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.39 s` ⬅️ DDC called sample(loader, 4) → input (256, 256, 1) float64 in [0, 89.0447]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.39 s` ⬅️ DDC called sample(loader, 5) → input (256, 256, 1) float64 in [0, 89.0889]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.39 s` ⬅️ DDC called sample(loader, 6) → input (256, 256, 1) float64 in [0, 89.1331]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.39 s` ⬅️ DDC called sample(loader, 7) → input (256, 256, 1) float64 in [0, 89.1773]; GT (256, 256, 2) float64 in [-0.0022, 0.0042] (0.00 s)
- `16.39 s` 🔎 run 2: fingerprint of the 8 items delivered: 0773f0ec5ed99f58
- `16.39 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

# What DDC did, step by step: pix2pix.ColorizationDataset

Run with `python -m treatment_identity profile --adapter studies/adapters/adapters_pix2pix_colorization.py:Pix2pixColorizationAdapter --adapter-args '{"root": "/home/laura/02ImproveData/zpix2pix"}' --out studies/loaders/pix2pix_colorization/results/rerun_1.17.1`, from `/home/DATA/laura/02ImproveData/github/treatment-identity`.

**Files:** [profile.md (the report)](profile.md) · [profile.json (the record)](profile.json) · [profile.trace.jsonl (these steps, one JSON object per line)](profile.trace.jsonl)

DDC 1.17.1 (git 82419769cafc). 6 steps in 8.5 s: DDC wrote 32 fixture(s), called your loader's `build` 17 time(s) and `sample` 85 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 3 | [Profile · content scale](#step-3) | 24 | 12 | 52 |  |
| 4 | [Profile · frame window](#step-4) | 2 | 1 | 8 |  |
| 5 | [Profile · input source](#step-5) | 2 | 1 | 8 |  |
| 6 | [Profile · same items twice](#step-6) | 2 | 2 | 16 |  |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `1.10 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.46 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp6qb7yvli/s/GT/clip_000`
- `1.82 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp6qb7yvli/s/LQ/clip_000`
- `1.83 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `1.88 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-0.6147, 0.8178]; GT (2, 256, 256) float32 in [-0.9166, 0.8318] (0.05 s)
- `1.88 s` 🔎 input: one frame [256, 256, 1], 1 frame(s), values from -0.615 to 0.818, 1 channel(s)
- `1.88 s` 🔎 GT: one frame [256, 256, 2], 1 frame(s), values from -0.917 to 0.832, 2 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `1.88 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `1.88 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.32 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp6qb7yvli/c/w169_6/GT/clip_000`
- `2.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp6qb7yvli/c/w169_6/LQ/clip_000`
- `2.79 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `2.80 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-0.9486, 0.9661]; GT (2, 256, 256) float32 in [-0.75, 0.7457] (0.01 s)
- `3.12 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp6qb7yvli/c/w169_12/GT/clip_000`
- `3.43 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp6qb7yvli/c/w169_12/LQ/clip_000`
- `3.43 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `3.44 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `3.67 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp6qb7yvli/c/w169_24/GT/clip_000`
- `3.91 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp6qb7yvli/c/w169_24/LQ/clip_000`
- `3.92 s` ➡️ DDC called build(gt_root=…/w169_24/GT, lq_root=…/w169_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `3.93 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `3.93 s` 🔎 source 480×854, bars every 24/40 px: delivered 256×256, periods measured 8.0/23.4 px → scale across ×0.33, down ×0.58
- `3.94 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `3.94 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `3.95 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `3.96 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `3.97 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `3.98 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `3.98 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `3.99 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `4.31 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp6qb7yvli/c/w43_6/GT/clip_000`
- `4.63 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp6qb7yvli/c/w43_6/LQ/clip_000`
- `4.64 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `4.65 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7848] (0.01 s)
- `4.87 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp6qb7yvli/c/w43_12/GT/clip_000`
- `5.10 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp6qb7yvli/c/w43_12/LQ/clip_000`
- `5.11 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `5.12 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.782] (0.01 s)
- `5.29 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp6qb7yvli/c/w43_24/GT/clip_000`
- `5.46 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmp6qb7yvli/c/w43_24/LQ/clip_000`
- `5.47 s` ➡️ DDC called build(gt_root=…/w43_24/GT, lq_root=…/w43_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `5.48 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `5.48 s` 🔎 source 480×640, bars every 24/40 px: delivered 256×256, periods measured 10.7/23.4 px → scale across ×0.44, down ×0.59
- `5.49 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `5.50 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `5.51 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `5.51 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `5.52 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `5.53 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `5.54 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `5.54 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `5.80 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp6qb7yvli/c/w11_6/GT/clip_000`
- `6.05 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp6qb7yvli/c/w11_6/LQ/clip_000`
- `6.05 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `6.06 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8593, 0.7844] (0.01 s)
- `6.22 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp6qb7yvli/c/w11_12/GT/clip_000`
- `6.39 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmp6qb7yvli/c/w11_12/LQ/clip_000`
- `6.39 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `6.40 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `6.40 s` 🔎 source 480×480, bars every 12/20 px: delivered 256×256, periods measured 7.1/12.0 px → scale across ×0.59, down ×0.60
- `6.41 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `6.42 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `6.42 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `6.43 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `6.44 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `6.45 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `6.45 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `6.46 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `6.79 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp6qb7yvli/c/w34_6/GT/clip_000`
- `7.13 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp6qb7yvli/c/w34_6/LQ/clip_000`
- `7.13 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `7.14 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8593, 0.7802] (0.01 s)
- `7.37 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp6qb7yvli/c/w34_12/GT/clip_000`
- `7.64 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmp6qb7yvli/c/w34_12/LQ/clip_000`
- `7.64 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `7.65 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `7.65 s` 🔎 source 640×480, bars every 12/20 px: delivered 256×256, periods measured 7.1/8.9 px → scale across ×0.59, down ×0.44
- `7.66 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `7.67 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `7.68 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `7.69 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `7.70 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `7.70 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `7.71 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `7.72 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7822] (0.01 s)
- `8.17 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp6qb7yvli/c/w916_6/GT/clip_000`
- `8.62 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp6qb7yvli/c/w916_6/LQ/clip_000`
- `8.63 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `8.64 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 0.7929]; GT (2, 256, 256) float32 in [-0.8648, 0.7639] (0.01 s)
- `8.93 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp6qb7yvli/c/w916_12/GT/clip_000`
- `9.23 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmp6qb7yvli/c/w916_12/LQ/clip_000`
- `9.23 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 100 item(s) (0.00 s)
- `9.24 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
- `9.24 s` 🔎 source 854×480, bars every 12/20 px: delivered 256×256, periods measured 7.1/6.7 px → scale across ×0.59, down ×0.34
- `9.25 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
- `9.26 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
- `9.27 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
- `9.28 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
- `9.29 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
- `9.30 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
- `9.31 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
- `9.32 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 1]; GT (2, 256, 256) float32 in [-0.8612, 0.7835] (0.01 s)
- `9.39 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 43.2% at source aspect 0.562, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `9.39 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.39 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp6qb7yvli/w/GT/clip_000`
- `9.39 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp6qb7yvli/w/LQ/clip_000`
- `9.40 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 128 item(s) (0.00 s)
- `9.40 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.40 s` 🔎 draw 1: DDC read the frame numbers [128] in the delivered frames
- `9.40 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.41 s` 🔎 draw 2: DDC read the frame numbers [128] in the delivered frames
- `9.41 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.41 s` 🔎 draw 3: DDC read the frame numbers [128] in the delivered frames
- `9.41 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.41 s` 🔎 draw 4: DDC read the frame numbers [128] in the delivered frames
- `9.41 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.41 s` 🔎 draw 5: DDC read the frame numbers [128] in the delivered frames
- `9.42 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.42 s` 🔎 draw 6: DDC read the frame numbers [128] in the delivered frames
- `9.42 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.42 s` 🔎 draw 7: DDC read the frame numbers [128] in the delivered frames
- `9.42 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.43 s` 🔎 draw 8: DDC read the frame numbers [128] in the delivered frames
- `9.43 s` 📝 profile, window: 1 frame(s) per item; single image: there is no window to move

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `9.43 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.43 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp6qb7yvli/i/GT/clip_000`
- `9.45 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp6qb7yvli/i/LQ/clip_000`
- `9.45 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ColorizationDataset with 128 item(s) (0.00 s)
- `9.45 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
- `9.45 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `9.46 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
- `9.46 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `9.46 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
- `9.46 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `9.47 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
- `9.47 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `9.48 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
- `9.48 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `9.48 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
- `9.48 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `9.49 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
- `9.49 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `9.49 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [0.0717, 0.0717]; GT (2, 256, 256) float32 in [-0, 0] (0.01 s)
- `9.49 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 0.00 (not the checkerboard)
- `9.49 s` 📝 profile, input_source: the stored checkerboard was delivered in none of 8 draws

<a id="step-6"></a>
## 6. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `9.50 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp6qb7yvli/r/GT/clip_000`
- `9.50 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp6qb7yvli/r/LQ/clip_000`
- `9.50 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.50 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 128 item(s) (0.00 s)
- `9.51 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.51 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.51 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.51 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.52 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.52 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.52 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.53 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.53 s` 🔎 run 1: fingerprint of the 8 items delivered: 23c3a84b9bbb96e2
- `9.53 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `9.53 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ColorizationDataset with 128 item(s) (0.00 s)
- `9.53 s` ⬅️ DDC called sample(loader, 0) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.53 s` ⬅️ DDC called sample(loader, 1) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.54 s` ⬅️ DDC called sample(loader, 2) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.54 s` ⬅️ DDC called sample(loader, 3) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.54 s` ⬅️ DDC called sample(loader, 4) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.54 s` ⬅️ DDC called sample(loader, 5) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.55 s` ⬅️ DDC called sample(loader, 6) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.55 s` ⬅️ DDC called sample(loader, 7) → input (1, 256, 256) float32 in [-1, 0.9793]; GT (2, 256, 256) float32 in [-0, 0] (0.00 s)
- `9.55 s` 🔎 run 2: fingerprint of the 8 items delivered: 23c3a84b9bbb96e2
- `9.55 s` 📝 profile, repeat: the same 8 items asked for twice, with the same seed, came back identical

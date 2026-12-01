# What DDC did, step by step: toy_project.ClipDataset [reshape]

Run with `python 03_mutants.py`, from `<treatment-identity>/examples`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git e405d82ceb43). 7 steps in 10.0 s: DDC wrote 42 fixture(s), called your loader's `build` 21 time(s) and `sample` 75 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 3 | [Profile · content scale](#step-3) | 34 | 17 | 57 |  |
| 4 | [Profile · frame window](#step-4) | 2 | 1 | 8 |  |
| 5 | [Profile · input source](#step-5) | 2 | 1 | 8 |  |
| 6 | [Requirements judged on the profile](#step-6) | 0 | 0 | 0 | ✅ PASS `requirement:frames`, ✅ PASS `requirement:window`, ✅ PASS `requirement:input`, ❌ FAIL `requirement:content`, ✅ PASS `requirement:value_range`, ✅ PASS `requirement:channels` |
| 7 | [Check · channel_content](#step-7) | 2 | 1 | 1 | ✅ PASS `channel_content` |

<a id="step-1"></a>
## 1. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `17.33 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `17.67 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpvmsjy5n8/s/GT/clip_000`
- `18.02 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmpvmsjy5n8/s/LQ/clip_000`
- `18.02 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `18.05 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0.502, 1]; GT (5, 3, 128, 128) float32 in [0.502, 1] (0.03 s)
- `18.05 s` 🔎 input: one frame [128, 128, 3], 5 frame(s), values from 0.502 to 1.0, 3 channel(s)
- `18.05 s` 🔎 GT: one frame [128, 128, 3], 5 frame(s), values from 0.502 to 1.0, 3 channel(s)

<a id="step-2"></a>
## 2. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `18.05 s` 📝 profile, operators: the adapter exposes no operator instrumentation

<a id="step-3"></a>
## 3. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `18.05 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `18.45 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvmsjy5n8/c/w169_6/GT/clip_000`
- `18.85 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvmsjy5n8/c/w169_6/LQ/clip_000`
- `18.86 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `18.89 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
- `19.18 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvmsjy5n8/c/w169_12/GT/clip_000`
- `19.46 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvmsjy5n8/c/w169_12/LQ/clip_000`
- `19.46 s` ➡️ DDC called build(gt_root=…/w169_12/GT, lq_root=…/w169_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `19.49 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
- `19.71 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvmsjy5n8/c/w169_24/GT/clip_000`
- `19.93 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvmsjy5n8/c/w169_24/LQ/clip_000`
- `19.93 s` ➡️ DDC called build(gt_root=…/w169_24/GT, lq_root=…/w169_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `19.95 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `20.14 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvmsjy5n8/c/w169_40/GT/clip_000`
- `20.33 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmpvmsjy5n8/c/w169_40/LQ/clip_000`
- `20.33 s` ➡️ DDC called build(gt_root=…/w169_40/GT, lq_root=…/w169_40/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `20.35 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `20.35 s` 🔎 source 480×854, bars every 40/60 px: delivered 128×128, periods measured 6.1/16.0 px → scale across ×0.15, down ×0.27
- `20.36 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `20.38 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `20.40 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `20.42 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `20.43 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `20.45 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `20.47 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `20.49 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `20.78 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvmsjy5n8/c/w43_6/GT/clip_000`
- `21.08 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvmsjy5n8/c/w43_6/LQ/clip_000`
- `21.08 s` ➡️ DDC called build(gt_root=…/w43_6/GT, lq_root=…/w43_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `21.11 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
- `21.32 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvmsjy5n8/c/w43_12/GT/clip_000`
- `21.52 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvmsjy5n8/c/w43_12/LQ/clip_000`
- `21.53 s` ➡️ DDC called build(gt_root=…/w43_12/GT, lq_root=…/w43_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `21.55 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `21.70 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvmsjy5n8/c/w43_24/GT/clip_000`
- `21.87 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvmsjy5n8/c/w43_24/LQ/clip_000`
- `21.87 s` ➡️ DDC called build(gt_root=…/w43_24/GT, lq_root=…/w43_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `21.88 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `22.02 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvmsjy5n8/c/w43_40/GT/clip_000`
- `22.16 s` 🧪 DDC wrote the content-scale (bars every 40 px across, 60 px down) fixture: 100 frame(s) of 640×480 px — `/tmp/tmpvmsjy5n8/c/w43_40/LQ/clip_000`
- `22.16 s` ➡️ DDC called build(gt_root=…/w43_40/GT, lq_root=…/w43_40/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `22.18 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `22.18 s` 🔎 source 480×640, bars every 40/60 px: delivered 128×128, periods measured 8.0/16.0 px → scale across ×0.20, down ×0.27
- `22.19 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `22.20 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `22.22 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `22.23 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `22.25 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `22.26 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `22.27 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `22.29 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `22.52 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpvmsjy5n8/c/w11_6/GT/clip_000`
- `22.77 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpvmsjy5n8/c/w11_6/LQ/clip_000`
- `22.77 s` ➡️ DDC called build(gt_root=…/w11_6/GT, lq_root=…/w11_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `22.79 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `22.94 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpvmsjy5n8/c/w11_12/GT/clip_000`
- `23.10 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpvmsjy5n8/c/w11_12/LQ/clip_000`
- `23.10 s` ➡️ DDC called build(gt_root=…/w11_12/GT, lq_root=…/w11_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `23.12 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `23.24 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpvmsjy5n8/c/w11_24/GT/clip_000`
- `23.36 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×480 px — `/tmp/tmpvmsjy5n8/c/w11_24/LQ/clip_000`
- `23.36 s` ➡️ DDC called build(gt_root=…/w11_24/GT, lq_root=…/w11_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `23.38 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `23.38 s` 🔎 source 480×480, bars every 24/40 px: delivered 128×128, periods measured 6.4/10.7 px → scale across ×0.27, down ×0.27
- `23.39 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `23.40 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `23.41 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `23.42 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `23.44 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `23.45 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `23.46 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `23.47 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `23.79 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpvmsjy5n8/c/w34_6/GT/clip_000`
- `24.11 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpvmsjy5n8/c/w34_6/LQ/clip_000`
- `24.11 s` ➡️ DDC called build(gt_root=…/w34_6/GT, lq_root=…/w34_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `24.14 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
- `24.35 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpvmsjy5n8/c/w34_12/GT/clip_000`
- `24.56 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpvmsjy5n8/c/w34_12/LQ/clip_000`
- `24.56 s` ➡️ DDC called build(gt_root=…/w34_12/GT, lq_root=…/w34_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `24.58 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `24.74 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpvmsjy5n8/c/w34_24/GT/clip_000`
- `24.91 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×640 px — `/tmp/tmpvmsjy5n8/c/w34_24/LQ/clip_000`
- `24.91 s` ➡️ DDC called build(gt_root=…/w34_24/GT, lq_root=…/w34_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `24.93 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `24.93 s` 🔎 source 640×480, bars every 24/40 px: delivered 128×128, periods measured 6.4/8.0 px → scale across ×0.27, down ×0.20
- `24.95 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `24.96 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `24.98 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `24.99 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `25.00 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `25.02 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `25.04 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `25.05 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.01 s)
- `25.48 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpvmsjy5n8/c/w916_6/GT/clip_000`
- `25.91 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpvmsjy5n8/c/w916_6/LQ/clip_000`
- `25.92 s` ➡️ DDC called build(gt_root=…/w916_6/GT, lq_root=…/w916_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `25.95 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.04 s)
- `26.24 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpvmsjy5n8/c/w916_12/GT/clip_000`
- `26.52 s` 🧪 DDC wrote the content-scale (bars every 12 px across, 20 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpvmsjy5n8/c/w916_12/LQ/clip_000`
- `26.53 s` ➡️ DDC called build(gt_root=…/w916_12/GT, lq_root=…/w916_12/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `26.55 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.03 s)
- `26.78 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpvmsjy5n8/c/w916_24/GT/clip_000`
- `27.00 s` 🧪 DDC wrote the content-scale (bars every 24 px across, 40 px down) fixture: 100 frame(s) of 480×854 px — `/tmp/tmpvmsjy5n8/c/w916_24/LQ/clip_000`
- `27.01 s` ➡️ DDC called build(gt_root=…/w916_24/GT, lq_root=…/w916_24/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `27.03 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `27.03 s` 🔎 source 854×480, bars every 24/40 px: delivered 128×128, periods measured 6.4/6.1 px → scale across ×0.27, down ×0.15
- `27.05 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `27.07 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `27.09 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `27.11 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `27.13 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `27.14 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `27.16 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `27.18 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0, 1] (0.02 s)
- `27.23 s` 📝 profile, content: the loader reshapes the picture: its two axes are scaled differently, by 43.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data

<a id="step-4"></a>
## 4. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `27.23 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `27.23 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpvmsjy5n8/w/GT/clip_000`
- `27.23 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmpvmsjy5n8/w/LQ/clip_000`
- `27.23 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `27.23 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `27.23 s` 🔎 draw 1: DDC read the frame numbers [108, 109, 110, 111, 112] in the delivered frames
- `27.24 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `27.24 s` 🔎 draw 2: DDC read the frame numbers [123, 124, 125, 126, 127] in the delivered frames
- `27.24 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `27.24 s` 🔎 draw 3: DDC read the frame numbers [106, 107, 108, 109, 110] in the delivered frames
- `27.24 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `27.24 s` 🔎 draw 4: DDC read the frame numbers [114, 115, 116, 117, 118] in the delivered frames
- `27.24 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `27.24 s` 🔎 draw 5: DDC read the frame numbers [96, 97, 98, 99, 100] in the delivered frames
- `27.24 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `27.24 s` 🔎 draw 6: DDC read the frame numbers [68, 69, 70, 71, 72] in the delivered frames
- `27.24 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `27.24 s` 🔎 draw 7: DDC read the frame numbers [9, 10, 11, 12, 13] in the delivered frames
- `27.24 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `27.25 s` 🔎 draw 8: DDC read the frame numbers [45, 46, 47, 48, 49] in the delivered frames
- `27.25 s` 📝 profile, window: 5 frame(s) per item; 8 distinct windows over 8 draws

<a id="step-5"></a>
## 5. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `27.25 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `27.25 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmpvmsjy5n8/i/GT/clip_000`
- `27.27 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmpvmsjy5n8/i/LQ/clip_000`
- `27.27 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `27.27 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `27.27 s` 🔎 draw 1: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `27.27 s` ⬅️ DDC called sample(loader, 1) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `27.27 s` 🔎 draw 2: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `27.27 s` ⬅️ DDC called sample(loader, 2) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `27.27 s` 🔎 draw 3: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `27.27 s` ⬅️ DDC called sample(loader, 3) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `27.27 s` 🔎 draw 4: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `27.28 s` ⬅️ DDC called sample(loader, 4) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `27.28 s` 🔎 draw 5: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `27.28 s` ⬅️ DDC called sample(loader, 5) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `27.28 s` 🔎 draw 6: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `27.28 s` ⬅️ DDC called sample(loader, 6) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `27.28 s` 🔎 draw 7: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `27.28 s` ⬅️ DDC called sample(loader, 7) → input (5, 3, 128, 128) float32 in [0, 1]; GT (5, 3, 128, 128) float32 in [0.502, 0.502] (0.00 s)
- `27.29 s` 🔎 draw 8: share of pure black + pure white pixels in the input = 1.00 (the stored checkerboard came back)
- `27.29 s` 📝 profile, input_source: the stored checkerboard was delivered in all 8 draws

<a id="step-6"></a>
## 6. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. frames = 5 (from contract.yml); window = 'moves' (from contract.yml); input = 'stored' (from contract.yml); content = 'crop' (from contract.yml); value_range = [0, 1] (from contract.yml); channels = 3 (from contract.yml).

- `27.31 s` ✅ PASS · requirement:frames: frames: declared 5 (contract.yml); 5 frame(s) per item
- `27.31 s` ✅ PASS · requirement:window: window: declared 'moves' (contract.yml); 5 frame(s) per item; 8 distinct windows over 8 draws
- `27.31 s` ✅ PASS · requirement:input: input: declared 'stored' (contract.yml); the stored checkerboard was delivered in all 8 draws
- `27.31 s` ❌ FAIL · requirement:content: content: declared 'crop' (contract.yml); the loader reshapes the picture: its two axes are scaled differently, by 43.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data
- `27.31 s` ✅ PASS · requirement:value_range: value_range: declared [0, 1] (contract.yml); delivered {'lq': [0.502, 1.0], 'gt': [0.502, 1.0]}
- `27.31 s` ✅ PASS · requirement:channels: channels: declared 3 (contract.yml); 3 channel(s)

<a id="step-7"></a>
## 7. Check · channel_content

- `27.31 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 16 frame(s) of 64×64 px — `/tmp/tmpfirjx_zm/g7_channels/content/GT/clip_000`
- `27.31 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 16 frame(s) of 64×64 px — `/tmp/tmpfirjx_zm/g7_channels/content/LQ/clip_000`
- `27.31 s` 🎲 DDC seeded python.random, numpy.random, torch with 0; not controlled by any seed: albumentations
- `27.31 s` ➡️ DDC called build(gt_root=…/content/GT, lq_root=…/content/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → ClipDataset with 1 item(s) (0.00 s)
- `27.32 s` ⬅️ DDC called sample(loader, 0) → input (5, 3, 64, 64) float32 in [0, 1]; GT (5, 3, 64, 64) float32 in [0, 1] (0.00 s)
- `27.32 s` ✅ PASS · channel_content: 2 delivered stream(s) retain the declared channel content

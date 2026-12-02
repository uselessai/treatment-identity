# What DDC did, step by step: MyConcatDataset

Run with `python -m treatment_identity.wizard --cwd /path/to/EDSR-PyTorch/src --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/edsr/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/edsr/results/rerun_1.17.1/wizard --follow-config -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 --reset --dir_data ../dataset`, from `/path/to/EDSR-PyTorch/src`.

**Files:** [certificate.md (the report)](certificate.md) · [certificate.json (the record)](certificate.json) · [certificate.trace.jsonl (these steps, one JSON object per line)](certificate.trace.jsonl)

DDC 1.17.1 (git 8885765c2a95). 10 steps in 14.0 s: DDC wrote 12 fixture(s), called your loader's `build` 6 time(s) and `sample` 0 time(s). Every call below is DDC calling the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what each item delivered, with its values mapped to 0–255; channel order is not interpreted.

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
| 1 | [Wizard · running the training command](#step-1) | 0 | 0 | 0 |  |
| 2 | [Profile · streams: what the model receives](#step-2) | 2 | 1 | 0 |  |
| 3 | [Profile · operations](#step-3) | 2 | 1 | 0 |  |
| 4 | [Profile · content scale](#step-4) | 2 | 1 | 0 |  |
| 5 | [Profile · frame window](#step-5) | 2 | 1 | 0 |  |
| 6 | [Profile · input source](#step-6) | 2 | 1 | 0 |  |
| 7 | [Profile · same items twice](#step-7) | 2 | 1 | 0 |  |
| 8 | [Requirements judged on the profile](#step-8) | 0 | 0 | 0 |  |
| 9 | [Wizard · does the code follow the configuration?](#step-9) | 0 | 0 | 0 |  |
| 10 | [Wizard · verdicts](#step-10) | 0 | 0 | 0 | ➖ N/A `requirement:scale`, ⏭️ SKIP `requirement:patch`, ⏭️ SKIP `follows:scale`, ❌ FAIL `follows:patch` |

<a id="step-1"></a>
## 1. Wizard · running the training command

DDC runs `main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 --reset --dir_data ../dataset` in /path/to/EDSR-PyTorch/src and stops it when the project creates the DataLoader of its training set, before any training step.

- `0.56 s` 🔧 DDC replaced torch.utils.data.DataLoader.__init__: when the project creates its training DataLoader, the dataset is kept and the run stops
- `0.56 s` 🔧 DDC serves its fixture whenever the project opens an image, video or ZIP under /path/to/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic (lq), /path/to/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR (gt)
- `0.90 s` 📝 the project created its training DataLoader: dataset MyConcatDataset; the run was stopped there

<a id="step-2"></a>
## 2. Profile · streams: what the model receives

DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each channel, asks for one item and reads the shape, value range and channels of the input and the GT.

- `0.90 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `1.26 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp8zgj2cdv/s/GT/clip_000`
- `1.61 s` 🧪 DDC wrote the channel-signature (pure 0 and 255, one pattern per channel) fixture: 100 frame(s) of 512×512 px — `/tmp/tmp8zgj2cdv/s/LQ/clip_000`
- `2.27 s` ➡️ DDC called build(gt_root=…/s/GT, lq_root=…/s/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.66 s)
- `2.27 s` 🛑 sample(loader, 0) raised AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it
- `2.27 s` 📝 profile, streams: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it

<a id="step-3"></a>
## 3. Profile · operations

DDC asks for 12 items while the functions named by the adapter (or, through the wizard, every call of the project's code) are noted, and compares the orders.

- `2.27 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.28 s` 🧪 DDC wrote the flat grey ground-truth fixture: 100 frame(s) of 128×128 px — `/tmp/tmp8zgj2cdv/o/GT/clip_000`
- `2.29 s` 🧪 DDC wrote the checkerboard input fixture: 100 frame(s) of 128×128 px — `/tmp/tmp8zgj2cdv/o/LQ/clip_000`
- `2.36 s` ➡️ DDC called build(gt_root=…/o/GT, lq_root=…/o/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.07 s)
- `2.36 s` 🛑 sample(loader, 0) raised AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it
- `2.36 s` 📝 profile, operators: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it

<a id="step-4"></a>
## 4. Profile · content scale

DDC writes bars of known period at five proportions and four bar sizes, asks for items, measures the period of each axis in what comes back and divides it by the period drawn.

- `2.36 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `2.76 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp8zgj2cdv/c/w169_6/GT/clip_000`
- `3.17 s` 🧪 DDC wrote the content-scale (bars every 6 px across, 10 px down) fixture: 100 frame(s) of 854×480 px — `/tmp/tmp8zgj2cdv/c/w169_6/LQ/clip_000`
- `3.94 s` ➡️ DDC called build(gt_root=…/w169_6/GT, lq_root=…/w169_6/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.78 s)
- `3.94 s` 🛑 sample(loader, 0) raised AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it
- `3.94 s` 📝 profile, content: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it

<a id="step-5"></a>
## 5. Profile · frame window

DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 frames and reads back the number of every delivered frame.

- `3.94 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `3.95 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp8zgj2cdv/w/GT/clip_000`
- `3.95 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp8zgj2cdv/w/LQ/clip_000`
- `4.01 s` ➡️ DDC called build(gt_root=…/w/GT, lq_root=…/w/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.07 s)
- `4.01 s` 🛑 sample(loader, 0) raised AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it
- `4.01 s` 📝 profile, window: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it

<a id="step-6"></a>
## 6. Profile · input source

DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 items and checks whether the checkerboard comes back (read) or not (made from the GT).

- `4.02 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.02 s` 🧪 DDC wrote the flat grey ground-truth fixture: 128 frame(s) of 128×128 px — `/tmp/tmp8zgj2cdv/i/GT/clip_000`
- `4.04 s` 🧪 DDC wrote the checkerboard input fixture: 128 frame(s) of 128×128 px — `/tmp/tmp8zgj2cdv/i/LQ/clip_000`
- `4.11 s` ➡️ DDC called build(gt_root=…/i/GT, lq_root=…/i/LQ, num_frames=5, seed=0, use_precomputed_lq=True, train=True) → MyConcatDataset with 16000 item(s) (0.08 s)
- `4.11 s` 🛑 sample(loader, 0) raised AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it
- `4.11 s` 📝 profile, input_source: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it

<a id="step-7"></a>
## 7. Profile · same items twice

DDC asks for the same 8 items twice, setting the same seed before each, and compares the fingerprints of the two deliveries.

- `4.12 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp8zgj2cdv/r/GT/clip_000`
- `4.12 s` 🧪 DDC wrote the frame-index (every pixel of frame i is i) fixture: 128 frame(s) of 64×64 px — `/tmp/tmp8zgj2cdv/r/LQ/clip_000`
- `4.12 s` 🎲 DDC seeded python.random, numpy.random, torch with 0
- `4.18 s` ➡️ DDC called build(gt_root=…/r/GT, lq_root=…/r/LQ, num_frames=5, seed=0, use_precomputed_lq=False, train=True) → MyConcatDataset with 16000 item(s) (0.06 s)
- `4.18 s` 🛑 sample(loader, 0) raised AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it
- `4.18 s` 📝 profile, repeat: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it

<a id="step-8"></a>
## 8. Requirements judged on the profile

Each declared requirement is compared with what the profile observed; no new call to the loader is made. scale = 2 (from command line: scale); patch = 96 (from command line: patch_size).


<a id="step-9"></a>
## 9. Wizard · does the code follow the configuration?

DDC runs the wizard again once with nothing changed, then once per configured value changed (in memory; no file is modified) and once per true/false setting switched, and compares each delivery with the first.

- `8.43 s` 📝 DDC ran the wizard again, in a separate process, with nothing changed: finished
- `9.49 s` 📝 DDC ran the wizard again, in a separate process, with --scale = 4: failed: FileNotFoundError: No such file: '/path/to/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000003x4.png'
- `14.53 s` 📝 DDC ran the wizard again, in a separate process, with --patch_size = 48: finished

<a id="step-10"></a>
## 10. Wizard · verdicts

The requirements of the configuration and the contract, judged on the profile, and whether the delivery followed each configured value when it was changed.

- `14.56 s` ➖ N/A · requirement:scale: scale: declared 2 (command line: scale); no stored input and target pair is delivered
- `14.56 s` ⏭️ SKIP · requirement:patch: patch: declared 96 (command line: patch_size); no delivered size was read
- `14.56 s` ⏭️ SKIP · follows:scale: command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/path/to/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000003x4.png'
- `14.56 s` ❌ FAIL · follows:patch: command line: patch_size changed to 48: the delivery does not follow (observed None)

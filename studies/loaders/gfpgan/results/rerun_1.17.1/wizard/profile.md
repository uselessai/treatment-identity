# DDC report: FFHQDegradationDataset

**Files:** [profile.json (the record)](profile.json) · [profile.trace.md (what DDC did, step by step)](profile.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and describes what the loader delivered. It judges nothing: there is no requirement here.

## This run

- **DDC that wrote the record:** not recorded (records written before version 1.15 do not name it)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [profile.trace.md](profile.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got exactly the same data (fingerprints `3ada09e6bcc4244c` and `3ada09e6bcc4244c`).

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `3ada09e6bcc4244c` | fingerprint of everything delivered in the items asked for to read the frame window |


## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **1** (single images) |
| Same frames every time? | does not apply: the loader delivers single images |
| Size of one frame | input 512 × 512; ground truth 512 × 512 |
| Values (from a pure black and a pure white) | input from -0.671 to 0.702; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **made from the ground truth** while training |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | no picture arrived turned |
| Operations | 25 functions recorded; their order: **random** |
| Same items twice, same seed | **identical**: the run can be repeated |
| True/false settings switched | 2; 1 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 512 × 512 × 3 | 1 | -0.671 to 0.702 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 512 × 512 × 3 | 1 | -1 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

1 frame(s) per item; single image: there is no window to move.

| Item | Frames delivered |
|---|---|
| 1 | frame 15 |
| 2 | frame 14 |
| 3 | frame 13 |
| 4 | frame 12 |
| 5 | frame 11 |
| 6 | frame 10 |
| 7 | frame 9 |
| 8 | frame 8 |

### Where the degraded input comes from

DDC stored a checkerboard as the degraded input and a flat grey as the ground truth, and asked for items: if the checkerboard comes back, the input is read from disk; if not, the loader made it from the ground truth.

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

| Item | Checkerboard came back? (1 = yes, 0 = no) |
|---|---|
| 1 | 0.0 |
| 2 | 0.0 |
| 3 | 0.0 |
| 4 | 0.0 |
| 5 | 0.0 |
| 6 | 0.0 |
| 7 | 0.0 |
| 8 | 0.0 |

### Is the picture cut, resized or stretched?

DDC drew bars of known width in pictures of five proportions and measured their width in what came back: unchanged both ways is a crop, changed equally a resize, changed unequally a stretch.

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [480, 854] | 1.0016 | 1.0 | no |
| [480, 640] | [480, 640] | 1.0044 | 1.0 | no |
| [480, 480] | [480, 480] | 1.0 | 1.0 | no |
| [640, 480] | [640, 480] | 1.0 | 1.0 | no |
| [854, 480] | [854, 480] | 1.0 | 1.0026 | no |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). the calls made by 1 of 3 functions ran in different orders: gfpgan/data/ffhq_degradation_dataset.py:color_jitter_pt.

Order: **random**.

Functions whose calls changed order between items: `{"gfpgan/data/ffhq_degradation_dataset.py:color_jitter_pt": {"pairs": 4, "example": ["torchvision.transforms.functional.adjust_brightness", "torchvision.transforms.functional.adjust_hue"], "calls": ["torch.randperm", "torchvision.transforms.functional.adjust_brightness", "torchvision.transforms.functional.adjust_contrast", "torchvision.transforms.functional.adjust_hue", "torchvision.transforms.functional.adjust_saturation"]}}`

<details><summary>The 25 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `basicsr.data.degradations.random_add_gaussian_noise` | 1.0 | 12 |
| `basicsr.data.degradations.random_add_jpg_compression` | 1.0 | 12 |
| `basicsr.data.degradations.random_mixed_kernels` | 1.0 | 12 |
| `basicsr.data.transforms.augment` | 1.0 | 12 |
| `basicsr.imfrombytes` | 1.0 | 12 |
| `basicsr.img2tensor` | 1.0 | 12 |
| `basicsr.utils.file_client.get` | 1.0 | 12 |
| `gfpgan/data/ffhq_degradation_dataset.py:color_jitter` | 0.417 | 5 |
| `gfpgan/data/ffhq_degradation_dataset.py:color_jitter_pt` | 0.167 | 2 |
| `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` | 1.0 | 12 |
| `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` | 1.0 | 12 |
| `numpy.clip` | 0.417 | 5 |
| `numpy.ndarray.astype` | 0.417 | 5 |
| `numpy.random.mtrand.RandomState.uniform` | 4.417 | 12 |
| `torch.clamp` | 1.0 | 12 |
| `torch.randperm` | 0.167 | 2 |
| `torch.tensor` | 0.667 | 2 |
| `torch.Tensor.item` | 0.667 | 2 |
| `torch.Tensor.round` | 1.0 | 12 |
| `torch.Tensor.uniform_` | 0.667 | 2 |
| `torchvision.transforms.functional.adjust_brightness` | 0.167 | 2 |
| `torchvision.transforms.functional.adjust_contrast` | 0.167 | 2 |
| `torchvision.transforms.functional.adjust_hue` | 0.167 | 2 |
| `torchvision.transforms.functional.adjust_saturation` | 0.167 | 2 |
| `torchvision.transforms.functional.normalize` | 2.0 | 12 |

</details>

### True/false settings switched (wizard)

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. Before switching anything it checked that the loader delivers exactly the same thing twice with the same seed, so a change below is caused by the switch. A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/train_gfpgan_v1.yml: datasets.train.use_hflip` | True → False | changes the delivery | the operations that ran change; the delivered images change (fingerprint `3ada09e6bcc4244c` → `735fcbffbed61dbc`) |
| `options/train_gfpgan_v1.yml: datasets.train.use_shuffle` | — | not switched |  |

### How the profile was taken

|  | Value | Name in the record |
|---|---|---|
| random seed DDC fixed | 0 | `probe.seed` |
| frames per item DDC asked for | 5 | `probe.requested_frames` |
| items asked for, to read the frame window | 8 | `probe.window_draws` |
| items asked for, to record the operations | 12 | `probe.operator_draws` |
| items asked for, to see where the input comes from | 8 | `probe.input_source_draws` |
| picture used to read sizes, values and colour | 100 frames, 512x512 signature | `probe.stream_fixture` |
| proportions of the pictures used to see crop, resize or stretch | ["480x854", "480x640", "480x480", "640x480", "854x480"] | `probe.content_sources` |

## How to run this again

From the folder `/path/to/zGFPGAN`:

```bash
python -m treatment_identity.wizard --cwd /path/to/zGFPGAN --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/gfpgan/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/gfpgan/results/rerun_1.17.1/wizard --follow-config --contract /home/laura/02ImproveData/github/treatment-identity/studies/loaders/gfpgan/contract.yml -- python gfpgan/train.py -opt options/train_gfpgan_v1.yml
```

With the same version of DDC: `pip install "git+https://github.com/uselessai/treatment-identity.git@v1.17.1"`.
Every command has `--help` with examples (`python -m treatment_identity --help`).

## How to read the statuses

| Status | Meaning |
|---|---|
| ✅ PASS | the delivery met the declared requirement |
| ❌ FAIL | the delivery contradicts the declared requirement |
| ⚠️ UNDECL | no requirement was declared: the observation is reported without a verdict |
| ➖ N/A | the contract states that this check does not apply to this loader |
| ⏭️ SKIP | a requirement was declared, but DDC could not obtain the observation it needs |

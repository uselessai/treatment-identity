# DDC report: DataLoaderTrain

**Files:** [profile.json (the record)](profile.json) · [profile.trace.md (what DDC did, step by step)](profile.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and describes what the loader delivered. It judges nothing: there is no requirement here.

## This run

- **DDC that wrote the record:** not recorded (records written before version 1.15 do not name it)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [profile.trace.md](profile.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got exactly the same data (fingerprints `0cc934ba064c630e` and `0cc934ba064c630e`).

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `0cc934ba064c630e` | fingerprint of everything delivered in the items asked for to read the frame window |


## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **1** (single images) |
| Same frames every time? | does not apply: the loader delivers single images |
| Size of one frame | input 128 × 128; ground truth 128 × 128 |
| Values (from a pure black and a pure white) | input from 0 to 1; ground truth from 0 to 1: the 0–1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **read from disk** (stored pairs) |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 1 of 5 pictures arrived turned |
| Operations | 16 functions recorded; their order: **fixed** |
| Same items twice, same seed | **identical**: the run can be repeated |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 128 × 128 × 3 | 1 | 0 to 1 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 128 × 128 × 3 | 1 | 0 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

1 frame(s) per item; single image: there is no window to move.

| Item | Frames delivered |
|---|---|
| 1 | frame 0 |
| 2 | frame 1 |
| 3 | frame 2 |
| 4 | frame 3 |
| 5 | frame 4 |
| 6 | frame 5 |
| 7 | frame 6 |
| 8 | frame 7 |

### Where the degraded input comes from

DDC stored a checkerboard as the degraded input and a flat grey as the ground truth, and asked for items: if the checkerboard comes back, the input is read from disk; if not, the loader made it from the ground truth.

**reads a pre-rendered input**: the stored checkerboard was delivered in all 8 draws.

| Item | Checkerboard came back? (1 = yes, 0 = no) |
|---|---|
| 1 | 1.0 |
| 2 | 1.0 |
| 3 | 1.0 |
| 4 | 1.0 |
| 5 | 1.0 |
| 6 | 1.0 |
| 7 | 1.0 |
| 8 | 1.0 |

### Is the picture cut, resized or stretched?

DDC drew bars of known width in pictures of five proportions and measured their width in what came back: unchanged both ways is a crop, changed equally a resize, changed unequally a stretch.

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 1 of 5 probes arrive rotated (by 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [128, 128] | 1.0113 | 0.988 | no |
| [480, 640] | [128, 128] | 1.0024 | 0.9966 | 90° |
| [480, 480] | [128, 128] | 1.0113 | 0.9861 | no |
| [640, 480] | [128, 128] | 1.0106 | 0.9861 | no |
| [854, 480] | [128, 128] | 1.0113 | 0.9861 | no |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 2 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 16 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `dataset/dataset_denoise.py:DataLoaderTrain.__getitem__` | 1.0 | 12 |
| `dataset/dataset_denoise.py:DataLoaderTrain.__len__` | 1.0 | 12 |
| `numpy.ndarray.astype` | 2.0 | 12 |
| `posixpath.split` | 2.0 | 12 |
| `random.Random.getrandbits` | 1.0 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.rot90` | 1.667 | 10 |
| `torch.Tensor.flip` | 1.0 | 6 |
| `torch.Tensor.permute` | 2.0 | 12 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform0` | 0.167 | 1 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform2` | 0.167 | 1 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform3` | 0.667 | 4 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform4` | 0.167 | 1 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform6` | 0.333 | 2 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform7` | 0.5 | 3 |
| `utils/image_utils.py:load_img` | 2.0 | 12 |

</details>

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

From the folder `/path/to/zUformer`:

```bash
python -m treatment_identity.wizard --cwd /path/to/zUformer --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/uformer/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/uformer/results/rerun_1.17.1/wizard --follow-config -- python train/train_denoise.py --arch Uformer_B --batch_size 32 --train_ps 128 --train_dir ../datasets/denoising/sidd/train --val_dir ../datasets/denoising/sidd/val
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

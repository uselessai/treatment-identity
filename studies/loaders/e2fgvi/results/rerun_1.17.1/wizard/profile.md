# DDC report: TrainDataset

**Files:** [profile.json (the record)](profile.json) · [profile.trace.md (what DDC did, step by step)](profile.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and describes what the loader delivered. It judges nothing: there is no requirement here.

## This run

- **DDC that wrote the record:** not recorded (records written before version 1.15 do not name it)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [profile.trace.md](profile.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got exactly the same data (fingerprints `d322b1123273e9ba` and `d322b1123273e9ba`).

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `d322b1123273e9ba` | fingerprint of everything delivered in the items asked for to read the frame window |


## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **8** |
| Same frames every time? | **no**: 8 different windows in 8 items: the window moves |
| Size of one frame | input 240 × 432; ground truth 240 × 432 |
| Values (from a pure black and a pure white) | input from -1 to 1; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **made from the ground truth** while training |
| The picture | **stretched** (reshape): resized differently across and down |
| Turned | no picture arrived turned |
| Operations | 59 functions recorded; their order: **fixed** |
| Same items twice, same seed | **identical**: the run can be repeated |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 240 × 432 × 3 | 8 | -1 to 1 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 240 × 432 × 3 | 8 | -1 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

8 frame(s) per item; 8 distinct windows over 8 draws.

| Item | Frames delivered |
|---|---|
| 1 | frames 19, 20, 21, 22, 23, 13, 27, 35 |
| 2 | frames 9, 10, 11, 12, 13, 4, 6, 24 |
| 3 | frames 13, 14, 15, 16, 17, 33, 35, 38 |
| 4 | frames 31, 32, 33, 34, 35, 15, 20, 21 |
| 5 | frames 28, 29, 30, 31, 32, 5, 20, 37 |
| 6 | frames 34, 35, 36, 37, 38, 13, 18, 28 |
| 7 | frames 11, 12, 13, 14, 15, 2, 21, 35 |
| 8 | frames 33, 34, 35, 36, 37, 15, 17, 38 |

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

**reshape**: the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [240, 432] | 0.5069 | 0.5 | no |
| [480, 640] | [240, 432] | 0.678 | 0.5 | no |
| [480, 480] | [240, 432] | 0.9 | 0.5 | no |
| [640, 480] | [240, 432] | 0.9 | 0.375 | no |
| [854, 480] | [240, 432] | 0.9 | 0.2845 | no |

Item by item: every one of the 40 items read arrives with the same proportions, so the loader imposes them: reshape (8 items whose source already had those proportions were only rescaled).

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 10 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 59 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `core/dataset.py:TrainDataset.__getitem__` | 0.125 | 12 |
| `core/dataset.py:TrainDataset.__len__` | 0.125 | 12 |
| `core/dataset.py:TrainDataset._sample_index` | 0.125 | 12 |
| `core/dataset.py:TrainDataset.load_item` | 0.125 | 12 |
| `core/utils.py:<listcomp>` | 0.177 | 12 |
| `core/utils.py:build_file_dict` | 1.0 | 12 |
| `core/utils.py:create_random_shape_with_random_motion` | 0.125 | 12 |
| `core/utils.py:get_random_shape` | 0.125 | 12 |
| `core/utils.py:get_random_velocity` | 0.167 | 12 |
| `core/utils.py:GroupRandomHorizontalFlip.__call__` | 0.125 | 12 |
| `core/utils.py:GroupRandomHorizontalFlip.__init__` | 0.125 | 12 |
| `core/utils.py:imread` | 1.0 | 12 |
| `core/utils.py:random_accelerate` | 1.625 | 4 |
| `core/utils.py:random_move_control_points` | 1.625 | 4 |
| `core/utils.py:Stack.__call__` | 0.25 | 12 |
| `core/utils.py:ToTorchFormatTensor.__call__` | 0.25 | 12 |
| `matplotlib.backend_bases.get_width_height` | 0.125 | 12 |
| `matplotlib.backends.backend_agg.draw` | 0.125 | 12 |
| `matplotlib.backends.backend_agg.tostring_rgb` | 0.125 | 12 |
| `matplotlib.figure.add_subplot` | 0.125 | 12 |
| `matplotlib.pyplot.close` | 0.125 | 12 |
| `numpy.array` | 0.125 | 12 |
| `numpy.core.overrides.amax` | 0.5 | 12 |
| `numpy.core.overrides.amin` | 0.5 | 12 |
| `numpy.core.overrides.clip` | 3.25 | 4 |
| `numpy.core.overrides.expand_dims` | 1.0 | 12 |
| `numpy.core.overrides.linspace` | 0.125 | 12 |
| `numpy.core.overrides.stack` | 0.375 | 12 |
| `numpy.core.overrides.where` | 0.125 | 12 |
| `numpy.frombuffer` | 0.125 | 12 |
| `numpy.full` | 0.125 | 12 |
| `numpy.ndarray.astype` | 1.875 | 12 |
| `numpy.ndarray.reshape` | 0.125 | 12 |
| `numpy.random.mtrand.RandomState.normal` | 3.292 | 4 |
| `numpy.random.mtrand.RandomState.random` | 0.125 | 12 |
| `numpy.random.mtrand.RandomState.uniform` | 0.292 | 12 |
| `numpy.zeros` | 1.75 | 12 |
| `PIL.Image.convert` | 2.75 | 12 |
| `PIL.Image.crop` | 0.125 | 12 |
| `PIL.Image.fromarray` | 1.875 | 12 |
| `PIL.Image.mode` | 0.25 | 12 |
| `PIL.Image.open` | 1.0 | 12 |
| `PIL.Image.paste` | 1.75 | 12 |
| `PIL.Image.resize` | 1.0 | 12 |
| `PIL.Image.size` | 5.25 | 12 |
| `PIL.Image.transpose` | 0.417 | 5 |
| `posixpath.join` | 1.0 | 12 |
| `random.randint` | 0.875 | 12 |
| `random.Random.random` | 0.125 | 12 |
| `random.sample` | 0.125 | 12 |
| `random.uniform` | 0.125 | 12 |
| `torch.from_numpy` | 0.25 | 12 |
| `torch.Tensor.contiguous` | 0.25 | 12 |
| `torch.Tensor.div` | 0.25 | 12 |
| `torch.Tensor.float` | 0.25 | 12 |
| `torch.Tensor.permute` | 0.25 | 12 |
| `torchvision.transforms.transforms.__call__` | 0.25 | 12 |
| `zipfile.namelist` | 1.0 | 12 |
| `zipfile.read` | 1.0 | 12 |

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

From the folder `/path/to/zE2FGVI`:

```bash
python -m treatment_identity.wizard --cwd /path/to/zE2FGVI --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/e2fgvi/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/e2fgvi/results/rerun_1.17.1/wizard --follow-config -- python train.py -c configs/train_e2fgvi.json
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

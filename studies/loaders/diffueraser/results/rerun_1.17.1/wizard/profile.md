# DDC report: TrainDataset

**Files:** [profile.json (the record)](profile.json) · [profile.trace.md (what DDC did, step by step)](profile.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and describes what the loader delivered. It judges nothing: there is no requirement here.

## This run

- **DDC that wrote the record:** not recorded (records written before version 1.15 do not name it)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [profile.trace.md](profile.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got exactly the same data (fingerprints `5445f98a61532ff6` and `5445f98a61532ff6`).

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `5445f98a61532ff6` | fingerprint of everything delivered in the items asked for to read the frame window |


## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **10** |
| Same frames every time? | **no**: 8 different windows in 8 items: the window moves |
| Size of one frame | input 512 × 512; ground truth 512 × 512 |
| Values (from a pure black and a pure white) | input from -1 to 1; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **made from the ground truth** while training |
| The picture | **resized**, keeping its proportions |
| Turned | no picture arrived turned |
| Operations | 44 functions recorded; their order: **fixed** |
| Same items twice, same seed | **identical**: the run can be repeated |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 512 × 512 × 3 | 10 | -1 to 1 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 512 × 512 × 3 | 10 | -1 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

10 frame(s) per item; 8 distinct windows over 8 draws.

| Item | Frames delivered |
|---|---|
| 1 | frames 108–117 |
| 2 | frames 70–61, backwards |
| 3 | frames 116–125 |
| 4 | frames 12–21 |
| 5 | frames 103–112 |
| 6 | frames 72–63, backwards |
| 7 | frames 27–18, backwards |
| 8 | frames 46–37, backwards |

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

**rescale**: the content is rescaled by 1.066 and keeps its proportions.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [512, 910] | 1.0673 | 1.0667 | no |
| [480, 640] | [512, 682] | 1.0633 | 1.0667 | no |
| [480, 480] | [512, 512] | 1.0667 | 1.0667 | no |
| [640, 480] | [682, 512] | 1.0667 | 1.0656 | no |
| [854, 480] | [910, 512] | 1.0667 | 1.0684 | no |

Item by item: every one of the 40 items read was delivered the same way: rescale.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 7 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 44 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `dataset/load_dataset.py:TrainDataset.__getitem__` | 0.1 | 12 |
| `dataset/load_dataset.py:TrainDataset.__len__` | 0.1 | 12 |
| `dataset/load_dataset.py:TrainDataset._aug` | 3.0 | 12 |
| `dataset/load_dataset.py:TrainDataset.tokenize_captions` | 0.1 | 12 |
| `dataset/utils.py:create_random_shape_with_random_motion` | 0.1 | 12 |
| `dataset/utils.py:get_random_shape` | 0.1 | 12 |
| `dataset/utils.py:get_random_velocity` | 0.142 | 12 |
| `dataset/utils.py:random_accelerate` | 0.375 | 5 |
| `dataset/utils.py:random_move_control_points` | 0.375 | 5 |
| `decord.cpu` | 0.1 | 12 |
| `matplotlib.backend_bases.get_width_height` | 0.1 | 12 |
| `matplotlib.backends.backend_agg.draw` | 0.1 | 12 |
| `matplotlib.figure.add_subplot` | 0.1 | 12 |
| `matplotlib.pyplot.close` | 0.1 | 12 |
| `matplotlib.pyplot.figure` | 0.1 | 12 |
| `numpy.array` | 2.1 | 12 |
| `numpy.clip` | 0.75 | 5 |
| `numpy.core.multiarray.where` | 0.1 | 12 |
| `numpy.frombuffer` | 0.1 | 12 |
| `numpy.full` | 0.1 | 12 |
| `numpy.linspace` | 0.1 | 12 |
| `numpy.max` | 0.4 | 12 |
| `numpy.min` | 0.4 | 12 |
| `numpy.ndarray.astype` | 2.575 | 12 |
| `numpy.ndarray.reshape` | 0.1 | 12 |
| `numpy.random.mtrand.RandomState.normal` | 0.792 | 5 |
| `numpy.random.mtrand.RandomState.random` | 0.1 | 12 |
| `numpy.random.mtrand.RandomState.uniform` | 0.242 | 12 |
| `numpy.stack` | 0.1 | 12 |
| `numpy.zeros` | 0.475 | 12 |
| `PIL.Image.convert` | 0.475 | 12 |
| `PIL.Image.crop` | 0.1 | 12 |
| `PIL.Image.fromarray` | 3.675 | 12 |
| `PIL.Image.paste` | 0.475 | 12 |
| `PIL.Image.size` | 1.525 | 12 |
| `posixpath.join` | 0.1 | 12 |
| `random.randint` | 0.7 | 12 |
| `random.Random.random` | 0.2 | 12 |
| `random.uniform` | 0.1 | 12 |
| `torch.get_rng_state` | 0.1 | 12 |
| `torch.set_rng_state` | 3.0 | 12 |
| `torch.stack` | 0.3 | 12 |
| `torchvision.transforms.transforms.__call__` | 3.0 | 12 |
| `transformers.tokenization_utils_base.__call__` | 0.1 | 12 |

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

From the folder `/path/to/zDiffuEraser/repo`:

```bash
python -m treatment_identity.wizard --cwd /path/to/zDiffuEraser/repo --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/diffueraser/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/diffueraser/results/rerun_1.17.1/wizard --follow-config -- python train_DiffuEraser_stage1.py --base_model_name_or_path=../weights/stable-diffusion-v1-5 --brushnet_model_name_or_path=../weights/diffuEraser/brushnet --vae_path=../weights/sd-vae-ft-mse --train_data_dir=data/train '--csv_file=['"'"'data/train/dataset1/metadata.csv'"'"']' --resolution=512 --nframes=10 --mixed_precision=no --train_batch_size=1 --dataloader_num_workers=2 --learning_rate=1e-05 --resume_from_checkpoint=latest --validation_steps=2000 --output_dir=diffuEraser-model-stage1 --logging_dir=logs-stage1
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

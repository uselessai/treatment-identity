# DDC report: TrainDataset

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ✅ PASS

Every declared requirement was met. 4 checks: 4 PASS.

## This run

- **DDC that wrote the record:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got exactly the same data (fingerprints `5445f98a61532ff6` and `5445f98a61532ff6`).

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `5445f98a61532ff6` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ✅ PASS | Shorter side of the delivered ground truth | 512 | all 6 stored sizes delivered with shorter side 512 | command line: resolution |
| ✅ PASS | Frames per item | 10 | 10 frames per item | command line: nframes |
| ✅ PASS | Follows a change of the configuration: shorter side of the delivered ground truth | the delivery follows the change | command line: resolution changed to 256: the delivery follows | — |
| ✅ PASS | Follows a change of the configuration: frames per item | the delivery follows the change | command line: nframes changed to 5: the delivery follows | — |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>✅ PASS · Shorter side of the delivered ground truth</summary>

Name in the record and in the CSV: `requirement:short_side`.

1. **Requirement:** `512` — from `command line: resolution`
2. **What DDC did, and how it decided:** The same six sizes: PASS if the shorter side of every delivered ground truth is this.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [512, 512]}, {"stored": [480, 854], "delivered": [512, 910]}, {"stored": [480, 640], "delivered": [512, 682]}, {"stored": [480, 480], "delivered": [512, 512]}, {"stored": [640, 480], "delivered": [682, 512]}, {"stored": [854, 480], "delivered": [910, 512]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. short_side: declared 512 (command line: resolution); all 6 stored sizes delivered with shorter side 512
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 512,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        512,
        512
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        512,
        910
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        512,
        682
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        512,
        512
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        682,
        512
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        910,
        512
      ]
    }
  ],
  "source": "command line: resolution"
}
```

</details>

<details><summary>✅ PASS · Frames per item</summary>

Name in the record and in the CSV: `requirement:frames`.

1. **Requirement:** `10` — from `command line: nframes`
2. **What DDC did, and how it decided:** DDC stores a clip in which every pixel of frame i has the value i, asks the loader for items and counts the frames in each: PASS if each item has this many.
3. **What DDC observed:** `10`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 10 (command line: nframes); 10 frame(s) per item
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 10,
  "observed": 10,
  "source": "command line: nframes"
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: shorter side of the delivered ground truth</summary>

Name in the record and in the CSV: `follows:short_side`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 455]}, {"stored": [480, 640], "delivered": [256, 341]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [341, 256]}, {"stored": [854, 480], "delivered": [455, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. command line: resolution changed to 256: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

```json
{
  "requirement": "short_side",
  "setting": "command line: resolution",
  "from": 512,
  "to": 256,
  "expected": 256,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        256,
        256
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        256,
        455
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        256,
        341
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        256,
        256
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        341,
        256
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        455,
        256
      ]
    }
  ],
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: frames per item</summary>

Name in the record and in the CSV: `follows:frames`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `5`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. command line: nframes changed to 5: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

```json
{
  "requirement": "frames",
  "setting": "command line: nframes",
  "from": 10,
  "to": 5,
  "expected": 5,
  "observed": 5,
  "status": "PASS",
  "error": null
}
```

</details>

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

## About this record

|  | Value | What it is |
|---|---|---|
| Requirements judged | the requirements of the project's configuration | where the requirements come from |
| Written on | 2026-12-02T14:13:53.382603+00:00 | date and time of the run, in universal time (UTC) |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |
| Note 1 | command: python -m treatment_identity.wizard --cwd /path/to/zDiffuEraser/repo --answers /home/laura/02ImproveDa… | the command that wrote this record |
| Note 2 | run from: /path/to/zDiffuEraser/repo | the folder it was run from |

## The computer it ran on

The versions of Python and of the packages that read the pictures. A computer with other versions may read some pictures differently.

|  |  |
|---|---|
| Python | 3.9.19 |
| system | Linux-7.0.0-38-generic-x86_64-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.3.1 |
| torchvision | 0.18.1 |
| opencv-python | 4.9.0.80 |
| albumentations | None |
| scipy | 1.13.1 |
| Pillow | 10.4.0 |
| scikit-image | None |
| treatment-identity | 1.17.1 (git 8885765c2a95) |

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

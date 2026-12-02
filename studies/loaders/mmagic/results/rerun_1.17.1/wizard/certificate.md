# DDC report: BasicFramesDataset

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

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got exactly the same data (fingerprints `e55bbb3a9a2bcd1e` and `e55bbb3a9a2bcd1e`).

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `e55bbb3a9a2bcd1e` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ✅ PASS | Ground truth size ÷ input size | 4 | ground truth [256, 256], input [64, 64] | configs/basicvsr/basicvsr_2xb4_reds4.py: scale |
| ✅ PASS | Size of the delivered ground truth | 256 | all 6 stored sizes delivered as [256, 256] | configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size |
| ✅ PASS | Follows a change of the configuration: ground truth size ÷ input size | the delivery follows the change | configs/basicvsr/basicvsr_2xb4_reds4.py: scale changed to 2: the delivery follows | — |
| ✅ PASS | Follows a change of the configuration: size of the delivered ground truth | the delivery follows the change | configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size changed to 128: the delivery follows | — |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>✅ PASS · Ground truth size ÷ input size</summary>

Name in the record and in the CSV: `requirement:scale`.

1. **Requirement:** `4` — from `configs/basicvsr/basicvsr_2xb4_reds4.py: scale`
2. **What DDC did, and how it decided:** The height of the delivered ground truth divided by the height of the delivered input.
3. **What DDC observed:** `4.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 4 (configs/basicvsr/basicvsr_2xb4_reds4.py: scale); target [256, 256], input [64, 64]
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 4,
  "observed": 4.0,
  "source": "configs/basicvsr/basicvsr_2xb4_reds4.py: scale"
}
```

</details>

<details><summary>✅ PASS · Size of the delivered ground truth</summary>

Name in the record and in the CSV: `requirement:patch`.

1. **Requirement:** `256` — from `configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size`
2. **What DDC did, and how it decided:** DDC stores pictures of six sizes (a 512 x 512 square and five of other proportions) and measures the ground truth that comes back: PASS if all six have this size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 256]}, {"stored": [480, 640], "delivered": [256, 256]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [256, 256]}, {"stored": [854, 480], "delivered": [256, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared 256 (configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size); all 6 stored sizes delivered as [256, 256]
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 256,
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
        256
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        256,
        256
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
        256,
        256
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        256,
        256
      ]
    }
  ],
  "source": "configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size"
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: ground truth size ÷ input size</summary>

Name in the record and in the CSV: `follows:scale`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `2.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/basicvsr/basicvsr_2xb4_reds4.py: scale changed to 2: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

```json
{
  "requirement": "scale",
  "setting": "configs/basicvsr/basicvsr_2xb4_reds4.py: scale",
  "from": 4,
  "to": 2,
  "expected": 2,
  "observed": 2.0,
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: size of the delivered ground truth</summary>

Name in the record and in the CSV: `follows:patch`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size changed to 128: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

```json
{
  "requirement": "patch",
  "setting": "configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size",
  "from": 256,
  "to": 128,
  "expected": 128,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        128,
        128
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        128,
        128
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        128,
        128
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        128,
        128
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        128,
        128
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        128,
        128
      ]
    }
  ],
  "status": "PASS",
  "error": null
}
```

</details>

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **15** |
| Same frames every time? | **no**: 8 different windows in 8 items: the window moves |
| Size of one frame | input 64 × 64; ground truth 256 × 256 (the ground truth is 4 times the input: super-resolution) |
| Values (from a pure black and a pure white) | input from 151 to 255; ground truth from 0 to 255: the 0–255 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **read from disk** (stored pairs) |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 2 of 5 pictures arrived turned |
| Operations | 39 functions recorded; their order: **fixed** |
| Same items twice, same seed | **identical**: the run can be repeated |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 64 × 64 × 3 | 15 | 151 to 255 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 256 × 256 × 3 | 15 | 0 to 255 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

15 frame(s) per item; 8 distinct windows over 8 draws.

| Item | Frames delivered |
|---|---|
| 1 | frames 44–58 |
| 2 | frames 9–23 |
| 3 | frames 12–26 |
| 4 | frames 81–95 |
| 5 | frames 80–94 |
| 6 | frames 82–96 |
| 7 | frames 19–33 |
| 8 | frames 32–46 |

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 2 of 5 probes arrive rotated (by 90, 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0024 | 0.9966 | 90° |
| [480, 640] | [256, 256] | 1.0024 | 0.9966 | 90° |
| [480, 480] | [256, 256] | 1.0107 | 0.9863 | no |
| [640, 480] | [256, 256] | 1.0113 | 0.9869 | no |
| [854, 480] | [256, 256] | 1.0113 | 0.9863 | no |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 8 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 39 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `copy.deepcopy` | 0.072 | 12 |
| `mmagic/datasets/transforms/aug_shape.py:<listcomp>` | 0.056 | 5 |
| `mmagic/datasets/transforms/aug_shape.py:Flip.transform` | 0.133 | 12 |
| `mmagic/datasets/transforms/aug_shape.py:RandomTransposeHW.transform` | 0.067 | 12 |
| `mmagic/datasets/transforms/crop.py:<listcomp>` | 0.067 | 12 |
| `mmagic/datasets/transforms/crop.py:PairedRandomCrop.<listcomp>` | 0.067 | 12 |
| `mmagic/datasets/transforms/crop.py:PairedRandomCrop.transform` | 0.072 | 12 |
| `mmagic/datasets/transforms/formatting.py:PackInputs.<dictcomp>` | 0.2 | 12 |
| `mmagic/datasets/transforms/formatting.py:PackInputs.transform` | 0.067 | 12 |
| `mmagic/datasets/transforms/generate_frame_indices.py:GenerateSegmentIndices.<listcomp>` | 0.217 | 12 |
| `mmagic/datasets/transforms/generate_frame_indices.py:GenerateSegmentIndices.transform` | 0.072 | 12 |
| `mmagic/datasets/transforms/loading.py:<listcomp>` | 0.144 | 12 |
| `mmagic/datasets/transforms/loading.py:LoadImageFromFile._convert` | 2.167 | 12 |
| `mmagic/datasets/transforms/loading.py:LoadImageFromFile._load_image` | 2.167 | 12 |
| `mmagic/datasets/transforms/loading.py:LoadImageFromFile.transform` | 0.144 | 12 |
| `mmagic/datasets/transforms/values.py:SetValues.transform` | 0.072 | 12 |
| `mmagic/structures/data_sample.py:DataSample.<dictcomp>` | 0.133 | 12 |
| `mmagic/structures/data_sample.py:DataSample.set_predefined_data` | 0.067 | 12 |
| `mmagic/structures/data_sample.py:DataSample.set_tensor_data` | 0.133 | 12 |
| `mmagic/utils/img_utils.py:<listcomp>` | 0.267 | 12 |
| `mmagic/utils/img_utils.py:all_to_tensor` | 0.133 | 12 |
| `mmagic/utils/img_utils.py:can_convert_to_image` | 2.133 | 12 |
| `mmagic/utils/img_utils.py:image_to_tensor` | 2.0 | 12 |
| `mmcv.imflip_` | 1.5 | 9 |
| `mmcv.imfrombytes` | 2.167 | 12 |
| `mmcv.to_tensor` | 2.0 | 12 |
| `mmengine.fileio.backends.local_backend.get` | 2.167 | 12 |
| `mmengine.structures.base_data_element.set_field` | 0.067 | 12 |
| `mmengine.structures.base_data_element.set_metainfo` | 0.133 | 12 |
| `numpy.ascontiguousarray` | 2.0 | 12 |
| `numpy.ndarray.transpose` | 0.833 | 5 |
| `numpy.prod` | 0.072 | 12 |
| `numpy.random.mtrand.RandomState.choice` | 0.072 | 12 |
| `numpy.random.mtrand.RandomState.randint` | 0.206 | 12 |
| `numpy.random.mtrand.RandomState.random` | 0.2 | 12 |
| `posixpath.join` | 2.167 | 12 |
| `torch.stack` | 0.133 | 12 |
| `torch.Tensor.contiguous` | 2.0 | 12 |
| `torch.Tensor.permute` | 2.0 | 12 |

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
| Written on | 2026-12-02T14:08:41.920529+00:00 | date and time of the run, in universal time (UTC) |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |
| Note 1 | command: python -m treatment_identity.wizard --cwd /path/to/zmmagic --answers /home/laura/02ImproveData/github/… | the command that wrote this record |
| Note 2 | run from: /path/to/zmmagic | the folder it was run from |

## The computer it ran on

The versions of Python and of the packages that read the pictures. A computer with other versions may read some pictures differently.

|  |  |
|---|---|
| Python | 3.10.14 |
| system | Linux-7.0.0-38-generic-x86_64-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.1.2 |
| torchvision | 0.16.2 |
| opencv-python | 4.10.0.84 |
| albumentations | 2.0.8 |
| scipy | 1.14.1 |
| Pillow | 9.5.0 |
| scikit-image | 0.24.0 |
| treatment-identity | 1.17.1 (git 8885765c2a95) |

## How to run this again

From the folder `/path/to/zmmagic`:

```bash
python -m treatment_identity.wizard --cwd /path/to/zmmagic --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/mmagic/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/mmagic/results/rerun_1.17.1/wizard --follow-config -- python tools/train.py configs/basicvsr/basicvsr_2xb4_reds4.py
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

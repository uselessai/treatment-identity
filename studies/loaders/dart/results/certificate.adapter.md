# DDC report: DART

**Files:** [certificate.adapter.json (the record)](certificate.adapter.json) · [certificate.adapter.checks.csv (one row per check)](certificate.adapter.checks.csv) · [this loader's page](../README.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ⚠️ UNDECLARED

Nothing was contradicted, but at least one check had no requirement to compare with. 4 checks: 3 PASS, 1 UNDECL.

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `a100c087e6c6`; a git commit identifies one exact version of DDC's code in its repository)

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `cd5440ffcc4cfa50` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ✅ PASS | The frame window moves (a different clip each time) | consecutive frames, in a window that moves between items | 8 distinct windows; 11/32 frames (34.4% of the clip) reached in 8 pictures at seed 0 --- a reproducible lower bound on coverage, not the reachable set | the code that called the check |
| ⚠️ UNDECL | Operations applied to the ground truth | — | observed GroundTruthSharpenStep 1x per ground truth frame; nobody stated how many times it should run | the code that called the check |
| ✅ PASS | Range of the delivered values | input from -1 to 1; ground truth from -1 to 1 | 2 delivered streams satisfy the declared finite range | the code that called the check |
| ✅ PASS | Colour channels keep their content | input 3 channels; ground truth 3 channels | 2 delivered streams retain the declared channel content | the code that called the check |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>✅ PASS · The frame window moves (a different clip each time)</summary>

Name in the record and in the CSV: `temporal_window`.

1. **Requirement:** `consecutive frames, in a window that moves between draws` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: each item must hold the requested number of consecutive frames, and the window must move between draws.
3. **What DDC observed:** `[[0, 0, 1, 2, 3], [0, 1, 2, 3, 4], [1, 2, 3, 4, 5], [2, 3, 4, 5, 6], [3, 4, 5, 6, 7], [4, 5, 6, 7, 8], [5, 6, 7, 8, 9], [6, 7, 8, 9, 10]]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 8 distinct windows; 11/32 frames (34.4% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "windows_observed": [
    [
      0,
      0,
      1,
      2,
      3
    ],
    [
      0,
      1,
      2,
      3,
      4
    ],
    [
      1,
      2,
      3,
      4,
      5
    ],
    [
      2,
      3,
      4,
      5,
      6
    ],
    [
      3,
      4,
      5,
      6,
      7
    ],
    [
      4,
      5,
      6,
      7,
      8
    ],
    [
      5,
      6,
      7,
      8,
      9
    ],
    [
      6,
      7,
      8,
      9,
      10
    ]
  ],
  "distinct_windows": 8,
  "unique_frames": [
    0,
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10
  ],
  "coverage_of_clip": 0.3438,
  "n_probe": 8,
  "rng": {
    "seed": 0,
    "seeded": [
      "python.random",
      "numpy.random",
      "torch"
    ],
    "uncontrolled": [
      "albumentations"
    ]
  },
  "coverage_is_exhaustive": false
}
```

</details>

<details><summary>⚠️ UNDECL · Operations applied to the ground truth</summary>

Name in the record and in the CSV: `target_transforms`.

1. **Requirement:** `0` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** The named transformation of the ground truth is recorded while items are drawn: calls per delivered frame must equal the declared count.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. observed GroundTruthSharpenStep 1x per target frame; no expected count was declared in the inspected contract
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "transform": "GroundTruthSharpenStep",
  "calls": 3,
  "frames": 3,
  "calls_per_frame": 1.0,
  "expected_per_frame": 0,
  "publication_declares_it": false,
  "delivered_gt_sha256_16": "3dfee829b19a866c"
}
```

</details>

<details><summary>✅ PASS · Range of the delivered values</summary>

Name in the record and in the CSV: `value_range`.

1. **Requirement:** `{"lq": {"range": [-1.0, 1.0], "extrema required": false}, "gt": {"range": [-1.0, 1.0], "extrema required": false}}` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** Content-signature fixture (every crop holds pure 0 and 255 pixels): delivered values within the declared bounds and, when required, the 0/255 anchors arriving at those bounds.
3. **What DDC observed:** `{"lq": [-1.0, 1.0], "gt": [-1.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) satisfy the declared finite range
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

```json
{
  "boundary": "loader_output",
  "streams": {
    "lq": {
      "declared": [
        -1.0,
        1.0
      ],
      "atol": 1e-05,
      "require_finite": true,
      "require_extrema": false,
      "finite": true,
      "dtype": "float32",
      "observed": [
        -1.0,
        1.0
      ]
    },
    "gt": {
      "declared": [
        -1.0,
        1.0
      ],
      "atol": 1e-05,
      "require_finite": true,
      "require_extrema": false,
      "finite": true,
      "dtype": "float32",
      "observed": [
        -1.0,
        1.0
      ]
    }
  }
}
```

</details>

<details><summary>✅ PASS · Colour channels keep their content</summary>

Name in the record and in the CSV: `channel_content`.

1. **Requirement:** `{"lq": {"channels": 3, "distinct": false}, "gt": {"channels": 3, "distinct": false}}` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** Content-signature fixture (a different pattern in each channel): channel count as declared and, when required, every pair of channels still different.
3. **What DDC observed:** `{"lq": {"channels": [3], "smallest difference between channels": null}, "gt": {"channels": [3], "smallest difference between channels": null}}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) retain the declared channel content
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

```json
{
  "boundary": "loader_output",
  "streams": {
    "lq": {
      "declared_channels": 3,
      "observed_channels": [
        3,
        3,
        3,
        3,
        3
      ],
      "require_distinct_channels": false,
      "channel_atol": 1e-05
    },
    "gt": {
      "declared_channels": 3,
      "observed_channels": [
        3,
        3,
        3,
        3,
        3
      ],
      "require_distinct_channels": false,
      "channel_atol": 1e-05
    }
  }
}
```

</details>

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **5** |
| Same frames every time? | **no**: 8 different windows in 8 items: the window moves |
| Size of one frame | input 256 × 256; ground truth 256 × 256 |
| Values (from a pure black and a pure white) | input from -0.365 to 1; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 3 channels, all identical: the colour is lost (one grey image copied three times); ground truth: 3 channels, all identical: the colour is lost (one grey image copied three times) |
| Degraded input | **made from the ground truth** while training |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 2 of 5 pictures arrived turned |
| Operations | 13 functions recorded; their order: **random** |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 256 × 256 × 3 | 5 | -0.365 to 1 | 3 channels, all identical: the colour is lost (one grey image copied three times) |
| ground truth (`gt`) | 256 × 256 × 3 | 5 | -1 to 1 | 3 channels, all identical: the colour is lost (one grey image copied three times) |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

5 frame(s) per item; 8 distinct windows over 8 draws.

This record does not keep the frame numbers item by item (records written before version 1.17.1 do not); the `.trace.md` of a run lists them.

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 2 of 5 probes arrive rotated (by 90, 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0024 | 0.9966 | 90° |
| [480, 640] | [256, 256] | 1.0107 | 0.9876 | no |
| [480, 480] | [256, 256] | 1.0113 | 0.9862 | no |
| [640, 480] | [256, 256] | 1.0106 | 0.9867 | no |
| [854, 480] | [256, 256] | 1.0024 | 0.9966 | 90° |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order. 12 distinct orders over 12 draws.

Order seen: `CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → ColorJitterStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → ColorJitterStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep`

<details><summary>The 13 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `ArtifactsDistortStep` | 1.0 | 12 |
| `ColorJitterStep` | 0.5 | 12 |
| `CropStep` | 1.0 | 12 |
| `DownsampleStep` | 1.467 | 12 |
| `FilmGrainStep` | 1.467 | 12 |
| `FixedBlurDistortStep` | 1.467 | 12 |
| `GammaCorrectionStep` | 1.467 | 12 |
| `GroundTruthSharpenStep` | 1.0 | 12 |
| `JpegStep` | 1.0 | 12 |
| `QuantizationStep` | 1.0 | 12 |
| `SizeMatchingStep` | 1.0 | 12 |
| `XAxisMotionStep` | 1.0 | 12 |
| `YAxisMotionStep` | 1.0 | 12 |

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
| Requirements judged | DART training loader under configs/train.yaml: windows of frames sampled over the clip, values in [-1, 1], grey content in three channels; target transformation unspecified in the inspected documents | where the requirements come from |
| Written on | 2026-11-03T14:32:36.758740+00:00 | date and time of the run, in universal time (UTC) |
| Project | /home/laura/02ImproveData/zDART/repo | the folder or repository of the project checked |
| Project version | e17b95cee2c27ded7642f8f158baaab0e8a00e8c | git commit of the project: the exact version of its code |
| Project changed locally | false | true if the project's code had changes not saved in git |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |

## The computer it ran on

The versions of Python and of the packages that read the pictures. A computer with other versions may read some pictures differently.

|  |  |
|---|---|
| Python | 3.12.5 |
| system | Linux-7.0.0-38-generic-x86_64-desconocido-with-glibc2.43 |
| numpy | 2.3.4 |
| torch | 2.9.0+cu126 |
| torchvision | 0.24.0+cu126 |
| opencv-python | 4.11.0.86 |
| albumentations | 2.0.8 |
| scipy | 1.16.2 |
| Pillow | 13.0.0 |
| scikit-image | 0.26.0 |

## How to run this again

The record does not say which command wrote it (records written before version 1.17 do not). The command line of DDC is described in [docs/COMMAND_LINE.md](https://github.com/uselessai/treatment-identity/blob/main/docs/COMMAND_LINE.md).

With the same version of DDC: `pip install "git+https://github.com/uselessai/treatment-identity.git@v1.14.0"`.
Every command has `--help` with examples (`python -m treatment_identity --help`).

## How to read the statuses

| Status | Meaning |
|---|---|
| ✅ PASS | the delivery met the declared requirement |
| ❌ FAIL | the delivery contradicts the declared requirement |
| ⚠️ UNDECL | no requirement was declared: the observation is reported without a verdict |
| ➖ N/A | the contract states that this check does not apply to this loader |
| ⏭️ SKIP | a requirement was declared, but DDC could not obtain the observation it needs |

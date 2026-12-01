# DDC report: DART

**Files:** [certificate.adapter.json (the record)](certificate.adapter.json) · [certificate.adapter.checks.csv (one row per check)](certificate.adapter.checks.csv) · [this loader's page](../README.md)

|  |  |
|---|---|
| expected_treatment | DART training loader under configs/train.yaml: windows of frames sampled over the clip, values in [-1, 1], grey content in three channels; target transformation unspecified in the inspected documents |
| created_utc | 2026-11-03T14:32:36.758740+00:00 |
| schema | treatment-certificate/1.3 |
| repository | /home/laura/02ImproveData/zDART/repo |
| commit | e17b95cee2c27ded7642f8f158baaab0e8a00e8c |
| working_tree_dirty | false |
| report written by | treatment_identity 1.17.0 |

## Result: ⚠️ UNDECLARED

Nothing was contradicted, but at least one check had no requirement to compare with. 4 checks: 3 PASS, 1 UNDECL.

No requirement declared: `target_transforms`

## Can these checks be trusted?

How DDC itself is validated, and what was run with this report.

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git a41fdc960965, modified)
- **Record format:** validated against the JSON schema `treatment-certificate/1.3` when it was written.
- **Self-test, run in this environment when this report was written:** ✅ PASSED (17 expected outcomes, 0 wrong, 0.9 s). A reference loader passes every delivery check, six loaders with one introduced defect each fail exactly their own check, and separability and geometry tell equal from different. Run it again with `treatment-identity-selftest`.
- **Controlled validation (Studies 1 and 2 of the article):** eleven introduced defects, each detected by its own check and by no other; no false alarm in 140 runs of the defect-free loader; 34 pairs of defects, both detected in all 170 runs. Data: `studies/data_1.14.0/M_summary.json` in https://github.com/uselessai/treatment-identity.
- **On your own loader:** change one line of a copy of it so that it breaks one property, and check that the matching check fails and no other (`examples/03_mutants.py`).
- **By hand:** below, every verdict opens to show the requirement, its source, what DDC ran, what it observed and the rule it applied; the raw values are in the JSON.
- **Step by step:** the `.trace.md` file listed under *Files* records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

<details><summary>Self-test output</summary>

```
1. reference loader — every exercised delivery gate must PASS
   OK   [PASS] precomputed_input: loader returns the pre-computed input at the loader-output boundary
   OK   [PASS] temporal_window: 8 distinct windows; 27/32 frames (84.4% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set
   OK   [PASS] target_transforms: sharpen applied 1x per frame, as declared
   OK   [PASS] operator_trace: 9 distinct orders over 12 draws
   OK   [PASS] value_range: 2 delivered stream(s) satisfy the declared finite range and fixture anchors
   OK   [PASS] channel_content: 2 delivered stream(s) retain the declared channel content

2. injected defects — each must turn its own gate red
   OK   ignore_precomputed   -> precomputed_input  FAIL
   OK   prefix_window        -> temporal_window    FAIL
   OK   double_sharpen       -> target_transforms  FAIL
   OK   fixed_order          -> operator_trace     FAIL
   OK   value_range          -> value_range        FAIL
   OK   channel_collapse     -> channel_content    FAIL

3. separability — must fail on unexpected equality, pass on real difference
   OK   separability[inert_factor] FAIL (wanted FAIL)
   OK   separability[real_factor]  PASS (wanted PASS)
   OK   separability[declared_same] PASS (wanted PASS)

4. geometry — aspect distortion must fail, faithful upscale must pass
   OK   FAIL (wanted FAIL) — delivered 368x640 distorts the declared 180x320 aspect ratio by 
   OK   PASS (wanted PASS) — delivered 360x640 preserves the declared aspect ratio

SELF-TEST PASSED: the suite discriminates.
```

</details>


## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ✅ PASS | `temporal_window` | consecutive frames, in a window that moves between draws | [[0, 0, 1, 2, 3], [0, 1, 2, 3, 4], [1, 2, 3, 4, 5], [2, 3, 4, 5, 6], [3, 4, 5, … | not recorded: declared in the code that called the check | 8 distinct windows; 11/32 frames (34.4% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set |
| ⚠️ UNDECL | `target_transforms` | 0 |  | not recorded: declared in the code that called the check | observed GroundTruthSharpenStep 1x per target frame; no expected count was declared in the inspected contract |
| ✅ PASS | `value_range` | {"lq": {"range": [-1.0, 1.0], "extrema required": false}, "… | {"lq": [-1.0, 1.0], "gt": [-1.0, 1.0]} | not recorded: declared in the code that called the check | 2 delivered stream(s) satisfy the declared finite range |
| ✅ PASS | `channel_content` | {"lq": {"channels": 3, "distinct": false}, "gt": {"channels… | {"lq": {"channels": [3], "smallest difference between channels": null}, "gt": {… | not recorded: declared in the code that called the check | 2 delivered stream(s) retain the declared channel content |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>temporal_window</code></summary>

1. **Requirement:** `consecutive frames, in a window that moves between draws` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: each item must hold the requested number of consecutive frames, and the window must move between draws.
3. **What DDC observed:** `[[0, 0, 1, 2, 3], [0, 1, 2, 3, 4], [1, 2, 3, 4, 5], [2, 3, 4, 5, 6], [3, 4, 5, 6, 7], [4, 5, 6, 7, 8], [5, 6, 7, 8, 9], [6, 7, 8, 9, 10]]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 8 distinct windows; 11/32 frames (34.4% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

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

<details><summary>⚠️ UNDECL · <code>target_transforms</code></summary>

1. **Requirement:** `0` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** The named transformation of the ground truth is recorded while items are drawn: calls per delivered frame must equal the declared count.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. observed GroundTruthSharpenStep 1x per target frame; no expected count was declared in the inspected contract
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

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

<details><summary>✅ PASS · <code>value_range</code></summary>

1. **Requirement:** `{"lq": {"range": [-1.0, 1.0], "extrema required": false}, "gt": {"range": [-1.0, 1.0], "extrema required": false}}` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Content-signature fixture (every crop holds pure 0 and 255 pixels): delivered values within the declared bounds and, when required, the 0/255 anchors arriving at those bounds.
3. **What DDC observed:** `{"lq": [-1.0, 1.0], "gt": [-1.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) satisfy the declared finite range
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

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

<details><summary>✅ PASS · <code>channel_content</code></summary>

1. **Requirement:** `{"lq": {"channels": 3, "distinct": false}, "gt": {"channels": 3, "distinct": false}}` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Content-signature fixture (a different pattern in each channel): channel count as declared and, when required, every pair of channels still different.
3. **What DDC observed:** `{"lq": {"channels": [3], "smallest difference between channels": null}, "gt": {"channels": [3], "smallest difference between channels": null}}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) retain the declared channel content
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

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

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 256 × 256 × 3 | 5 | [-0.365, 1.0] | 3 | True |
| ground truth (`gt`) | 256 × 256 × 3 | 5 | [-1.0, 1.0] | 3 | True |

### Frame window

5 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 2 of 5 probes arrive rotated (by 90, 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |
| [480, 640] | [256, 256] | 1.0107 | 0.9876 | 0.0229 |  |
| [480, 480] | [256, 256] | 1.0113 | 0.9862 | 0.0248 |  |
| [640, 480] | [256, 256] | 1.0106 | 0.9867 | 0.0237 |  |
| [854, 480] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

12 distinct orders over 12 draws.

Order seen: `CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → ColorJitterStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → ColorJitterStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep`

<details><summary>13 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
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

| Setting | Value |
|---|---|
| seed | 0 |
| requested_frames | 5 |
| window_draws | 8 |
| operator_draws | 12 |
| input_source_draws | 8 |
| stream_fixture | 100 frames, 512x512 signature |
| content_sources | ["480x854", "480x640", "480x480", "640x480", "854x480"] |

## Environment

|  |  |
|---|---|
| python | 3.12.5 |
| platform | Linux-7.0.0-38-generic-x86_64-desconocido-with-glibc2.43 |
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

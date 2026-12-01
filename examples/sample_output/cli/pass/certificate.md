# DDC report: toy_project.ClipDataset

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

|  |  |
|---|---|
| expected_treatment | the requirements of examples/contract.yml |
| created_utc | 2026-12-01T16:48:08.830541+00:00 |
| schema | treatment-certificate/1.3 |
| note 1 | command: python -m treatment_identity check --adapter examples/toy_adapter.py --contract examples/contract.yml --strict --out examples/out/cli/pass |
| note 2 | run from: <treatment-identity> |
| report written by | treatment_identity 1.17.1 |

## Result: ✅ PASS

Every declared requirement was met. 9 checks: 9 PASS.

## This run

- **DDC that wrote the record:** 1.17.1
- **DDC that wrote this report:** 1.17.1
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ✅ PASS | `requirement:frames` | 5 | 5 | examples/contract.yml | frames: declared 5 (examples/contract.yml); 5 frame(s) per item |
| ✅ PASS | `requirement:window` | moves | moves | examples/contract.yml | window: declared 'moves' (examples/contract.yml); 5 frame(s) per item; 8 distinct windows over 8 draws |
| ✅ PASS | `requirement:input` | stored | stored | examples/contract.yml | input: declared 'stored' (examples/contract.yml); the stored checkerboard was delivered in all 8 draws |
| ✅ PASS | `requirement:content` | crop | crop | examples/contract.yml | content: declared 'crop' (examples/contract.yml); the content arrives at its original scale: the loader crops it or passes it through whole |
| ✅ PASS | `requirement:value_range` | [0, 1] | {"lq": [0.0, 1.0], "gt": [0.0, 1.0]} | examples/contract.yml | value_range: declared [0, 1] (examples/contract.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]} |
| ✅ PASS | `requirement:channels` | 3 | 3 | examples/contract.yml | channels: declared 3 (examples/contract.yml); 3 channel(s) |
| ✅ PASS | `temporal_window` | consecutive frames, in a window that moves between draws | [[27, 28, 29, 30, 31], [16, 17, 18, 19, 20], [26, 27, 28, 29, 30], [6, 7, 8, 9,… | not recorded: declared in the code that called the check | 7 distinct windows; 24/32 frames (75.0% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set |
| ✅ PASS | `value_range` | {"lq": {"range": [0.0, 1.0], "extrema required": true}, "gt… | {"lq": [0.0, 1.0], "gt": [0.0, 1.0]} | not recorded: declared in the code that called the check | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| ✅ PASS | `channel_content` | {"lq": {"channels": 3, "distinct": true}, "gt": {"channels"… | {"lq": {"channels": [3], "smallest difference between channels": 0.188235294073… | not recorded: declared in the code that called the check | 2 delivered stream(s) retain the declared channel content |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:frames</code></summary>

1. **Requirement:** `5` — from `examples/contract.yml`
2. **What DDC ran and the rule it applied:** Frame-window fixture (a clip whose frame i has every pixel at value i), 8 draws: the number of frames in each delivered item must equal the declared number.
3. **What DDC observed:** `5`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 5 (examples/contract.yml); 5 frame(s) per item
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 5,
  "observed": 5,
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:window</code></summary>

1. **Requirement:** `moves` — from `examples/contract.yml`
2. **What DDC ran and the rule it applied:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: 'moves' if more than one distinct window appears, 'fixed' if one. N/A for single images.
3. **What DDC observed:** `moves`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. window: declared 'moves' (examples/contract.yml); 5 frame(s) per item; 8 distinct windows over 8 draws
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": "moves",
  "observed": "moves",
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:input</code></summary>

1. **Requirement:** `stored` — from `examples/contract.yml`
2. **What DDC ran and the rule it applied:** Stored-input fixture (checkerboard input, flat grey ground truth), 8 draws: 'stored' if the checkerboard comes back in all 8 (score >= 0.8), 'made' if in none.
3. **What DDC observed:** `stored`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. input: declared 'stored' (examples/contract.yml); the stored checkerboard was delivered in all 8 draws
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": "stored",
  "observed": "stored",
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:content</code></summary>

1. **Requirement:** `crop` — from `examples/contract.yml`
2. **What DDC ran and the rule it applied:** Content fixtures with a known period on each axis: measured period / drawn period on each axis; both 1 = crop, equal = rescale, different = reshape (tolerance 0.06).
3. **What DDC observed:** `crop`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. content: declared 'crop' (examples/contract.yml); the content arrives at its original scale: the loader crops it or passes it through whole
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "declared": "crop",
  "observed": "crop",
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:value_range</code></summary>

1. **Requirement:** `[0, 1]` — from `examples/contract.yml`
2. **What DDC ran and the rule it applied:** Stream fixture: the smallest and largest delivered values of every stream must lie within the declared bounds.
3. **What DDC observed:** `{"lq": [0.0, 1.0], "gt": [0.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. value_range: declared [0, 1] (examples/contract.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]}
5. **Raw evidence** (in the JSON, `gates[4].evidence`):

```json
{
  "declared": [
    0,
    1
  ],
  "observed": {
    "lq": [
      0.0,
      1.0
    ],
    "gt": [
      0.0,
      1.0
    ]
  },
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:channels</code></summary>

1. **Requirement:** `3` — from `examples/contract.yml`
2. **What DDC ran and the rule it applied:** Stream fixture: the number of channels of the delivered ground truth (or input) must equal the declared number.
3. **What DDC observed:** `3`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. channels: declared 3 (examples/contract.yml); 3 channel(s)
5. **Raw evidence** (in the JSON, `gates[5].evidence`):

```json
{
  "declared": 3,
  "observed": 3,
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>temporal_window</code></summary>

1. **Requirement:** `consecutive frames, in a window that moves between draws` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: each item must hold the requested number of consecutive frames, and the window must move between draws.
3. **What DDC observed:** `[[27, 28, 29, 30, 31], [16, 17, 18, 19, 20], [26, 27, 28, 29, 30], [6, 7, 8, 9, 10], [3, 4, 5, 6, 7], [23, 24, 25, 26, 27], [3, 4, 5, 6, 7], [20, 21, 22, 23, 24]]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 7 distinct windows; 24/32 frames (75.0% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set
5. **Raw evidence** (in the JSON, `gates[6].evidence`):

```json
{
  "windows_observed": [
    [
      27,
      28,
      29,
      30,
      31
    ],
    [
      16,
      17,
      18,
      19,
      20
    ],
    [
      26,
      27,
      28,
      29,
      30
    ],
    [
      6,
      7,
      8,
      9,
      10
    ],
    [
      3,
      4,
      5,
      6,
      7
    ],
    [
      23,
      24,
      25,
      26,
      27
    ],
    [
      3,
      4,
      5,
      6,
      7
    ],
    [
      20,
      21,
      22,
      23,
      24
    ]
  ],
  "distinct_windows": 7,
  "unique_frames": [
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
    26,
    27,
    28,
    29,
    30,
    31
  ],
  "coverage_of_clip": 0.75,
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

<details><summary>✅ PASS · <code>value_range</code></summary>

1. **Requirement:** `{"lq": {"range": [0.0, 1.0], "extrema required": true}, "gt": {"range": [0.0, 1.0], "extrema required": true}}` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Content-signature fixture (every crop holds pure 0 and 255 pixels): delivered values within the declared bounds and, when required, the 0/255 anchors arriving at those bounds.
3. **What DDC observed:** `{"lq": [0.0, 1.0], "gt": [0.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) satisfy the declared finite range and fixture anchors
5. **Raw evidence** (in the JSON, `gates[7].evidence`):

```json
{
  "boundary": "loader_output",
  "streams": {
    "lq": {
      "declared": [
        0.0,
        1.0
      ],
      "atol": 1e-05,
      "require_finite": true,
      "require_extrema": true,
      "finite": true,
      "dtype": "float32",
      "observed": [
        0.0,
        1.0
      ]
    },
    "gt": {
      "declared": [
        0.0,
        1.0
      ],
      "atol": 1e-05,
      "require_finite": true,
      "require_extrema": true,
      "finite": true,
      "dtype": "float32",
      "observed": [
        0.0,
        1.0
      ]
    }
  }
}
```

</details>

<details><summary>✅ PASS · <code>channel_content</code></summary>

1. **Requirement:** `{"lq": {"channels": 3, "distinct": true}, "gt": {"channels": 3, "distinct": true}}` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Content-signature fixture (a different pattern in each channel): channel count as declared and, when required, every pair of channels still different.
3. **What DDC observed:** `{"lq": {"channels": [3], "smallest difference between channels": 0.18823529407382011}, "gt": {"channels": [3], "smallest difference between channels": 0.18823529407382011}}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) retain the declared channel content
5. **Raw evidence** (in the JSON, `gates[8].evidence`):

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
      "require_distinct_channels": true,
      "channel_atol": 1e-05,
      "minimum_pairwise_channel_mae": 0.18823529407382011,
      "pairwise_comparisons": 15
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
      "require_distinct_channels": true,
      "channel_atol": 1e-05,
      "minimum_pairwise_channel_mae": 0.18823529407382011,
      "pairwise_comparisons": 15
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
| Size of one frame | input 128 × 128; ground truth 128 × 128 |
| Values (from a pure black and a pure white) | input from 0 to 1; ground truth from 0 to 1: the 0–1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **read from disk** (stored pairs) |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | no picture arrived turned |
| Operations | the adapter exposes no operator instrumentation |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 128 × 128 × 3 | 5 | 0 to 1 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 128 × 128 × 3 | 5 | 0 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

5 frame(s) per item; 8 distinct windows over 8 draws.

| Item | Frames delivered |
|---|---|
| 1 | frames 108–112 |
| 2 | frames 123–127 |
| 3 | frames 106–110 |
| 4 | frames 114–118 |
| 5 | frames 96–100 |
| 6 | frames 68–72 |
| 7 | frames 9–13 |
| 8 | frames 45–49 |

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [128, 128] | 1.0106 | 0.9861 | no |
| [480, 640] | [128, 128] | 1.0106 | 0.9861 | no |
| [480, 480] | [128, 128] | 1.0113 | 0.9861 | no |
| [640, 480] | [128, 128] | 1.0113 | 0.9861 | no |
| [854, 480] | [128, 128] | 1.0106 | 0.9861 | no |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order. the adapter exposes no operator instrumentation.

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
| python | 3.10.14 |
| platform | Linux-7.0.0-38-generic-x86_64-desconocido-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.1.2 |
| torchvision | 0.16.2 |
| opencv-python | 4.10.0.84 |
| albumentations | 2.0.8 |
| scipy | 1.14.1 |
| Pillow | 9.5.0 |
| scikit-image | 0.24.0 |
| treatment-identity | 1.17.1 (git 63debf166953) |

## How to run this again

From the folder `<treatment-identity>`:

```bash
python -m treatment_identity check --adapter examples/toy_adapter.py --contract examples/contract.yml --strict --out examples/out/cli/pass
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

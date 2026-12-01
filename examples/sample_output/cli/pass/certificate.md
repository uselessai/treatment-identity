# DDC report: toy_project.ClipDataset

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ✅ PASS

Every declared requirement was met. 9 checks: 9 PASS.

## This run

- **DDC that wrote the record:** 1.17.1 (exact code: git commit `a100c087e6c6`; a git commit identifies one exact version of DDC's code in its repository)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `a100c087e6c6`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `c3b46973b6ff32f2` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ✅ PASS | Frames per item | 5 | 5 frames per item | examples/contract.yml |
| ✅ PASS | The frame window moves (a different clip each time) | moves | 5 frames per item; 8 distinct windows over 8 items | examples/contract.yml |
| ✅ PASS | Where the degraded input comes from | stored | the stored checkerboard was delivered in all 8 items | examples/contract.yml |
| ✅ PASS | The picture is cut, resized or stretched | crop | the content arrives at its original scale: the loader crops it or passes it through whole | examples/contract.yml |
| ✅ PASS | Range of the delivered values | [0, 1] | delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]} | examples/contract.yml |
| ✅ PASS | Colour channels | 3 | 3 channel(s) | examples/contract.yml |
| ✅ PASS | The frame window moves (a different clip each time) | consecutive frames, in a window that moves between items | 7 distinct windows; 24/32 frames (75.0% of the clip) reached in 8 pictures at seed 0 --- a reproducible lower bound on coverage, not the reachable set | the code that called the check |
| ✅ PASS | Range of the delivered values | input from 0 to 1; ground truth from 0 to 1 | 2 delivered streams satisfy the declared finite range and fixture anchors | the code that called the check |
| ✅ PASS | Colour channels keep their content | input 3 channels, each different; ground truth 3 channels, each different | 2 delivered streams retain the declared channel content | the code that called the check |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>✅ PASS · Frames per item</summary>

Name in the record and in the CSV: `requirement:frames`.

1. **Requirement:** `5` — from `examples/contract.yml`
2. **What DDC did, and how it decided:** DDC stores a clip in which every pixel of frame i has the value i, asks the loader for items and counts the frames in each: PASS if each item has this many.
3. **What DDC observed:** `5`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 5 (examples/contract.yml); 5 frame(s) per item
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 5,
  "observed": 5,
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · The frame window moves (a different clip each time)</summary>

Name in the record and in the CSV: `requirement:window`.

1. **Requirement:** `moves` — from `examples/contract.yml`
2. **What DDC did, and how it decided:** The same clip (frame i painted with the number i): DDC asks for 8 items and reads which frames each one holds. 'moves' if the 8 items do not all hold the same frames, 'fixed' if they all do. Not applicable (N/A) to loaders of single images.
3. **What DDC observed:** `moves`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. window: declared 'moves' (examples/contract.yml); 5 frame(s) per item; 8 distinct windows over 8 draws
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": "moves",
  "observed": "moves",
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · Where the degraded input comes from</summary>

Name in the record and in the CSV: `requirement:input`.

1. **Requirement:** `stored` — from `examples/contract.yml`
2. **What DDC did, and how it decided:** DDC stores a checkerboard as the degraded input and a flat grey as the ground truth, and asks for 8 items: 'stored' if the checkerboard arrives in all 8 (the input is read from disk), 'made' if in none (the input is made from the ground truth).
3. **What DDC observed:** `stored`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. input: declared 'stored' (examples/contract.yml); the stored checkerboard was delivered in all 8 draws
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": "stored",
  "observed": "stored",
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · The picture is cut, resized or stretched</summary>

Name in the record and in the CSV: `requirement:content`.

1. **Requirement:** `crop` — from `examples/contract.yml`
2. **What DDC did, and how it decided:** DDC stores bars of known width in pictures of five proportions, asks for items and measures the width of the bars in what comes back, across and down: unchanged both ways is 'crop' (a piece is cut out), changed equally is 'rescale' (resized, shape kept), changed unequally is 'reshape' (stretched).
3. **What DDC observed:** `crop`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. content: declared 'crop' (examples/contract.yml); the content arrives at its original scale: the loader crops it or passes it through whole
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

```json
{
  "declared": "crop",
  "observed": "crop",
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · Range of the delivered values</summary>

Name in the record and in the CSV: `requirement:value_range`.

1. **Requirement:** `[0, 1]` — from `examples/contract.yml`
2. **What DDC did, and how it decided:** DDC stores an image with pure black (0) and pure white (255) pixels, asks the loader for one item and reads the smallest and the largest number in what it delivers (input and ground truth): PASS if both lie between low and high.
3. **What DDC observed:** `{"lq": [0.0, 1.0], "gt": [0.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. value_range: declared [0, 1] (examples/contract.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]}
5. **The values DDC recorded** (in the JSON, `gates[4].evidence`):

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

<details><summary>✅ PASS · Colour channels</summary>

Name in the record and in the CSV: `requirement:channels`.

1. **Requirement:** `3` — from `examples/contract.yml`
2. **What DDC did, and how it decided:** The number of channels of the delivered ground truth (of the input, when there is no ground truth): 3 for colour, 1 for grey.
3. **What DDC observed:** `3`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. channels: declared 3 (examples/contract.yml); 3 channel(s)
5. **The values DDC recorded** (in the JSON, `gates[5].evidence`):

```json
{
  "declared": 3,
  "observed": 3,
  "source": "examples/contract.yml"
}
```

</details>

<details><summary>✅ PASS · The frame window moves (a different clip each time)</summary>

Name in the record and in the CSV: `temporal_window`.

1. **Requirement:** `consecutive frames, in a window that moves between draws` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: each item must hold the requested number of consecutive frames, and the window must move between draws.
3. **What DDC observed:** `[[27, 28, 29, 30, 31], [16, 17, 18, 19, 20], [26, 27, 28, 29, 30], [6, 7, 8, 9, 10], [3, 4, 5, 6, 7], [23, 24, 25, 26, 27], [3, 4, 5, 6, 7], [20, 21, 22, 23, 24]]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 7 distinct windows; 24/32 frames (75.0% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set
5. **The values DDC recorded** (in the JSON, `gates[6].evidence`):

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

<details><summary>✅ PASS · Range of the delivered values</summary>

Name in the record and in the CSV: `value_range`.

1. **Requirement:** `{"lq": {"range": [0.0, 1.0], "extrema required": true}, "gt": {"range": [0.0, 1.0], "extrema required": true}}` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** Content-signature fixture (every crop holds pure 0 and 255 pixels): delivered values within the declared bounds and, when required, the 0/255 anchors arriving at those bounds.
3. **What DDC observed:** `{"lq": [0.0, 1.0], "gt": [0.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) satisfy the declared finite range and fixture anchors
5. **The values DDC recorded** (in the JSON, `gates[7].evidence`):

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

<details><summary>✅ PASS · Colour channels keep their content</summary>

Name in the record and in the CSV: `channel_content`.

1. **Requirement:** `{"lq": {"channels": 3, "distinct": true}, "gt": {"channels": 3, "distinct": true}}` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** Content-signature fixture (a different pattern in each channel): channel count as declared and, when required, every pair of channels still different.
3. **What DDC observed:** `{"lq": {"channels": [3], "smallest difference between channels": 0.18823529407382011}, "gt": {"channels": [3], "smallest difference between channels": 0.18823529407382011}}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) retain the declared channel content
5. **The values DDC recorded** (in the JSON, `gates[8].evidence`):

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
| Requirements judged | the requirements of examples/contract.yml | where the requirements come from |
| Written on | 2026-12-01T17:25:49.205773+00:00 | date and time of the run, in universal time (UTC) |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |
| Note 1 | command: python -m treatment_identity check --adapter examples/toy_adapter.py --contract examples/contract.yml --strict --out examples/out/cli/pass | the command that wrote this record |
| Note 2 | run from: <treatment-identity> | the folder it was run from |

## The computer it ran on

The versions of Python and of the packages that read the pictures. A computer with other versions may read some pictures differently.

|  |  |
|---|---|
| Python | 3.10.14 |
| system | Linux-7.0.0-38-generic-x86_64-desconocido-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.1.2 |
| torchvision | 0.16.2 |
| opencv-python | 4.10.0.84 |
| albumentations | 2.0.8 |
| scipy | 1.14.1 |
| Pillow | 9.5.0 |
| scikit-image | 0.24.0 |
| treatment-identity | 1.17.1 (git a100c087e6c6) |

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

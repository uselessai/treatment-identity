# DDC report: ClipDataset

**Files:** [wizard_certificate.json (the record)](wizard_certificate.json) · [wizard_certificate.checks.csv (one row per check)](wizard_certificate.checks.csv) · [wizard_certificate.trace.md (what DDC did, step by step)](wizard_certificate.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ✅ PASS

Every declared requirement was met. 9 checks: 9 PASS.

## This run

- **DDC that wrote the record:** 1.17.1 (exact code: git commit `a100c087e6c6`; a git commit identifies one exact version of DDC's code in its repository)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `a100c087e6c6`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [wizard_certificate.trace.md](wizard_certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same items twice with the same seed and got exactly the same data.

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `59a0da321bc89775` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ✅ PASS | Where the degraded input comes from | stored | the stored checkerboard was delivered in all 8 items | options.yml: datasets.train.dataroot_lq |
| ✅ PASS | Frames per item | 5 | 5 frames per item | options.yml: datasets.train.num_frame |
| ✅ PASS | Size of the delivered ground truth | 128 | all 6 stored sizes delivered as [128, 128] | options.yml: datasets.train.gt_size |
| ✅ PASS | The frame window moves (a different clip each time) | moves | 5 frames per item; 7 distinct windows over 8 items | contract_wizard.yml |
| ✅ PASS | The picture is cut, resized or stretched | crop | the content arrives at its original scale: the loader crops it or passes it through whole | contract_wizard.yml |
| ✅ PASS | Range of the delivered values | [0, 1] | delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]} | contract_wizard.yml |
| ✅ PASS | Colour channels | 3 | 3 channel(s) | contract_wizard.yml |
| ✅ PASS | Follows a change of the configuration: frames per item | the delivery follows the change | options.yml: datasets.train.num_frame changed to 2: the delivery follows | — |
| ✅ PASS | Follows a change of the configuration: size of the delivered ground truth | the delivery follows the change | options.yml: datasets.train.gt_size changed to 64: the delivery follows | — |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>✅ PASS · Where the degraded input comes from</summary>

Name in the record and in the CSV: `requirement:input`.

1. **Requirement:** `stored` — from `options.yml: datasets.train.dataroot_lq`
2. **What DDC did, and how it decided:** DDC stores a checkerboard as the degraded input and a flat grey as the ground truth, and asks for 8 items: 'stored' if the checkerboard arrives in all 8 (the input is read from disk), 'made' if in none (the input is made from the ground truth).
3. **What DDC observed:** `stored`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. input: declared 'stored' (options.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": "stored",
  "observed": "stored",
  "source": "options.yml: datasets.train.dataroot_lq"
}
```

</details>

<details><summary>✅ PASS · Frames per item</summary>

Name in the record and in the CSV: `requirement:frames`.

1. **Requirement:** `5` — from `options.yml: datasets.train.num_frame`
2. **What DDC did, and how it decided:** DDC stores a clip in which every pixel of frame i has the value i, asks the loader for items and counts the frames in each: PASS if each item has this many.
3. **What DDC observed:** `5`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 5 (options.yml: datasets.train.num_frame); 5 frame(s) per item
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 5,
  "observed": 5,
  "source": "options.yml: datasets.train.num_frame"
}
```

</details>

<details><summary>✅ PASS · Size of the delivered ground truth</summary>

Name in the record and in the CSV: `requirement:patch`.

1. **Requirement:** `128` — from `options.yml: datasets.train.gt_size`
2. **What DDC did, and how it decided:** DDC stores pictures of six sizes (a 512 x 512 square and five of other proportions) and measures the ground truth that comes back: PASS if all six have this size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared 128 (options.yml: datasets.train.gt_size); all 6 stored sizes delivered as [128, 128]
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": 128,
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
  "source": "options.yml: datasets.train.gt_size"
}
```

</details>

<details><summary>✅ PASS · The frame window moves (a different clip each time)</summary>

Name in the record and in the CSV: `requirement:window`.

1. **Requirement:** `moves` — from `contract_wizard.yml`
2. **What DDC did, and how it decided:** The same clip (frame i painted with the number i): DDC asks for 8 items and reads which frames each one holds. 'moves' if the 8 items do not all hold the same frames, 'fixed' if they all do. Not applicable (N/A) to loaders of single images.
3. **What DDC observed:** `moves`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. window: declared 'moves' (contract_wizard.yml); 5 frame(s) per item; 7 distinct windows over 8 draws
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

```json
{
  "declared": "moves",
  "observed": "moves",
  "source": "contract_wizard.yml"
}
```

</details>

<details><summary>✅ PASS · The picture is cut, resized or stretched</summary>

Name in the record and in the CSV: `requirement:content`.

1. **Requirement:** `crop` — from `contract_wizard.yml`
2. **What DDC did, and how it decided:** DDC stores bars of known width in pictures of five proportions, asks for items and measures the width of the bars in what comes back, across and down: unchanged both ways is 'crop' (a piece is cut out), changed equally is 'rescale' (resized, shape kept), changed unequally is 'reshape' (stretched).
3. **What DDC observed:** `crop`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. content: declared 'crop' (contract_wizard.yml); the content arrives at its original scale: the loader crops it or passes it through whole
5. **The values DDC recorded** (in the JSON, `gates[4].evidence`):

```json
{
  "declared": "crop",
  "observed": "crop",
  "source": "contract_wizard.yml"
}
```

</details>

<details><summary>✅ PASS · Range of the delivered values</summary>

Name in the record and in the CSV: `requirement:value_range`.

1. **Requirement:** `[0, 1]` — from `contract_wizard.yml`
2. **What DDC did, and how it decided:** DDC stores an image with pure black (0) and pure white (255) pixels, asks the loader for one item and reads the smallest and the largest number in what it delivers (input and ground truth): PASS if both lie between low and high.
3. **What DDC observed:** `{"lq": [0.0, 1.0], "gt": [0.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. value_range: declared [0, 1] (contract_wizard.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]}
5. **The values DDC recorded** (in the JSON, `gates[5].evidence`):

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
  "source": "contract_wizard.yml"
}
```

</details>

<details><summary>✅ PASS · Colour channels</summary>

Name in the record and in the CSV: `requirement:channels`.

1. **Requirement:** `3` — from `contract_wizard.yml`
2. **What DDC did, and how it decided:** The number of channels of the delivered ground truth (of the input, when there is no ground truth): 3 for colour, 1 for grey.
3. **What DDC observed:** `3`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. channels: declared 3 (contract_wizard.yml); 3 channel(s)
5. **The values DDC recorded** (in the JSON, `gates[6].evidence`):

```json
{
  "declared": 3,
  "observed": 3,
  "source": "contract_wizard.yml"
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: frames per item</summary>

Name in the record and in the CSV: `follows:frames`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `2`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options.yml: datasets.train.num_frame changed to 2: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[7].evidence`):

```json
{
  "requirement": "frames",
  "setting": "options.yml: datasets.train.num_frame",
  "from": 5,
  "to": 2,
  "expected": 2,
  "observed": 2,
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: size of the delivered ground truth</summary>

Name in the record and in the CSV: `follows:patch`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [64, 64]}, {"stored": [480, 854], "delivered": [64, 64]}, {"stored": [480, 640], "delivered": [64, 64]}, {"stored": [480, 480], "delivered": [64, 64]}, {"stored": [640, 480], "delivered": [64, 64]}, {"stored": [854, 480], "delivered": [64, 64]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options.yml: datasets.train.gt_size changed to 64: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[8].evidence`):

```json
{
  "requirement": "patch",
  "setting": "options.yml: datasets.train.gt_size",
  "from": 128,
  "to": 64,
  "expected": 64,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        64,
        64
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        64,
        64
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        64,
        64
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        64,
        64
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        64,
        64
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        64,
        64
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
| Frames per item | **5** |
| Same frames every time? | **no**: 7 different windows in 8 items: the window moves |
| Size of one frame | input 128 × 128; ground truth 128 × 128 |
| Values (from a pure black and a pure white) | input from 0 to 1; ground truth from 0 to 1: the 0–1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **read from disk** (stored pairs) |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | no picture arrived turned |
| Operations | 13 functions recorded; their order: **fixed** |
| True/false settings switched | 1; 1 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 128 × 128 × 3 | 5 | 0 to 1 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 128 × 128 × 3 | 5 | 0 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

5 frame(s) per item; 7 distinct windows over 8 draws.

| Item | Frames delivered |
|---|---|
| 1 | frames 13–17 |
| 2 | frames 15–19 |
| 3 | frames 11–15 |
| 4 | frames 3–7 |
| 5 | frames 2–6 |
| 6 | frames 11–15 |
| 7 | frames 6–10 |
| 8 | frames 8–12 |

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
| [480, 640] | [128, 128] | 1.0106 | 0.9867 | no |
| [480, 480] | [128, 128] | 1.0113 | 0.9861 | no |
| [640, 480] | [128, 128] | 1.0113 | 0.9861 | no |
| [854, 480] | [128, 128] | 1.0113 | 0.9861 | no |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 1 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 13 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `data.py:<genexpr>` | 0.9 | 12 |
| `data.py:<listcomp>` | 0.6 | 12 |
| `data.py:ClipDataset.<listcomp>` | 0.4 | 12 |
| `data.py:ClipDataset.__getitem__` | 0.2 | 12 |
| `data.py:ClipDataset.__len__` | 0.2 | 12 |
| `data.py:to_tensor` | 0.4 | 12 |
| `numpy.ndarray.copy` | 0.4 | 12 |
| `numpy.stack` | 0.4 | 12 |
| `random.randint` | 0.6 | 12 |
| `random.Random.random` | 0.2 | 12 |
| `torch.from_numpy` | 0.4 | 12 |
| `torch.Tensor.float` | 0.4 | 12 |
| `torch.Tensor.permute` | 0.4 | 12 |

</details>

### True/false settings switched (wizard)

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. Before switching anything it checked that the loader delivers exactly the same thing twice with the same seed, so a change below is caused by the switch. A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options.yml: datasets.train.use_hflip` | True → False | changes the delivery | the operations that ran change; the delivered images change (fingerprint `59a0da321bc89775` → `437a394981a3cc92`) |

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
| Requirements judged | the requirements of the project's configuration and of contract_wizard.yml | where the requirements come from |
| Written on | 2026-12-01T17:25:40.405961+00:00 | date and time of the run, in universal time (UTC) |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |
| Note 1 | command: python -m treatment_identity.wizard --cwd <treatment-identity>/examples/out/wizard_project --answers <treatment-identity>/exampl… | the command that wrote this record |
| Note 2 | run from: <treatment-identity>/examples | the folder it was run from |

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

From the folder `<treatment-identity>/examples`:

```bash
python -m treatment_identity.wizard --cwd <treatment-identity>/examples/out/wizard_project --answers <treatment-identity>/examples/out/wizard_answers.json --contract contract_wizard.yml --profile <treatment-identity>/examples/out/wizard_profile.json --certificate <treatment-identity>/examples/out/wizard_certificate.json --follow-config -- python train.py -opt options.yml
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

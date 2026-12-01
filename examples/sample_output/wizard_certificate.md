# DDC report: ClipDataset

**Files:** [wizard_certificate.json (the record)](wizard_certificate.json) · [wizard_certificate.checks.csv (one row per check)](wizard_certificate.checks.csv) · [wizard_certificate.trace.md (what DDC did, step by step)](wizard_certificate.trace.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration and of contract_wizard.yml |
| created_utc | 2026-12-01T16:48:00.849220+00:00 |
| schema | treatment-certificate/1.3 |
| note 1 | command: python -m treatment_identity.wizard --cwd <treatment-identity>/examples/out/wizard_project --answers <treatment-identity>/exampl… |
| note 2 | run from: <treatment-identity>/examples |
| report written by | treatment_identity 1.17.1 |

## Result: ✅ PASS

Every declared requirement was met. 9 checks: 9 PASS.

## This run

- **DDC that wrote the record:** 1.17.1
- **DDC that wrote this report:** 1.17.1
- **Step by step:** [wizard_certificate.trace.md](wizard_certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ✅ PASS | `requirement:input` | stored | stored | options.yml: datasets.train.dataroot_lq | input: declared 'stored' (options.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws |
| ✅ PASS | `requirement:frames` | 5 | 5 | options.yml: datasets.train.num_frame | frames: declared 5 (options.yml: datasets.train.num_frame); 5 frame(s) per item |
| ✅ PASS | `requirement:patch` | 128 | [{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], … | options.yml: datasets.train.gt_size | patch: declared 128 (options.yml: datasets.train.gt_size); all 6 stored sizes delivered as [128, 128] |
| ✅ PASS | `requirement:window` | moves | moves | contract_wizard.yml | window: declared 'moves' (contract_wizard.yml); 5 frame(s) per item; 7 distinct windows over 8 draws |
| ✅ PASS | `requirement:content` | crop | crop | contract_wizard.yml | content: declared 'crop' (contract_wizard.yml); the content arrives at its original scale: the loader crops it or passes it through whole |
| ✅ PASS | `requirement:value_range` | [0, 1] | {"lq": [0.0, 1.0], "gt": [0.0, 1.0]} | contract_wizard.yml | value_range: declared [0, 1] (contract_wizard.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]} |
| ✅ PASS | `requirement:channels` | 3 | 3 | contract_wizard.yml | channels: declared 3 (contract_wizard.yml); 3 channel(s) |
| ✅ PASS | `follows:frames` |  | 2 |  | options.yml: datasets.train.num_frame changed to 2: the delivery follows |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [64, 64]}, {"stored": [480, 854], "d… |  | options.yml: datasets.train.gt_size changed to 64: the delivery follows |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:input</code></summary>

1. **Requirement:** `stored` — from `options.yml: datasets.train.dataroot_lq`
2. **What DDC ran and the rule it applied:** Stored-input fixture (checkerboard input, flat grey ground truth), 8 draws: 'stored' if the checkerboard comes back in all 8 (score >= 0.8), 'made' if in none.
3. **What DDC observed:** `stored`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. input: declared 'stored' (options.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": "stored",
  "observed": "stored",
  "source": "options.yml: datasets.train.dataroot_lq"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:frames</code></summary>

1. **Requirement:** `5` — from `options.yml: datasets.train.num_frame`
2. **What DDC ran and the rule it applied:** Frame-window fixture (a clip whose frame i has every pixel at value i), 8 draws: the number of frames in each delivered item must equal the declared number.
3. **What DDC observed:** `5`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 5 (options.yml: datasets.train.num_frame); 5 frame(s) per item
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 5,
  "observed": 5,
  "source": "options.yml: datasets.train.num_frame"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:patch</code></summary>

1. **Requirement:** `128` — from `options.yml: datasets.train.gt_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared 128 (options.yml: datasets.train.gt_size); all 6 stored sizes delivered as [128, 128]
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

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

<details><summary>✅ PASS · <code>requirement:window</code></summary>

1. **Requirement:** `moves` — from `contract_wizard.yml`
2. **What DDC ran and the rule it applied:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: 'moves' if more than one distinct window appears, 'fixed' if one. N/A for single images.
3. **What DDC observed:** `moves`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. window: declared 'moves' (contract_wizard.yml); 5 frame(s) per item; 7 distinct windows over 8 draws
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "declared": "moves",
  "observed": "moves",
  "source": "contract_wizard.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:content</code></summary>

1. **Requirement:** `crop` — from `contract_wizard.yml`
2. **What DDC ran and the rule it applied:** Content fixtures with a known period on each axis: measured period / drawn period on each axis; both 1 = crop, equal = rescale, different = reshape (tolerance 0.06).
3. **What DDC observed:** `crop`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. content: declared 'crop' (contract_wizard.yml); the content arrives at its original scale: the loader crops it or passes it through whole
5. **Raw evidence** (in the JSON, `gates[4].evidence`):

```json
{
  "declared": "crop",
  "observed": "crop",
  "source": "contract_wizard.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:value_range</code></summary>

1. **Requirement:** `[0, 1]` — from `contract_wizard.yml`
2. **What DDC ran and the rule it applied:** Stream fixture: the smallest and largest delivered values of every stream must lie within the declared bounds.
3. **What DDC observed:** `{"lq": [0.0, 1.0], "gt": [0.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. value_range: declared [0, 1] (contract_wizard.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]}
5. **Raw evidence** (in the JSON, `gates[5].evidence`):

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

<details><summary>✅ PASS · <code>requirement:channels</code></summary>

1. **Requirement:** `3` — from `contract_wizard.yml`
2. **What DDC ran and the rule it applied:** Stream fixture: the number of channels of the delivered ground truth (or input) must equal the declared number.
3. **What DDC observed:** `3`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. channels: declared 3 (contract_wizard.yml); 3 channel(s)
5. **Raw evidence** (in the JSON, `gates[6].evidence`):

```json
{
  "declared": 3,
  "observed": 3,
  "source": "contract_wizard.yml"
}
```

</details>

<details><summary>✅ PASS · <code>follows:frames</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `2`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options.yml: datasets.train.num_frame changed to 2: the delivery follows
5. **Raw evidence** (in the JSON, `gates[7].evidence`):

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

<details><summary>✅ PASS · <code>follows:patch</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [64, 64]}, {"stored": [480, 854], "delivered": [64, 64]}, {"stored": [480, 640], "delivered": [64, 64]}, {"stored": [480, 480], "delivered": [64, 64]}, {"stored": [640, 480], "delivered": [64, 64]}, {"stored": [854, 480], "delivered": [64, 64]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options.yml: datasets.train.gt_size changed to 64: the delivery follows
5. **Raw evidence** (in the JSON, `gates[8].evidence`):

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

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. Before switching anything it checked that the loader delivers exactly the same thing twice with the same seed, so a change below is caused by the switch.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options.yml: datasets.train.use_hflip` | True → False | changes the delivery | the operations that ran change; the delivered images change |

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

# DDC report: RealESRGANDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](../README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T15:40:47.180195+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.1 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 6 checks: 4 FAIL, 2 PASS.

Failed: `requirement:scale`, `requirement:patch`, `follows:scale`, `follows:patch`  
## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1

## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ❌ FAIL | `requirement:scale` | 4 | 1.0 | options/train_realesrnet_x4plus.yml: scale | scale: declared 4 (options/train_realesrnet_x4plus.yml: scale); target [400, 400], input [400, 400] |
| ❌ FAIL | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [400, 400]}, {"stored": [480, 854], … | options/train_realesrnet_x4plus.yml: gt_size | patch: declared 256 (options/train_realesrnet_x4plus.yml: gt_size); stored stream fixture delivered [400, 400]; stored [480, 854] delivered [400, 400]; stored [480, 640] delivered [400, 400]; stored [480, 480] delivered [400, 400]; stored [640, 480] delivered… |
| ✅ PASS | `requirement:rotation` | none | 0 of 5 probes rotated | options/train_realesrnet_x4plus.yml: datasets.train.use_rot | rotation: declared 'none' (options/train_realesrnet_x4plus.yml: datasets.train.use_rot); 0 of 5 probes rotated |
| ❌ FAIL | `follows:scale` |  | 1.0 |  | options/train_realesrnet_x4plus.yml: scale changed to 2: the delivery does not follow (observed 1.0) |
| ❌ FAIL | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [400, 400]}, {"stored": [480, 854], … |  | options/train_realesrnet_x4plus.yml: gt_size changed to 128: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [400, 400]}, {'stored': [480, 854], 'delivered': [400, 400]}, {'stored': [480, 640], 'delivered': [400, 400]}, {'sto… |
| ✅ PASS | `follows:rotation` |  | 3 of 5 probes rotated |  | options/train_realesrnet_x4plus.yml: datasets.train.use_rot changed to True: the delivery follows |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>❌ FAIL · <code>requirement:scale</code></summary>

1. **Requirement:** `4` — from `options/train_realesrnet_x4plus.yml: scale`
2. **What DDC ran and the rule it applied:** Height of the delivered ground truth divided by the height of the delivered input must equal the declared scale.
3. **What DDC observed:** `1.0`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. scale: declared 4 (options/train_realesrnet_x4plus.yml: scale); target [400, 400], input [400, 400]
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 4,
  "observed": 1.0,
  "source": "options/train_realesrnet_x4plus.yml: scale"
}
```

</details>

<details><summary>❌ FAIL · <code>requirement:patch</code></summary>

1. **Requirement:** `256` — from `options/train_realesrnet_x4plus.yml: gt_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [400, 400]}, {"stored": [480, 854], "delivered": [400, 400]}, {"stored": [480, 640], "delivered": [400, 400]}, {"stored": [480, 480], "delivered": [400, 400]}, {"stored": [640, 480], "delivered": [400, 400]}, {"stored": [854, 480], "delivered": [400, 400]}]`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. patch: declared 256 (options/train_realesrnet_x4plus.yml: gt_size); stored stream fixture delivered [400, 400]; stored [480, 854] delivered [400, 400]; stored [480, 640] delivered [400, 400]; stored [480, 480] delivered [400, 400]; stored [640, 480] delivered [400, 400]; stored [854, 480] delivered [400, 400]
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 256,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        400,
        400
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        400,
        400
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        400,
        400
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        400,
        400
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        400,
        400
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        400,
        400
      ]
    }
  ],
  "source": "options/train_realesrnet_x4plus.yml: gt_size"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:rotation</code></summary>

1. **Requirement:** `none` — from `options/train_realesrnet_x4plus.yml: datasets.train.use_rot`
2. **What DDC ran and the rule it applied:** Content fixtures: how many arrive turned. 'none' requires none, 'present' at least one, 'allowed' accepts either.
3. **What DDC observed:** `0 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. rotation: declared 'none' (options/train_realesrnet_x4plus.yml: datasets.train.use_rot); 0 of 5 probes rotated
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": "none",
  "observed": "0 of 5 probes rotated",
  "source": "options/train_realesrnet_x4plus.yml: datasets.train.use_rot"
}
```

</details>

<details><summary>❌ FAIL · <code>follows:scale</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `1.0`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. options/train_realesrnet_x4plus.yml: scale changed to 2: the delivery does not follow (observed 1.0)
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "requirement": "scale",
  "setting": "options/train_realesrnet_x4plus.yml: scale",
  "from": 4,
  "to": 2,
  "expected": 2,
  "observed": 1.0,
  "status": "FAIL",
  "error": null
}
```

</details>

<details><summary>❌ FAIL · <code>follows:patch</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [400, 400]}, {"stored": [480, 854], "delivered": [400, 400]}, {"stored": [480, 640], "delivered": [400, 400]}, {"stored": [480, 480], "delivered": [400, 400]}, {"stored": [640, 480], "delivered": [400, 400]}, {"stored": [854, 480], "delivered": [400, 400]}]`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. options/train_realesrnet_x4plus.yml: gt_size changed to 128: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [400, 400]}, {'stored': [480, 854], 'delivered': [400, 400]}, {'stored': [480, 640], 'delivered': [400, 400]}, {'stored': [480, 480], 'delivered': [400, 400]}, {'stored': [640, 480], 'delivered': [400, 400]}, {'stored': [854, 480], 'delivered': [400, 400]}])
5. **Raw evidence** (in the JSON, `gates[4].evidence`):

```json
{
  "requirement": "patch",
  "setting": "options/train_realesrnet_x4plus.yml: gt_size",
  "from": 256,
  "to": 128,
  "expected": 128,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        400,
        400
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        400,
        400
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        400,
        400
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        400,
        400
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        400,
        400
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        400,
        400
      ]
    }
  ],
  "status": "FAIL",
  "error": null
}
```

</details>

<details><summary>✅ PASS · <code>follows:rotation</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `3 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/train_realesrnet_x4plus.yml: datasets.train.use_rot changed to True: the delivery follows
5. **Raw evidence** (in the JSON, `gates[5].evidence`):

```json
{
  "requirement": "rotation",
  "setting": "options/train_realesrnet_x4plus.yml: datasets.train.use_rot",
  "from": "none",
  "to": true,
  "expected": "present",
  "observed": "3 of 5 probes rotated",
  "status": "PASS",
  "error": null
}
```

</details>

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **1** (single images) |
| Same frames every time? | does not apply: the loader delivers single images |
| Size of one frame | input 400 × 400; ground truth 400 × 400 |
| Values (from a pure black and a pure white) | input from 0 to 1; ground truth from 0 to 1: the 0–1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **made from the ground truth** while training |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | no picture arrived turned |
| Operations | 11 functions recorded; their order: **fixed** |
| True/false settings switched | 2; 1 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 400 × 400 × 3 | 1 | 0 to 1 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 400 × 400 × 3 | 1 | 0 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

1 frame(s) per item; single image: there is no window to move.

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [400, 400] | 1.0069 | 1.0 | no |
| [480, 640] | [400, 400] | 1.0069 | 1.0 | no |
| [480, 480] | [400, 400] | 1.0069 | 1.0 | no |
| [640, 480] | [400, 400] | 1.0072 | 1.0 | no |
| [854, 480] | [400, 400] | 1.0069 | 1.0 | no |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 1 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 11 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `basicsr.data.degradations.circular_lowpass_kernel` | 1.167 | 11 |
| `basicsr.data.degradations.random_mixed_kernels` | 1.75 | 12 |
| `basicsr.data.transforms.augment` | 1.0 | 12 |
| `basicsr.imfrombytes` | 1.0 | 12 |
| `basicsr.img2tensor` | 1.0 | 12 |
| `basicsr.utils.file_client.get` | 1.0 | 12 |
| `numpy.pad` | 2.0 | 12 |
| `numpy.random.mtrand.RandomState.uniform` | 4.167 | 12 |
| `random.choice` | 2.917 | 12 |
| `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__getitem__` | 1.0 | 12 |
| `realesrgan/data/realesrgan_dataset.py:RealESRGANDataset.__len__` | 1.0 | 12 |

</details>

### True/false settings switched (wizard)

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. Before switching anything it checked that the loader delivers exactly the same thing twice with the same seed, so a change below is caused by the switch.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/train_realesrnet_x4plus.yml: datasets.train.use_hflip` | True → False | changes the delivery | the operations that ran change; the delivered images change |
| `options/train_realesrnet_x4plus.yml: datasets.train.use_shuffle` | — | not switched |  |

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
| platform | Linux-7.0.0-38-generic-x86_64-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.1.2 |
| torchvision | 0.16.2 |
| opencv-python | 4.10.0.84 |
| albumentations | 2.0.8 |
| scipy | 1.14.1 |
| Pillow | 9.5.0 |
| scikit-image | 0.24.0 |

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

# DDC report: RealESRGANDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T15:40:47.180195+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.0 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 6 checks: 4 FAIL, 2 PASS.

Failed: `requirement:scale`, `requirement:patch`, `follows:scale`, `follows:patch`  
## Can these checks be trusted?

How DDC itself is validated, and what was run with this report.

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with, from the name of the data folder; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git 471d4cf1522d)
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

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 400 × 400 × 3 | 1 | [0.0, 1.0] | 3 | False |
| ground truth (`gt`) | 400 × 400 × 3 | 1 | [0.0, 1.0] | 3 | False |

### Frame window

1 frame(s) per item; single image: there is no window to move.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [400, 400] | 1.0069 | 1.0 | 0.0068 |  |
| [480, 640] | [400, 400] | 1.0069 | 1.0 | 0.0068 |  |
| [480, 480] | [400, 400] | 1.0069 | 1.0 | 0.0068 |  |
| [640, 480] | [400, 400] | 1.0072 | 1.0 | 0.0071 |  |
| [854, 480] | [400, 400] | 1.0069 | 1.0 | 0.0068 |  |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

each of 1 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>11 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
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

{"delivery repeats under the fixed seed": true}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/train_realesrnet_x4plus.yml: datasets.train.use_hflip` | True → False | changes the delivery | delivered values: 7bd1057e83bebf3a → ee8c6579f476ba14 |
| `options/train_realesrnet_x4plus.yml: datasets.train.use_shuffle` | None → None | not switched |  |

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

# DDC report: DatasetBlindSR

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T14:45:14.800262+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.0 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 4 checks: 1 FAIL, 2 PASS, 1 SKIP.

Failed: `requirement:patch`  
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
| ✅ PASS | `requirement:scale` | 4 | 4.0 | options/train_bsrgan_x4_psnr.json: scale | scale: declared 4 (options/train_bsrgan_x4_psnr.json: scale); target [288, 288], input [72, 72] |
| ❌ FAIL | `requirement:patch` | 320 | [{"stored": "stream fixture", "delivered": [288, 288]}, {"stored": [480, 854], … | options/train_bsrgan_x4_psnr.json: datasets.train.H_size | patch: declared 320 (options/train_bsrgan_x4_psnr.json: datasets.train.H_size); stored stream fixture delivered [288, 288]; stored [480, 854] delivered [288, 288]; stored [480, 640] delivered [288, 288]; stored [480, 480] delivered [288, 288]; stored [640, 48… |
| ✅ PASS | `follows:scale` |  | 2.0 |  | options/train_bsrgan_x4_psnr.json: scale changed to 2: the delivery follows |
| ⏭️ SKIP | `follows:patch` |  |  |  | options/train_bsrgan_x4_psnr.json: datasets.train.H_size changed to 240: the run failed: ValueError: img size (240X240) is too small! |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:scale</code></summary>

1. **Requirement:** `4` — from `options/train_bsrgan_x4_psnr.json: scale`
2. **What DDC ran and the rule it applied:** Height of the delivered ground truth divided by the height of the delivered input must equal the declared scale.
3. **What DDC observed:** `4.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 4 (options/train_bsrgan_x4_psnr.json: scale); target [288, 288], input [72, 72]
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 4,
  "observed": 4.0,
  "source": "options/train_bsrgan_x4_psnr.json: scale"
}
```

</details>

<details><summary>❌ FAIL · <code>requirement:patch</code></summary>

1. **Requirement:** `320` — from `options/train_bsrgan_x4_psnr.json: datasets.train.H_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [288, 288]}, {"stored": [480, 854], "delivered": [288, 288]}, {"stored": [480, 640], "delivered": [288, 288]}, {"stored": [480, 480], "delivered": [288, 288]}, {"stored": [640, 480], "delivered": [288, 288]}, {"stored": [854, 480], "delivered": [288, 288]}]`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. patch: declared 320 (options/train_bsrgan_x4_psnr.json: datasets.train.H_size); stored stream fixture delivered [288, 288]; stored [480, 854] delivered [288, 288]; stored [480, 640] delivered [288, 288]; stored [480, 480] delivered [288, 288]; stored [640, 480] delivered [288, 288]; stored [854, 480] delivered [288, 288]
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 320,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        288,
        288
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        288,
        288
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        288,
        288
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        288,
        288
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        288,
        288
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        288,
        288
      ]
    }
  ],
  "source": "options/train_bsrgan_x4_psnr.json: datasets.train.H_size"
}
```

</details>

<details><summary>✅ PASS · <code>follows:scale</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `2.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/train_bsrgan_x4_psnr.json: scale changed to 2: the delivery follows
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "requirement": "scale",
  "setting": "options/train_bsrgan_x4_psnr.json: scale",
  "from": 4,
  "to": 2,
  "expected": 2,
  "observed": 2.0,
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>⏭️ SKIP · <code>follows:patch</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⏭️ SKIP — a requirement was declared, but DDC could not obtain the observation it needs. options/train_bsrgan_x4_psnr.json: datasets.train.H_size changed to 240: the run failed: ValueError: img size (240X240) is too small!
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "requirement": "patch",
  "setting": "options/train_bsrgan_x4_psnr.json: datasets.train.H_size",
  "from": 320,
  "to": 240,
  "expected": 240,
  "observed": null,
  "status": "SKIP",
  "error": "ValueError: img size (240X240) is too small!"
}
```

</details>

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 72 × 72 × 3 | 1 | [0.137, 0.871] | 3 | False |
| ground truth (`gt`) | 288 × 288 × 3 | 1 | [0.0, 1.0] | 3 | False |

### Frame window

the delivered frames carry no recoverable index.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [288, 288] | 1.0 | 0.9939 | 0.0061 |  |
| [480, 640] | [288, 288] | 1.0 | 0.9985 | 0.0015 | 90.0 |
| [480, 480] | [288, 288] | 1.0 | 0.9939 | 0.0061 |  |
| [640, 480] | [288, 288] | 1.0 | 0.9985 | 0.0015 | 90.0 |
| [854, 480] | [288, 288] | 1.0 | 0.9985 | 0.0015 | 90.0 |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

the calls made by 1 of 11 functions ran in different orders: utils/utils_blindsr.py:degradation_bsrgan (recorded: every call of the project's code).

Order: **random**.

Functions whose calls changed order between draws: `{"utils/utils_blindsr.py:degradation_bsrgan": {"pairs": 5, "example": ["numpy.expand_dims", "utils/utils_blindsr.py:add_Gaussian_noise"], "calls": ["random.sample", "utils/utils_blindsr.py:add_Gaussian_noise", "random.uniform", "utils/utils_blindsr.py:fspecial", "utils/utils_blindsr.py:shift_pixel", "numpy.ndarray.sum", "numpy.expand_dims", "random.choice", "utils/utils_blindsr.py:random_crop"]}}`

<details><summary>55 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `data/dataset_blindsr.py:DatasetBlindSR.__getitem__` | 1.0 | 12 |
| `data/dataset_blindsr.py:DatasetBlindSR.__len__` | 1.0 | 12 |
| `numpy.allclose` | 0.167 | 2 |
| `numpy.arange` | 2.667 | 10 |
| `numpy.array` | 4.667 | 10 |
| `numpy.ascontiguousarray` | 2.0 | 12 |
| `numpy.clip` | 3.583 | 12 |
| `numpy.core.multiarray.dot` | 4.167 | 11 |
| `numpy.diag` | 0.167 | 2 |
| `numpy.expand_dims` | 2.25 | 12 |
| `numpy.flipud` | 0.333 | 4 |
| `numpy.linalg.linalg.inv` | 1.167 | 10 |
| `numpy.linalg.linalg.svd` | 0.167 | 2 |
| `numpy.meshgrid` | 1.083 | 10 |
| `numpy.ndarray.astype` | 1.0 | 12 |
| `numpy.ndarray.clip` | 1.917 | 12 |
| `numpy.ndarray.copy` | 2.0 | 12 |
| `numpy.ndarray.max` | 1.083 | 10 |
| `numpy.ndarray.round` | 1.917 | 12 |
| `numpy.ndarray.sum` | 1.333 | 10 |
| `numpy.prod` | 1.0 | 12 |
| `numpy.random.mtrand.RandomState.multivariate_normal` | 0.167 | 2 |
| `numpy.random.mtrand.RandomState.normal` | 0.833 | 10 |
| `numpy.random.mtrand.RandomState.rand` | 1.417 | 12 |
| `numpy.random.mtrand.RandomState.randint` | 1.0 | 12 |
| `numpy.rot90` | 0.667 | 8 |
| `numpy.sum` | 1.167 | 10 |
| `numpy.tile` | 1.0 | 12 |
| `numpy.transpose` | 0.167 | 2 |
| `numpy.zeros` | 1.167 | 10 |
| `posixpath.basename` | 1.0 | 12 |
| `posixpath.splitext` | 1.0 | 12 |
| `random.choice` | 1.833 | 12 |
| `random.randint` | 9.917 | 12 |
| `random.Random.random` | 10.333 | 12 |
| `random.sample` | 1.0 | 12 |
| `random.uniform` | 1.0 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |
| `torch.Tensor.permute` | 2.0 | 12 |
| `utils/utils_blindsr.py:add_blur` | 2.0 | 12 |
| `utils/utils_blindsr.py:add_Gaussian_noise` | 1.0 | 12 |
| `utils/utils_blindsr.py:add_JPEG_noise` | 1.917 | 12 |
| `utils/utils_blindsr.py:anisotropic_Gaussian` | 1.167 | 10 |
| `utils/utils_blindsr.py:degradation_bsrgan` | 1.0 | 12 |
| `utils/utils_blindsr.py:fspecial` | 1.083 | 10 |
| `utils/utils_blindsr.py:fspecial_gaussian` | 1.083 | 10 |
| `utils/utils_blindsr.py:gm_blur_kernel` | 1.167 | 10 |
| `utils/utils_blindsr.py:random_crop` | 1.0 | 12 |
| `utils/utils_blindsr.py:shift_pixel` | 0.25 | 3 |
| `utils/utils_image.py:augment_img` | 1.0 | 12 |
| `utils/utils_image.py:imread_uint` | 1.0 | 12 |
| `utils/utils_image.py:single2tensor3` | 2.0 | 12 |
| `utils/utils_image.py:single2uint` | 1.917 | 12 |
| `utils/utils_image.py:uint2single` | 2.917 | 12 |

</details>

### True/false settings switched (wizard)

{"delivery repeats under the fixed seed": true}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/train_bsrgan_x4_psnr.json: datasets.train.use_sharp` | False → True | changes nothing in the delivery |  |
| `options/train_bsrgan_x4_psnr.json: datasets.train.dataloader_shuffle` | None → None | not switched |  |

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
| scipy | 1.13.1 |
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

# DDC report: BasicFramesDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T14:58:49.002896+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.0 |

## Result: ✅ PASS

Every declared requirement was met. 4 checks: 4 PASS.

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
| ✅ PASS | `requirement:scale` | 4 | 4.0 | configs/basicvsr/basicvsr_2xb4_reds4.py: scale | scale: declared 4 (configs/basicvsr/basicvsr_2xb4_reds4.py: scale); target [256, 256], input [64, 64] |
| ✅ PASS | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], … | configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size | patch: declared 256 (configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size); all 6 stored sizes delivered as [256, 256] |
| ✅ PASS | `follows:scale` |  | 2.0 |  | configs/basicvsr/basicvsr_2xb4_reds4.py: scale changed to 2: the delivery follows |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], … |  | configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size changed to 128: the delivery follows |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:scale</code></summary>

1. **Requirement:** `4` — from `configs/basicvsr/basicvsr_2xb4_reds4.py: scale`
2. **What DDC ran and the rule it applied:** Height of the delivered ground truth divided by the height of the delivered input must equal the declared scale.
3. **What DDC observed:** `4.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 4 (configs/basicvsr/basicvsr_2xb4_reds4.py: scale); target [256, 256], input [64, 64]
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 4,
  "observed": 4.0,
  "source": "configs/basicvsr/basicvsr_2xb4_reds4.py: scale"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:patch</code></summary>

1. **Requirement:** `256` — from `configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 256]}, {"stored": [480, 640], "delivered": [256, 256]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [256, 256]}, {"stored": [854, 480], "delivered": [256, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared 256 (configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size); all 6 stored sizes delivered as [256, 256]
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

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

<details><summary>✅ PASS · <code>follows:scale</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `2.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/basicvsr/basicvsr_2xb4_reds4.py: scale changed to 2: the delivery follows
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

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

<details><summary>✅ PASS · <code>follows:patch</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size changed to 128: the delivery follows
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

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

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 64 × 64 × 3 | 15 | [151.0, 255.0] | 3 | False |
| ground truth (`gt`) | 256 × 256 × 3 | 15 | [0.0, 255.0] | 3 | False |

### Frame window

15 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**reads a pre-rendered input**: the stored checkerboard was delivered in all 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 2 of 5 probes arrive rotated (by 90, 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |
| [480, 640] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |
| [480, 480] | [256, 256] | 1.0107 | 0.9863 | 0.0241 |  |
| [640, 480] | [256, 256] | 1.0113 | 0.9869 | 0.0241 |  |
| [854, 480] | [256, 256] | 1.0113 | 0.9863 | 0.0248 |  |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

each of 8 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>39 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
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

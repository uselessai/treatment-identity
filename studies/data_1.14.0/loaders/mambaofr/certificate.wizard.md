# DDC report: Film_dataset_1

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration and of /home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/mambaofr.yml |
| created_utc | 2026-11-03T15:36:56.997735+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.0 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 9 checks: 2 FAIL, 7 PASS.

Failed: `requirement:window`, `requirement:operator_order`  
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
| ✅ PASS | `requirement:frames` | 7 | 7 | configs/RNN_Swin_4.yaml: datasets.train.num_frame | frames: declared 7 (configs/RNN_Swin_4.yaml: datasets.train.num_frame); 7 frame(s) per item |
| ✅ PASS | `requirement:scale` | 1 | 1.0 | configs/RNN_Swin_4.yaml: datasets.train.scale | scale: declared 1 (configs/RNN_Swin_4.yaml: datasets.train.scale); target [256, 256], input [256, 256] |
| ✅ PASS | `requirement:rotation` | allowed | 4 of 5 probes rotated | configs/RNN_Swin_4.yaml: datasets.train.use_rot | rotation: declared 'allowed' (configs/RNN_Swin_4.yaml: datasets.train.use_rot); 4 of 5 probes rotated |
| ✅ PASS | `requirement:patch` | [256, 256] | [{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], … | configs/RNN_Swin_4.yaml: datasets.train.gt_size | patch: declared [256, 256] (configs/RNN_Swin_4.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256] |
| ❌ FAIL | `requirement:window` | moves | fixed | /home/DATA/laura/02ImproveData/github/treatment-identity/studies/wiza… | window: declared 'moves' (/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/mambaofr.yml); 7 frame(s) per item; the same window in all 8 draws |
| ❌ FAIL | `requirement:operator_order` | random | fixed | /home/DATA/laura/02ImproveData/github/treatment-identity/studies/wiza… | operator_order: declared 'random' (/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/mambaofr.yml); each of 28 functions made its calls in the same order in every draw |
| ✅ PASS | `follows:frames` |  | 3 |  | configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows |
| ✅ PASS | `follows:rotation` |  | 0 of 5 probes rotated |  | configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], … |  | configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:frames</code></summary>

1. **Requirement:** `7` — from `configs/RNN_Swin_4.yaml: datasets.train.num_frame`
2. **What DDC ran and the rule it applied:** Frame-window fixture (a clip whose frame i has every pixel at value i), 8 draws: the number of frames in each delivered item must equal the declared number.
3. **What DDC observed:** `7`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 7 (configs/RNN_Swin_4.yaml: datasets.train.num_frame); 7 frame(s) per item
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 7,
  "observed": 7,
  "source": "configs/RNN_Swin_4.yaml: datasets.train.num_frame"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:scale</code></summary>

1. **Requirement:** `1` — from `configs/RNN_Swin_4.yaml: datasets.train.scale`
2. **What DDC ran and the rule it applied:** Height of the delivered ground truth divided by the height of the delivered input must equal the declared scale.
3. **What DDC observed:** `1.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 1 (configs/RNN_Swin_4.yaml: datasets.train.scale); target [256, 256], input [256, 256]
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 1,
  "observed": 1.0,
  "source": "configs/RNN_Swin_4.yaml: datasets.train.scale"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:rotation</code></summary>

1. **Requirement:** `allowed` — from `configs/RNN_Swin_4.yaml: datasets.train.use_rot`
2. **What DDC ran and the rule it applied:** Content fixtures: how many arrive turned. 'none' requires none, 'present' at least one, 'allowed' accepts either.
3. **What DDC observed:** `4 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. rotation: declared 'allowed' (configs/RNN_Swin_4.yaml: datasets.train.use_rot); 4 of 5 probes rotated
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": "allowed",
  "observed": "4 of 5 probes rotated",
  "source": "configs/RNN_Swin_4.yaml: datasets.train.use_rot"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:patch</code></summary>

1. **Requirement:** `[256, 256]` — from `configs/RNN_Swin_4.yaml: datasets.train.gt_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 256]}, {"stored": [480, 640], "delivered": [256, 256]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [256, 256]}, {"stored": [854, 480], "delivered": [256, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared [256, 256] (configs/RNN_Swin_4.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "declared": [
    256,
    256
  ],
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
  "source": "configs/RNN_Swin_4.yaml: datasets.train.gt_size"
}
```

</details>

<details><summary>❌ FAIL · <code>requirement:window</code></summary>

1. **Requirement:** `moves` — from `/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/mambaofr.yml`
2. **What DDC ran and the rule it applied:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: 'moves' if more than one distinct window appears, 'fixed' if one. N/A for single images.
3. **What DDC observed:** `fixed`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. window: declared 'moves' (/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/mambaofr.yml); 7 frame(s) per item; the same window in all 8 draws
5. **Raw evidence** (in the JSON, `gates[4].evidence`):

```json
{
  "declared": "moves",
  "observed": "fixed",
  "source": "/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/mambaofr.yml"
}
```

</details>

<details><summary>❌ FAIL · <code>requirement:operator_order</code></summary>

1. **Requirement:** `random` — from `/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/mambaofr.yml`
2. **What DDC ran and the rule it applied:** 12 draws while every call is recorded: 'fixed' if each function made its calls in the same order in every draw, 'random' otherwise.
3. **What DDC observed:** `fixed`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. operator_order: declared 'random' (/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/mambaofr.yml); each of 28 functions made its calls in the same order in every draw
5. **Raw evidence** (in the JSON, `gates[5].evidence`):

```json
{
  "declared": "random",
  "observed": "fixed",
  "source": "/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/mambaofr.yml"
}
```

</details>

<details><summary>✅ PASS · <code>follows:frames</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `3`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows
5. **Raw evidence** (in the JSON, `gates[6].evidence`):

```json
{
  "requirement": "frames",
  "setting": "configs/RNN_Swin_4.yaml: datasets.train.num_frame",
  "from": 7,
  "to": 3,
  "expected": 3,
  "observed": 3,
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>✅ PASS · <code>follows:rotation</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `0 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows
5. **Raw evidence** (in the JSON, `gates[7].evidence`):

```json
{
  "requirement": "rotation",
  "setting": "configs/RNN_Swin_4.yaml: datasets.train.use_rot",
  "from": "allowed",
  "to": false,
  "expected": "none",
  "observed": "0 of 5 probes rotated",
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>✅ PASS · <code>follows:patch</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows
5. **Raw evidence** (in the JSON, `gates[8].evidence`):

```json
{
  "requirement": "patch",
  "setting": "configs/RNN_Swin_4.yaml: datasets.train.gt_size",
  "from": [
    256,
    256
  ],
  "to": [
    128,
    128
  ],
  "expected": [
    128,
    128
  ],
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
| input (`lq`) | 256 × 256 × 3 | 7 | [-0.49, 0.341] | 3 | True |
| ground truth (`gt`) | 256 × 256 × 3 | 7 | [-1.0, 1.0] | 3 | True |

### Frame window

7 frame(s) per item; the same window in all 8 draws.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 4 of 5 probes arrive rotated (by 90, 90, 90, 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |
| [480, 640] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |
| [480, 480] | [256, 256] | 1.0106 | 0.9864 | 0.0239 |  |
| [640, 480] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |
| [854, 480] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

each of 28 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>91 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `albumentations.core.transforms_interface.__call__` | 1.0 | 12 |
| `albumentations.core.validation.custom_init` | 1.0 | 12 |
| `math.cos` | 0.643 | 10 |
| `math.radians` | 0.643 | 10 |
| `math.sin` | 0.643 | 10 |
| `numpy.arange` | 1.0 | 6 |
| `numpy.array` | 10.143 | 12 |
| `numpy.clip` | 10.0 | 12 |
| `numpy.core.multiarray.dot` | 1.5 | 6 |
| `numpy.core.multiarray.where` | 0.667 | 12 |
| `numpy.dstack` | 1.0 | 12 |
| `numpy.expand_dims` | 1.0 | 12 |
| `numpy.hstack` | 0.143 | 2 |
| `numpy.linalg.linalg.inv` | 0.5 | 6 |
| `numpy.mean` | 0.667 | 12 |
| `numpy.meshgrid` | 0.5 | 6 |
| `numpy.nan_to_num` | 1.0 | 12 |
| `numpy.ndarray.astype` | 14.083 | 12 |
| `numpy.ndarray.max` | 0.5 | 6 |
| `numpy.ndarray.sum` | 0.5 | 6 |
| `numpy.ndarray.transpose` | 3.0 | 12 |
| `numpy.random.mtrand.RandomState.normal` | 1.0 | 12 |
| `numpy.random.mtrand.RandomState.permutation` | 0.143 | 12 |
| `numpy.random.mtrand.RandomState.rand` | 0.143 | 12 |
| `numpy.repeat` | 1.0 | 12 |
| `numpy.reshape` | 1.0 | 12 |
| `numpy.seterr` | 1.0 | 12 |
| `numpy.sum` | 1.143 | 11 |
| `numpy.zeros` | 0.5 | 6 |
| `os.walk` | 0.167 | 12 |
| `PIL.Image.convert` | 9.857 | 12 |
| `PIL.Image.crop` | 1.31 | 12 |
| `PIL.Image.filter` | 0.286 | 9 |
| `PIL.Image.fromarray` | 6.143 | 12 |
| `PIL.Image.open` | 1.857 | 12 |
| `PIL.Image.resize` | 2.857 | 12 |
| `PIL.Image.rotate` | 0.643 | 10 |
| `PIL.Image.save` | 1.0 | 12 |
| `PIL.Image.size` | 4.31 | 12 |
| `PIL.ImageEnhance.enhance` | 0.464 | 10 |
| `posix.listdir` | 0.155 | 12 |
| `posixpath.basename` | 0.143 | 12 |
| `posixpath.dirname` | 0.619 | 12 |
| `posixpath.join` | 1.238 | 12 |
| `random.choice` | 1.155 | 12 |
| `random.randint` | 5.583 | 12 |
| `random.Random.random` | 3.0 | 12 |
| `random.sample` | 3.524 | 12 |
| `random.uniform` | 5.226 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.stack` | 0.286 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:_compose_alpha` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:addition` | 0.357 | 10 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:multiply` | 0.286 | 9 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:subtract` | 0.357 | 11 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:center_crop` | 0.643 | 10 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:moving_line_texture_generator` | 0.167 | 2 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:rotatedRectWithMaxArea` | 0.643 | 10 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:texture_generator` | 0.833 | 10 |
| `VP_code/data/Data_Degradation/util.py:<listcomp>` | 0.143 | 12 |
| `VP_code/data/Data_Degradation/util.py:add_blur_fixed` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:add_sharpening` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:anisotropic_Gaussian` | 0.5 | 6 |
| `VP_code/data/Data_Degradation/util.py:color_jitter` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:degradation_v3` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:degradation_video_list_4` | 0.143 | 12 |
| `VP_code/data/Data_Degradation/util.py:downsampling_artifact_v3_fixed` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:fspecial` | 0.5 | 6 |
| `VP_code/data/Data_Degradation/util.py:fspecial_gaussian` | 0.5 | 6 |
| `VP_code/data/Data_Degradation/util.py:gaussian_noise_artifact_v2` | 0.571 | 12 |
| `VP_code/data/Data_Degradation/util.py:getfilelist` | 0.143 | 12 |
| `VP_code/data/Data_Degradation/util.py:getfilelist_001` | 0.024 | 2 |
| `VP_code/data/Data_Degradation/util.py:gm_blur_kernel` | 0.5 | 6 |
| `VP_code/data/Data_Degradation/util.py:jpeg_artifact_v2` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:moving_line_texture_blending` | 0.167 | 2 |
| `VP_code/data/Data_Degradation/util.py:np_to_pil` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:pil_to_np` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:random_scaling` | 2.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:speckle_noise_artifact_v2` | 0.429 | 12 |
| `VP_code/data/Data_Degradation/util.py:texture_blending` | 0.833 | 10 |
| `VP_code/data/Data_Degradation/util.py:transfer_1` | 2.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:transfer_2` | 3.0 | 12 |
| `VP_code/data/dataset.py:Film_dataset_1.__getitem__` | 0.155 | 12 |
| `VP_code/data/dataset.py:Film_dataset_1.__len__` | 0.155 | 12 |
| `VP_code/utils/data_util.py:<listcomp>` | 0.571 | 12 |
| `VP_code/utils/data_util.py:_augment` | 2.0 | 12 |
| `VP_code/utils/data_util.py:_totensor` | 2.0 | 12 |
| `VP_code/utils/data_util.py:augment` | 0.143 | 12 |
| `VP_code/utils/data_util.py:img2tensor` | 0.143 | 12 |
| `VP_code/utils/data_util.py:paired_random_crop` | 0.155 | 12 |

</details>

### True/false settings switched (wizard)

{"delivery repeats under the fixed seed": false}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `configs/RNN_Swin_4.yaml: datasets.train.is_train` | True → False | changes the delivery | frames: 7 → 100; target shape: [256, 256, 3] → [368, 368, 3]; input shape: [256, 256, 3] → [368, 368, 3]; content: crop → rescale; rotated probes: 4 → 0 |
| `configs/RNN_Swin_4.yaml: datasets.train.random_reverse` | False → True | changes the delivery | rotated probes: 4 → 0 |
| `configs/RNN_Swin_4.yaml: datasets.train.use_flip` | True → False | changes the delivery | rotated probes: 4 → 2 |
| `configs/RNN_Swin_4.yaml: datasets.train.use_shuffle` | None → None | not switched |  |
| `configs/RNN_Swin_4.yaml: datasets.train.normalizing` | True → False | changes nothing the profile measures |  |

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

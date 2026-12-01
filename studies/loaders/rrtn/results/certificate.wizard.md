# DDC report: Film_dataset_1

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](../README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration and of /home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/rrtn.yml |
| created_utc | 2026-11-03T15:28:19.601202+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.1 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 9 checks: 1 FAIL, 8 PASS.

Failed: `requirement:operator_order`  
## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1

## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ✅ PASS | `requirement:frames` | 7 | 7 | configs/rrtn.yaml: datasets.train.num_frame | frames: declared 7 (configs/rrtn.yaml: datasets.train.num_frame); 7 frame(s) per item |
| ✅ PASS | `requirement:scale` | 1 | 1.0 | configs/rrtn.yaml: datasets.train.scale | scale: declared 1 (configs/rrtn.yaml: datasets.train.scale); target [128, 128], input [128, 128] |
| ✅ PASS | `requirement:rotation` | allowed | 2 of 5 probes rotated | configs/rrtn.yaml: datasets.train.use_rot | rotation: declared 'allowed' (configs/rrtn.yaml: datasets.train.use_rot); 2 of 5 probes rotated |
| ✅ PASS | `requirement:patch` | [128, 128] | [{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], … | configs/rrtn.yaml: datasets.train.gt_size | patch: declared [128, 128] (configs/rrtn.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [128, 128] |
| ✅ PASS | `requirement:window` | moves | moves | /home/DATA/laura/02ImproveData/github/treatment-identity/studies/wiza… | window: declared 'moves' (/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/rrtn.yml); 7 frame(s) per item; 7 distinct windows over 8 draws |
| ❌ FAIL | `requirement:operator_order` | random | fixed | /home/DATA/laura/02ImproveData/github/treatment-identity/studies/wiza… | operator_order: declared 'random' (/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/rrtn.yml); each of 28 functions made its calls in the same order in every draw |
| ✅ PASS | `follows:frames` |  | 3 |  | configs/rrtn.yaml: datasets.train.num_frame changed to 3: the delivery follows |
| ✅ PASS | `follows:rotation` |  | 0 of 5 probes rotated |  | configs/rrtn.yaml: datasets.train.use_rot changed to False: the delivery follows |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [64, 64]}, {"stored": [480, 854], "d… |  | configs/rrtn.yaml: datasets.train.gt_size changed to [64, 64]: the delivery follows |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:frames</code></summary>

1. **Requirement:** `7` — from `configs/rrtn.yaml: datasets.train.num_frame`
2. **What DDC ran and the rule it applied:** Frame-window fixture (a clip whose frame i has every pixel at value i), 8 draws: the number of frames in each delivered item must equal the declared number.
3. **What DDC observed:** `7`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 7 (configs/rrtn.yaml: datasets.train.num_frame); 7 frame(s) per item
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 7,
  "observed": 7,
  "source": "configs/rrtn.yaml: datasets.train.num_frame"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:scale</code></summary>

1. **Requirement:** `1` — from `configs/rrtn.yaml: datasets.train.scale`
2. **What DDC ran and the rule it applied:** Height of the delivered ground truth divided by the height of the delivered input must equal the declared scale.
3. **What DDC observed:** `1.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 1 (configs/rrtn.yaml: datasets.train.scale); target [128, 128], input [128, 128]
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 1,
  "observed": 1.0,
  "source": "configs/rrtn.yaml: datasets.train.scale"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:rotation</code></summary>

1. **Requirement:** `allowed` — from `configs/rrtn.yaml: datasets.train.use_rot`
2. **What DDC ran and the rule it applied:** Content fixtures: how many arrive turned. 'none' requires none, 'present' at least one, 'allowed' accepts either.
3. **What DDC observed:** `2 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. rotation: declared 'allowed' (configs/rrtn.yaml: datasets.train.use_rot); 2 of 5 probes rotated
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": "allowed",
  "observed": "2 of 5 probes rotated",
  "source": "configs/rrtn.yaml: datasets.train.use_rot"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:patch</code></summary>

1. **Requirement:** `[128, 128]` — from `configs/rrtn.yaml: datasets.train.gt_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared [128, 128] (configs/rrtn.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [128, 128]
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "declared": [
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
  "source": "configs/rrtn.yaml: datasets.train.gt_size"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:window</code></summary>

1. **Requirement:** `moves` — from `/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/rrtn.yml`
2. **What DDC ran and the rule it applied:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: 'moves' if more than one distinct window appears, 'fixed' if one. N/A for single images.
3. **What DDC observed:** `moves`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. window: declared 'moves' (/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/rrtn.yml); 7 frame(s) per item; 7 distinct windows over 8 draws
5. **Raw evidence** (in the JSON, `gates[4].evidence`):

```json
{
  "declared": "moves",
  "observed": "moves",
  "source": "/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/rrtn.yml"
}
```

</details>

<details><summary>❌ FAIL · <code>requirement:operator_order</code></summary>

1. **Requirement:** `random` — from `/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/rrtn.yml`
2. **What DDC ran and the rule it applied:** 12 draws while every call is recorded: 'fixed' if each function made its calls in the same order in every draw, 'random' otherwise.
3. **What DDC observed:** `fixed`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. operator_order: declared 'random' (/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/rrtn.yml); each of 28 functions made its calls in the same order in every draw
5. **Raw evidence** (in the JSON, `gates[5].evidence`):

```json
{
  "declared": "random",
  "observed": "fixed",
  "source": "/home/DATA/laura/02ImproveData/github/treatment-identity/studies/wizard/contracts/rrtn.yml"
}
```

</details>

<details><summary>✅ PASS · <code>follows:frames</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `3`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/rrtn.yaml: datasets.train.num_frame changed to 3: the delivery follows
5. **Raw evidence** (in the JSON, `gates[6].evidence`):

```json
{
  "requirement": "frames",
  "setting": "configs/rrtn.yaml: datasets.train.num_frame",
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
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/rrtn.yaml: datasets.train.use_rot changed to False: the delivery follows
5. **Raw evidence** (in the JSON, `gates[7].evidence`):

```json
{
  "requirement": "rotation",
  "setting": "configs/rrtn.yaml: datasets.train.use_rot",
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
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [64, 64]}, {"stored": [480, 854], "delivered": [64, 64]}, {"stored": [480, 640], "delivered": [64, 64]}, {"stored": [480, 480], "delivered": [64, 64]}, {"stored": [640, 480], "delivered": [64, 64]}, {"stored": [854, 480], "delivered": [64, 64]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/rrtn.yaml: datasets.train.gt_size changed to [64, 64]: the delivery follows
5. **Raw evidence** (in the JSON, `gates[8].evidence`):

```json
{
  "requirement": "patch",
  "setting": "configs/rrtn.yaml: datasets.train.gt_size",
  "from": [
    128,
    128
  ],
  "to": [
    64,
    64
  ],
  "expected": [
    64,
    64
  ],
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
| Frames per item | **7** |
| Same frames every time? | **no**: 7 different windows in 8 items: the window moves |
| Size of one frame | input 128 × 128; ground truth 128 × 128 |
| Values (from a pure black and a pure white) | input from -0.427 to 0.302; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 1 channel: grey; ground truth: 1 channel: grey |
| Degraded input | **made from the ground truth** while training |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 2 of 5 pictures arrived turned |
| Operations | 91 functions recorded; their order: **fixed** |
| True/false settings switched | 5; 3 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 128 × 128 × 1 | 7 | -0.427 to 0.302 | 1 channel: grey |
| ground truth (`gt`) | 128 × 128 × 1 | 7 | -1 to 1 | 1 channel: grey |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

7 frame(s) per item; 7 distinct windows over 8 draws.

This record does not keep the frame numbers item by item (records written before version 1.17.1 do not); the `.trace.md` of a run lists them.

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 2 of 5 probes arrive rotated (by 90, 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [128, 128] | 1.0113 | 0.9862 | no |
| [480, 640] | [128, 128] | 1.0024 | 0.9966 | 90° |
| [480, 480] | [128, 128] | 1.0113 | 0.9862 | no |
| [640, 480] | [128, 128] | 1.0024 | 0.9966 | 90° |
| [854, 480] | [128, 128] | 1.0106 | 0.9882 | no |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 28 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 91 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `albumentations.core.transforms_interface.__call__` | 1.0 | 12 |
| `albumentations.core.validation.custom_init` | 1.0 | 12 |
| `math.cos` | 0.643 | 9 |
| `math.radians` | 0.643 | 9 |
| `math.sin` | 0.643 | 9 |
| `numpy.arange` | 0.833 | 5 |
| `numpy.array` | 10.548 | 12 |
| `numpy.clip` | 12.167 | 12 |
| `numpy.core.multiarray.dot` | 1.75 | 7 |
| `numpy.core.multiarray.where` | 0.679 | 12 |
| `numpy.dstack` | 1.0 | 12 |
| `numpy.expand_dims` | 3.0 | 12 |
| `numpy.hstack` | 0.214 | 3 |
| `numpy.linalg.linalg.inv` | 0.583 | 7 |
| `numpy.mean` | 0.679 | 12 |
| `numpy.meshgrid` | 0.417 | 5 |
| `numpy.nan_to_num` | 1.0 | 12 |
| `numpy.ndarray.astype` | 11.0 | 12 |
| `numpy.ndarray.max` | 0.417 | 5 |
| `numpy.ndarray.sum` | 0.417 | 5 |
| `numpy.ndarray.transpose` | 3.167 | 12 |
| `numpy.random.mtrand.RandomState.normal` | 1.0 | 12 |
| `numpy.random.mtrand.RandomState.permutation` | 0.143 | 12 |
| `numpy.random.mtrand.RandomState.rand` | 0.143 | 12 |
| `numpy.repeat` | 1.0 | 12 |
| `numpy.reshape` | 1.0 | 12 |
| `numpy.seterr` | 1.0 | 12 |
| `numpy.sum` | 1.226 | 11 |
| `numpy.zeros` | 0.583 | 7 |
| `os.walk` | 0.179 | 12 |
| `PIL.Image.convert` | 7.786 | 12 |
| `PIL.Image.crop` | 1.321 | 12 |
| `PIL.Image.filter` | 0.381 | 9 |
| `PIL.Image.fromarray` | 6.214 | 12 |
| `PIL.Image.open` | 1.786 | 12 |
| `PIL.Image.resize` | 2.786 | 12 |
| `PIL.Image.rotate` | 0.643 | 9 |
| `PIL.Image.save` | 1.0 | 12 |
| `PIL.Image.size` | 4.321 | 12 |
| `PIL.ImageEnhance.enhance` | 0.429 | 9 |
| `posix.listdir` | 0.143 | 12 |
| `posixpath.basename` | 0.143 | 12 |
| `posixpath.dirname` | 0.571 | 12 |
| `posixpath.join` | 1.143 | 12 |
| `random.choice` | 1.143 | 12 |
| `random.randint` | 5.667 | 12 |
| `random.Random.random` | 3.167 | 12 |
| `random.sample` | 3.464 | 12 |
| `random.uniform` | 5.179 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.stack` | 0.286 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:_compose_alpha` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:addition` | 0.452 | 10 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:multiply` | 0.357 | 10 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:subtract` | 0.19 | 6 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:center_crop` | 0.643 | 9 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:moving_line_texture_generator` | 0.25 | 3 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:rotatedRectWithMaxArea` | 0.643 | 9 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:texture_generator` | 0.75 | 9 |
| `VP_code/data/Data_Degradation/util.py:<listcomp>` | 0.143 | 12 |
| `VP_code/data/Data_Degradation/util.py:add_blur_fixed` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:add_sharpening` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:anisotropic_Gaussian` | 0.583 | 7 |
| `VP_code/data/Data_Degradation/util.py:color_jitter` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:degradation_v3` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:degradation_video_list_4_one_channel` | 0.143 | 12 |
| `VP_code/data/Data_Degradation/util.py:downsampling_artifact_v3_fixed` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:fspecial` | 0.417 | 5 |
| `VP_code/data/Data_Degradation/util.py:fspecial_gaussian` | 0.417 | 5 |
| `VP_code/data/Data_Degradation/util.py:gaussian_noise_artifact_v2` | 0.536 | 12 |
| `VP_code/data/Data_Degradation/util.py:getfilelist` | 0.143 | 12 |
| `VP_code/data/Data_Degradation/util.py:getfilelist_001` | 0.036 | 3 |
| `VP_code/data/Data_Degradation/util.py:gm_blur_kernel` | 0.583 | 7 |
| `VP_code/data/Data_Degradation/util.py:jpeg_artifact_v2` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:moving_line_texture_blending` | 0.25 | 3 |
| `VP_code/data/Data_Degradation/util.py:np_to_pil` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:pil_to_np` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:random_scaling` | 2.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:speckle_noise_artifact_v2` | 0.464 | 12 |
| `VP_code/data/Data_Degradation/util.py:texture_blending` | 0.75 | 9 |
| `VP_code/data/Data_Degradation/util.py:transfer_1` | 2.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:transfer_2` | 1.0 | 12 |
| `VP_code/data/dataset.py:Film_dataset_1.__getitem__` | 0.143 | 12 |
| `VP_code/data/dataset.py:Film_dataset_1.__len__` | 0.143 | 12 |
| `VP_code/utils/data_util.py:<listcomp>` | 0.571 | 12 |
| `VP_code/utils/data_util.py:_augment` | 2.0 | 12 |
| `VP_code/utils/data_util.py:_totensor` | 2.0 | 12 |
| `VP_code/utils/data_util.py:augment` | 0.143 | 12 |
| `VP_code/utils/data_util.py:img2tensor` | 0.143 | 12 |
| `VP_code/utils/data_util.py:paired_random_crop` | 0.143 | 12 |

</details>

### True/false settings switched (wizard)

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. The loader does not deliver the same thing twice with the same seed, so a change below may not be caused by the switch.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `configs/rrtn.yaml: datasets.train.is_train` | True → False | changes the delivery | frames per item: 7 → 100; frames per item, read on the window clip: 7 → 1; size of the ground truth: [128, 128, 1] → [368, 368, 1]; size of the input: [128, 128, 1] → [368, 368, 1]; how the picture i… |
| `configs/rrtn.yaml: datasets.train.random_reverse` | False → True | changes the delivery | frames per item, read on the window clip: 7 → 8; pictures turned (of 5): 2 → 1; the operations that ran change |
| `configs/rrtn.yaml: datasets.train.use_flip` | True → False | changes the delivery | frames per item, read on the window clip: 7 → 6; pictures turned (of 5): 2 → 3; the operations that ran change |
| `configs/rrtn.yaml: datasets.train.use_shuffle` | — | not switched |  |
| `configs/rrtn.yaml: datasets.train.normalizing` | True → False | changes nothing the profile measures |  |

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

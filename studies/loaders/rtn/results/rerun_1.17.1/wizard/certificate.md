# DDC report: Film_dataset_1

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 9 checks: 2 FAIL, 7 PASS.

What does not agree:

- **The frame window moves (a different clip each time)** — required by `contract.yml`: 7 frames per item; the same window in all 8 items
- **Order of the operations** — required by `contract.yml`: each of 28 functions made its calls in the same order in every item

## This run

- **DDC that wrote the record:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got different data (fingerprints `c78797fb3b0e45dc` and `4ddcdf2acc6f2b42`): something in the loader draws at random outside the generators DDC fixes. The loader called albumentations, a library that keeps a random generator of its own: the probable cause. What depends on chance may change from one run to another; run again to confirm such a verdict.

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `4b56755c4e124706` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ✅ PASS | Frames per item | 7 | 7 frames per item | configs/RNN_Swin_4.yaml: datasets.train.num_frame |
| ✅ PASS | Ground truth size ÷ input size | 1 | ground truth [256, 256], input [256, 256] | configs/RNN_Swin_4.yaml: datasets.train.scale |
| ✅ PASS | Pictures turned | allowed | 4 of 5 pictures rotated | configs/RNN_Swin_4.yaml: datasets.train.use_rot |
| ✅ PASS | Size of the delivered ground truth | [256, 256] | all 6 stored sizes delivered as [256, 256] | configs/RNN_Swin_4.yaml: datasets.train.gt_size |
| ❌ FAIL | The frame window moves (a different clip each time) | moves | 7 frames per item; the same window in all 8 items | contract.yml |
| ❌ FAIL | Order of the operations | random | each of 28 functions made its calls in the same order in every item | contract.yml |
| ✅ PASS | Follows a change of the configuration: frames per item | the delivery follows the change | configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows | — |
| ✅ PASS | Follows a change of the configuration: pictures turned | the delivery follows the change | configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows | — |
| ✅ PASS | Follows a change of the configuration: size of the delivered ground truth | the delivery follows the change | configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows | — |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>✅ PASS · Frames per item</summary>

Name in the record and in the CSV: `requirement:frames`.

1. **Requirement:** `7` — from `configs/RNN_Swin_4.yaml: datasets.train.num_frame`
2. **What DDC did, and how it decided:** DDC stores a clip in which every pixel of frame i has the value i, asks the loader for items and counts the frames in each: PASS if each item has this many.
3. **What DDC observed:** `7`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 7 (configs/RNN_Swin_4.yaml: datasets.train.num_frame); 7 frame(s) per item
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 7,
  "observed": 7,
  "source": "configs/RNN_Swin_4.yaml: datasets.train.num_frame"
}
```

</details>

<details><summary>✅ PASS · Ground truth size ÷ input size</summary>

Name in the record and in the CSV: `requirement:scale`.

1. **Requirement:** `1` — from `configs/RNN_Swin_4.yaml: datasets.train.scale`
2. **What DDC did, and how it decided:** The height of the delivered ground truth divided by the height of the delivered input.
3. **What DDC observed:** `1.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 1 (configs/RNN_Swin_4.yaml: datasets.train.scale); target [256, 256], input [256, 256]
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 1,
  "observed": 1.0,
  "source": "configs/RNN_Swin_4.yaml: datasets.train.scale"
}
```

</details>

<details><summary>✅ PASS · Pictures turned</summary>

Name in the record and in the CSV: `requirement:rotation`.

1. **Requirement:** `allowed` — from `configs/RNN_Swin_4.yaml: datasets.train.use_rot`
2. **What DDC did, and how it decided:** DDC stores pictures of bars, asks for items and looks at whether the bars arrive at an angle: 'none' requires that no item arrives turned, 'present' that at least one does, 'allowed' accepts either.
3. **What DDC observed:** `4 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. rotation: declared 'allowed' (configs/RNN_Swin_4.yaml: datasets.train.use_rot); 4 of 5 probes rotated
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": "allowed",
  "observed": "4 of 5 probes rotated",
  "source": "configs/RNN_Swin_4.yaml: datasets.train.use_rot"
}
```

</details>

<details><summary>✅ PASS · Size of the delivered ground truth</summary>

Name in the record and in the CSV: `requirement:patch`.

1. **Requirement:** `[256, 256]` — from `configs/RNN_Swin_4.yaml: datasets.train.gt_size`
2. **What DDC did, and how it decided:** DDC stores pictures of six sizes (a 512 x 512 square and five of other proportions) and measures the ground truth that comes back: PASS if all six have this size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 256]}, {"stored": [480, 640], "delivered": [256, 256]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [256, 256]}, {"stored": [854, 480], "delivered": [256, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared [256, 256] (configs/RNN_Swin_4.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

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

<details><summary>❌ FAIL · The frame window moves (a different clip each time)</summary>

Name in the record and in the CSV: `requirement:window`.

1. **Requirement:** `moves` — from `/home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml`
2. **What DDC did, and how it decided:** The same clip (frame i painted with the number i): DDC asks for 8 items and reads which frames each one holds. 'moves' if the 8 items do not all hold the same frames, 'fixed' if they all do. Not applicable (N/A) to loaders of single images.
3. **What DDC observed:** `fixed`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. window: declared 'moves' (/home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml); 7 frame(s) per item; the same window in all 8 draws
5. **The values DDC recorded** (in the JSON, `gates[4].evidence`):

```json
{
  "declared": "moves",
  "observed": "fixed",
  "source": "/home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml"
}
```

</details>

<details><summary>❌ FAIL · Order of the operations</summary>

Name in the record and in the CSV: `requirement:operator_order`.

1. **Requirement:** `random` — from `/home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml`
2. **What DDC did, and how it decided:** DDC asks for 12 items and notes, for each one, the order in which the operations (blur, noise, compression, ...) ran: 'fixed' if the order was the same in all 12, 'random' if it changed. DDC sees the operations only if they are recorded: through the wizard always, through an adapter only those it wraps with a CallRecorder.
3. **What DDC observed:** `fixed`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. operator_order: declared 'random' (/home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml); each of 28 functions made its calls in the same order in every draw
5. **The values DDC recorded** (in the JSON, `gates[5].evidence`):

```json
{
  "declared": "random",
  "observed": "fixed",
  "source": "/home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml"
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: frames per item</summary>

Name in the record and in the CSV: `follows:frames`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `3`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[6].evidence`):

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

<details><summary>✅ PASS · Follows a change of the configuration: pictures turned</summary>

Name in the record and in the CSV: `follows:rotation`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `0 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[7].evidence`):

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

<details><summary>✅ PASS · Follows a change of the configuration: size of the delivered ground truth</summary>

Name in the record and in the CSV: `follows:patch`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[8].evidence`):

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

### In short

|  | What DDC found |
|---|---|
| Frames per item | **7** |
| Same frames every time? | **yes**: all 8 items held the same frames (frames 0–6): the window never moves |
| Size of one frame | input 256 × 256; ground truth 256 × 256 |
| Values (from a pure black and a pure white) | input from -0.475 to 0.239; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 3 channels, all identical: the colour is lost (one grey image copied three times); ground truth: 3 channels, all identical: the colour is lost (one grey image copied three times) |
| Degraded input | **made from the ground truth** while training |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 4 of 5 pictures arrived turned |
| Operations | 91 functions recorded; their order: **fixed** |
| Same items twice, same seed | **different** (probable cause: albumentations): what depends on chance may change between runs |
| True/false settings switched | 5; 3 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 256 × 256 × 3 | 7 | -0.475 to 0.239 | 3 channels, all identical: the colour is lost (one grey image copied three times) |
| ground truth (`gt`) | 256 × 256 × 3 | 7 | -1 to 1 | 3 channels, all identical: the colour is lost (one grey image copied three times) |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

7 frame(s) per item; the same window in all 8 draws.

| Item | Frames delivered |
|---|---|
| 1 | frames 0–6 |
| 2 | frames 0–6 |
| 3 | frames 0–6 |
| 4 | frames 0–6 |
| 5 | frames 0–6 |
| 6 | frames 0–6 |
| 7 | frames 0–6 |
| 8 | frames 0–6 |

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 4 of 5 probes arrive rotated (by 90, 90, 90, 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0024 | 0.9966 | 90° |
| [480, 640] | [256, 256] | 1.0024 | 0.9966 | 90° |
| [480, 480] | [256, 256] | 1.0106 | 0.9864 | no |
| [640, 480] | [256, 256] | 1.0024 | 0.9966 | 90° |
| [854, 480] | [256, 256] | 1.0024 | 0.9966 | 90° |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 28 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 91 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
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

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. The loader does not deliver the same thing twice with the same seed, so a change below may not be caused by the switch. A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `configs/RNN_Swin_4.yaml: datasets.train.is_train` | True → False | changes the delivery | frames per item: 7 → 100; size of the ground truth: [256, 256, 3] → [368, 368, 3]; size of the input: [256, 256, 3] → [368, 368, 3]; how the picture is treated: crop → rescale; pictures turned (of 5)… |
| `configs/RNN_Swin_4.yaml: datasets.train.random_reverse` | False → True | changes the delivery | pictures turned (of 5): 4 → 0; the operations that ran change |
| `configs/RNN_Swin_4.yaml: datasets.train.use_flip` | True → False | changes the delivery | pictures turned (of 5): 4 → 2; the operations that ran change |
| `configs/RNN_Swin_4.yaml: datasets.train.use_shuffle` | — | not switched |  |
| `configs/RNN_Swin_4.yaml: datasets.train.normalizing` | True → False | changes nothing the profile measures |  |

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
| Requirements judged | the requirements of the project's configuration and of /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml | where the requirements come from |
| Written on | 2026-12-02T14:27:11.488605+00:00 | date and time of the run, in universal time (UTC) |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |
| Note 1 | command: python -m treatment_identity.wizard --cwd /path/to/Bringing-Old-Films-Back-to-Life --answers /home/lau… | the command that wrote this record |
| Note 2 | run from: /path/to/Bringing-Old-Films-Back-to-Life | the folder it was run from |

## The computer it ran on

The versions of Python and of the packages that read the pictures. A computer with other versions may read some pictures differently.

|  |  |
|---|---|
| Python | 3.10.14 |
| system | Linux-7.0.0-38-generic-x86_64-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.1.2 |
| torchvision | 0.16.2 |
| opencv-python | 4.10.0.84 |
| albumentations | 2.0.8 |
| scipy | 1.14.1 |
| Pillow | 9.5.0 |
| scikit-image | 0.24.0 |
| treatment-identity | 1.17.1 (git 8885765c2a95) |

## How to run this again

From the folder `/path/to/Bringing-Old-Films-Back-to-Life`:

```bash
python -m treatment_identity.wizard --cwd /path/to/Bringing-Old-Films-Back-to-Life --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/results/rerun_1.17.1/wizard --follow-config --contract /home/laura/02ImproveData/github/treatment-identity/studies/loaders/rtn/contract.yml -- python VP_code/main_gan.py --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 --nodes 1 --gpus 1 --discriminator_name discriminator_v2 --which_gan hinge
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

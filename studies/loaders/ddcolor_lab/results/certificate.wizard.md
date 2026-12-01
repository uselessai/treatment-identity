# DDC report: LabDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](../README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T14:43:56.084800+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.1 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 5 checks: 1 FAIL, 4 PASS.

Failed: `follows:rotation`  
## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1

## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 1 | 1.0 | options/train/train_ddcolor.yml: scale | scale: declared 1 (options/train/train_ddcolor.yml: scale); target [256, 256], input [256, 256] |
| ✅ PASS | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], … | options/train/train_ddcolor.yml: datasets.train.gt_size | patch: declared 256 (options/train/train_ddcolor.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256] |
| ✅ PASS | `requirement:rotation` | none | 0 of 5 probes rotated | options/train/train_ddcolor.yml: datasets.train.use_rot | rotation: declared 'none' (options/train/train_ddcolor.yml: datasets.train.use_rot); 0 of 5 probes rotated |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], … |  | options/train/train_ddcolor.yml: datasets.train.gt_size changed to 128: the delivery follows |
| ❌ FAIL | `follows:rotation` |  | 0 of 5 probes rotated |  | options/train/train_ddcolor.yml: datasets.train.use_rot changed to True: the delivery does not follow (observed '0 of 5 probes rotated') |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:scale</code></summary>

1. **Requirement:** `1` — from `options/train/train_ddcolor.yml: scale`
2. **What DDC ran and the rule it applied:** Height of the delivered ground truth divided by the height of the delivered input must equal the declared scale.
3. **What DDC observed:** `1.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 1 (options/train/train_ddcolor.yml: scale); target [256, 256], input [256, 256]
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 1,
  "observed": 1.0,
  "source": "options/train/train_ddcolor.yml: scale"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:patch</code></summary>

1. **Requirement:** `256` — from `options/train/train_ddcolor.yml: datasets.train.gt_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 256]}, {"stored": [480, 640], "delivered": [256, 256]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [256, 256]}, {"stored": [854, 480], "delivered": [256, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared 256 (options/train/train_ddcolor.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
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
  "source": "options/train/train_ddcolor.yml: datasets.train.gt_size"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:rotation</code></summary>

1. **Requirement:** `none` — from `options/train/train_ddcolor.yml: datasets.train.use_rot`
2. **What DDC ran and the rule it applied:** Content fixtures: how many arrive turned. 'none' requires none, 'present' at least one, 'allowed' accepts either.
3. **What DDC observed:** `0 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. rotation: declared 'none' (options/train/train_ddcolor.yml: datasets.train.use_rot); 0 of 5 probes rotated
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": "none",
  "observed": "0 of 5 probes rotated",
  "source": "options/train/train_ddcolor.yml: datasets.train.use_rot"
}
```

</details>

<details><summary>✅ PASS · <code>follows:patch</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/train/train_ddcolor.yml: datasets.train.gt_size changed to 128: the delivery follows
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "requirement": "patch",
  "setting": "options/train/train_ddcolor.yml: datasets.train.gt_size",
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

<details><summary>❌ FAIL · <code>follows:rotation</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `0 of 5 probes rotated`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. options/train/train_ddcolor.yml: datasets.train.use_rot changed to True: the delivery does not follow (observed '0 of 5 probes rotated')
5. **Raw evidence** (in the JSON, `gates[4].evidence`):

```json
{
  "requirement": "rotation",
  "setting": "options/train/train_ddcolor.yml: datasets.train.use_rot",
  "from": "none",
  "to": true,
  "expected": "present",
  "observed": "0 of 5 probes rotated",
  "status": "FAIL",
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
| Size of one frame | input 256 × 256; ground truth 256 × 256 |
| Values (from a pure black and a pure white) | input from 36.631 to 78.198; ground truth from -100.564 to 90.579: no usual image convention |
| Colour | input: 1 channel: grey; ground truth: 2 channels (as the two colour channels of Lab) |
| Degraded input | **made from the ground truth** while training |
| The picture | **stretched** (reshape): resized differently across and down |
| Turned | no picture arrived turned |
| Operations | 16 functions recorded; their order: **fixed** |
| True/false settings switched | 4; 2 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 256 × 256 × 1 | 1 | 36.631 to 78.198 | 1 channel: grey |
| ground truth (`gt`) | 256 × 256 × 2 | 1 | -100.564 to 90.579 | 2 channels (as the two colour channels of Lab) |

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

**reshape**: the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [256, 256] | 0.2981 | 0.5333 | no |
| [480, 640] | [256, 256] | 0.3966 | 0.5333 | no |
| [480, 480] | [256, 256] | 0.5333 | 0.5333 | no |
| [640, 480] | [256, 256] | 0.5333 | 0.4 | no |
| [854, 480] | [256, 256] | 0.5333 | 0.3036 | no |

Item by item: every one of the 40 items read arrives with the same proportions, so the loader imposes them: reshape (8 items whose source already had those proportions were only rescaled).

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 3 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 16 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `basicsr/data/lab_dataset.py:LabDataset.__getitem__` | 1.0 | 12 |
| `basicsr/data/lab_dataset.py:LabDataset.__len__` | 1.0 | 12 |
| `basicsr/data/lab_dataset.py:LabDataset.ab2int` | 1.0 | 12 |
| `basicsr/data/transforms.py:rgb2lab` | 1.0 | 12 |
| `basicsr/utils/file_client.py:FileClient.get` | 1.0 | 12 |
| `basicsr/utils/file_client.py:HardDiskBackend.get` | 1.0 | 12 |
| `basicsr/utils/img_util.py:<listcomp>` | 1.0 | 12 |
| `basicsr/utils/img_util.py:_totensor` | 2.0 | 12 |
| `basicsr/utils/img_util.py:imfrombytes` | 1.0 | 12 |
| `basicsr/utils/img_util.py:img2tensor` | 1.0 | 12 |
| `numpy.frombuffer` | 1.0 | 12 |
| `numpy.ndarray.astype` | 1.0 | 12 |
| `numpy.ndarray.transpose` | 2.0 | 12 |
| `numpy.round` | 2.0 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |

</details>

### True/false settings switched (wizard)

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. Before switching anything it checked that the loader delivers exactly the same thing twice with the same seed, so a change below is caused by the switch.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/train/train_ddcolor.yml: datasets.train.use_hflip` | True → False | changes nothing in the delivery |  |
| `options/train/train_ddcolor.yml: datasets.train.do_cutmix` | False → True | changes the delivery | frames per item: 1 → nothing delivered; how the picture is treated: reshape → nothing delivered; where the input comes from: manufactures its input → nothing delivered; the operations that ran change… |
| `options/train/train_ddcolor.yml: datasets.train.do_fmix` | False → True | changes the delivery | frames per item: 1 → nothing delivered; where the input comes from: manufactures its input → nothing delivered; the operations that ran change; the delivered images change |
| `options/train/train_ddcolor.yml: datasets.train.use_shuffle` | — | not switched |  |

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

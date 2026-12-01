# DDC report: VideoRecurrentTrainDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](../README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T14:49:27.716415+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.1 |

## Result: ✅ PASS

Every declared requirement was met. 9 checks: 9 PASS.

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1

## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 4 | 4.0 | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale | scale: declared 4 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale); target [256, 256], input [64, 64] |
| ✅ PASS | `requirement:input` | stored | stored | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.t… | input: declared 'stored' (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws |
| ✅ PASS | `requirement:frames` | 30 | 30 | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.t… | frames: declared 30 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame); 30 frame(s) per item |
| ✅ PASS | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], … | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.t… | patch: declared 256 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256] |
| ✅ PASS | `requirement:rotation` | allowed | 3 of 5 probes rotated | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.t… | rotation: declared 'allowed' (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot); 3 of 5 probes rotated |
| ✅ PASS | `follows:scale` |  | 2.0 |  | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale changed to 2: the delivery follows |
| ✅ PASS | `follows:frames` |  | 15 |  | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame changed to 15: the delivery follows |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], … |  | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size changed to 128: the delivery follows |
| ✅ PASS | `follows:rotation` |  | 0 of 5 probes rotated |  | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot changed to False: the delivery follows |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:scale</code></summary>

1. **Requirement:** `4` — from `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale`
2. **What DDC ran and the rule it applied:** Height of the delivered ground truth divided by the height of the delivered input must equal the declared scale.
3. **What DDC observed:** `4.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 4 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale); target [256, 256], input [64, 64]
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 4,
  "observed": 4.0,
  "source": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:input</code></summary>

1. **Requirement:** `stored` — from `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataroot_lq`
2. **What DDC ran and the rule it applied:** Stored-input fixture (checkerboard input, flat grey ground truth), 8 draws: 'stored' if the checkerboard comes back in all 8 (score >= 0.8), 'made' if in none.
3. **What DDC observed:** `stored`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. input: declared 'stored' (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": "stored",
  "observed": "stored",
  "source": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataroot_lq"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:frames</code></summary>

1. **Requirement:** `30` — from `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame`
2. **What DDC ran and the rule it applied:** Frame-window fixture (a clip whose frame i has every pixel at value i), 8 draws: the number of frames in each delivered item must equal the declared number.
3. **What DDC observed:** `30`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 30 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame); 30 frame(s) per item
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": 30,
  "observed": 30,
  "source": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:patch</code></summary>

1. **Requirement:** `256` — from `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 256]}, {"stored": [480, 640], "delivered": [256, 256]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [256, 256]}, {"stored": [854, 480], "delivered": [256, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared 256 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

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
  "source": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:rotation</code></summary>

1. **Requirement:** `allowed` — from `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot`
2. **What DDC ran and the rule it applied:** Content fixtures: how many arrive turned. 'none' requires none, 'present' at least one, 'allowed' accepts either.
3. **What DDC observed:** `3 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. rotation: declared 'allowed' (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot); 3 of 5 probes rotated
5. **Raw evidence** (in the JSON, `gates[4].evidence`):

```json
{
  "declared": "allowed",
  "observed": "3 of 5 probes rotated",
  "source": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot"
}
```

</details>

<details><summary>✅ PASS · <code>follows:scale</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `2.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale changed to 2: the delivery follows
5. **Raw evidence** (in the JSON, `gates[5].evidence`):

```json
{
  "requirement": "scale",
  "setting": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale",
  "from": 4,
  "to": 2,
  "expected": 2,
  "observed": 2.0,
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>✅ PASS · <code>follows:frames</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `15`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame changed to 15: the delivery follows
5. **Raw evidence** (in the JSON, `gates[6].evidence`):

```json
{
  "requirement": "frames",
  "setting": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame",
  "from": 30,
  "to": 15,
  "expected": 15,
  "observed": 15,
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>✅ PASS · <code>follows:patch</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size changed to 128: the delivery follows
5. **Raw evidence** (in the JSON, `gates[7].evidence`):

```json
{
  "requirement": "patch",
  "setting": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size",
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

<details><summary>✅ PASS · <code>follows:rotation</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `0 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot changed to False: the delivery follows
5. **Raw evidence** (in the JSON, `gates[8].evidence`):

```json
{
  "requirement": "rotation",
  "setting": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot",
  "from": "allowed",
  "to": false,
  "expected": "none",
  "observed": "0 of 5 probes rotated",
  "status": "PASS",
  "error": null
}
```

</details>

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **30** |
| Same frames every time? | **no**: 8 different windows in 8 items: the window moves |
| Size of one frame | input 64 × 64; ground truth 256 × 256 (the ground truth is 4 times the input: super-resolution) |
| Values (from a pure black and a pure white) | input from 0.592 to 1; ground truth from 0 to 1: the 0–1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **read from disk** (stored pairs) |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 3 of 5 pictures arrived turned |
| Operations | 21 functions recorded; their order: **fixed** |
| True/false settings switched | 4; 2 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 64 × 64 × 3 | 30 | 0.592 to 1 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 256 × 256 × 3 | 30 | 0 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

30 frame(s) per item; 8 distinct windows over 8 draws.

This record does not keep the frame numbers item by item (records written before version 1.17.1 do not); the `.trace.md` of a run lists them.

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0107 | 0.9863 | no |
| [480, 640] | [256, 256] | 1.0024 | 0.9966 | 90° |
| [480, 480] | [256, 256] | 1.0107 | 0.9869 | no |
| [640, 480] | [256, 256] | 1.0024 | 0.9966 | 90° |
| [854, 480] | [256, 256] | 1.0024 | 0.9966 | 90° |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 3 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 21 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `data/dataset_video_train.py:VideoRecurrentTrainDataset.__getitem__` | 0.036 | 12 |
| `data/dataset_video_train.py:VideoRecurrentTrainDataset.__len__` | 0.036 | 12 |
| `numpy.frombuffer` | 2.167 | 12 |
| `numpy.ndarray.astype` | 2.167 | 12 |
| `numpy.ndarray.transpose` | 2.333 | 12 |
| `random.choice` | 0.036 | 12 |
| `random.randint` | 0.067 | 12 |
| `random.Random.random` | 0.1 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.is_tensor` | 0.036 | 12 |
| `torch.stack` | 0.067 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |
| `utils/utils_video.py:<listcomp>` | 0.133 | 12 |
| `utils/utils_video.py:_augment` | 2.0 | 12 |
| `utils/utils_video.py:_totensor` | 2.0 | 12 |
| `utils/utils_video.py:augment` | 0.033 | 12 |
| `utils/utils_video.py:FileClient.get` | 2.167 | 12 |
| `utils/utils_video.py:HardDiskBackend.get` | 2.167 | 12 |
| `utils/utils_video.py:imfrombytes` | 2.167 | 12 |
| `utils/utils_video.py:img2tensor` | 0.033 | 12 |
| `utils/utils_video.py:paired_random_crop` | 0.036 | 12 |

</details>

### True/false settings switched (wizard)

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. Before switching anything it checked that the loader delivers exactly the same thing twice with the same seed, so a change below is caused by the switch.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.test_mode` | False → True | run failed |  |
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.random_reverse` | False → True | changes the delivery | the operations that ran change; the delivered images change |
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_hflip` | True → False | changes the delivery | pictures turned (of 5): 3 → 2; the operations that ran change; the delivered images change |
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataloader_shuffle` | — | not switched |  |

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

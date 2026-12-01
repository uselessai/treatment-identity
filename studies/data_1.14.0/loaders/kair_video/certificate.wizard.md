# DDC report: VideoRecurrentTrainDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T14:49:27.716415+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.0 |

## Result: ✅ PASS

Every declared requirement was met. 9 checks: 9 PASS.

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

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 64 × 64 × 3 | 30 | [0.592, 1.0] | 3 | False |
| ground truth (`gt`) | 256 × 256 × 3 | 30 | [0.0, 1.0] | 3 | False |

### Frame window

30 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**reads a pre-rendered input**: the stored checkerboard was delivered in all 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0107 | 0.9863 | 0.0241 |  |
| [480, 640] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |
| [480, 480] | [256, 256] | 1.0107 | 0.9869 | 0.0235 |  |
| [640, 480] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |
| [854, 480] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

each of 3 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>21 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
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

{"delivery repeats under the fixed seed": true}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.test_mode` | False → True | run failed |  |
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.random_reverse` | False → True | changes the delivery | delivered values: 6970e3b808e5a46a → 42ebadb2d87b0beb |
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_hflip` | True → False | changes the delivery | rotated probes: 3 → 2; delivered values: 6970e3b808e5a46a → eecd29817b3568af |
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataloader_shuffle` | None → None | not switched |  |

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

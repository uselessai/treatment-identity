# DDC report: FFHQBlindDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](../README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T15:41:50.422376+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.0 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 2 checks: 1 FAIL, 1 SKIP.

Failed: `requirement:patch`  
## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git bce58e162ed5)

## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ❌ FAIL | `requirement:patch` | 512 | [{"stored": "stream fixture", "delivered": [512, 512]}, {"stored": [480, 854], … | options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size | patch: declared 512 (options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size); stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [85… |
| ⏭️ SKIP | `follows:patch` |  |  |  | options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size changed to 384: the run failed: AssertionError: Wrong setting. |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>❌ FAIL · <code>requirement:patch</code></summary>

1. **Requirement:** `512` — from `options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [512, 512]}, {"stored": [480, 854], "delivered": [480, 854]}, {"stored": [480, 640], "delivered": [480, 640]}, {"stored": [480, 480], "delivered": [480, 480]}, {"stored": [640, 480], "delivered": [640, 480]}, {"stored": [854, 480], "delivered": [854, 480]}]`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. patch: declared 512 (options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size); stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [854, 480] delivered [854, 480]
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 512,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        512,
        512
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        480,
        854
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        480,
        640
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        480,
        480
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        640,
        480
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        854,
        480
      ]
    }
  ],
  "source": "options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size"
}
```

</details>

<details><summary>⏭️ SKIP · <code>follows:patch</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⏭️ SKIP — a requirement was declared, but DDC could not obtain the observation it needs. options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size changed to 384: the run failed: AssertionError: Wrong setting.
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "requirement": "patch",
  "setting": "options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size",
  "from": 512,
  "to": 384,
  "expected": 384,
  "observed": null,
  "status": "SKIP",
  "error": "AssertionError: Wrong setting."
}
```

</details>

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 512 × 512 × 3 | 1 | [-1.0, 1.0] | 3 | False |
| ground truth (`gt`) | 512 × 512 × 3 | 1 | [-1.0, 1.0] | 3 | False |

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
| [480, 854] | [480, 854] | 1.0016 | 1.0 | 0.0016 |  |
| [480, 640] | [480, 640] | 1.0044 | 1.0 | 0.0044 |  |
| [480, 480] | [480, 480] | 1.0 | 1.0 | 0.0 |  |
| [640, 480] | [640, 480] | 1.0 | 1.0 | 0.0 |  |
| [854, 480] | [854, 480] | 1.0 | 1.0026 | 0.0026 |  |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

each of 4 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>21 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__getitem__` | 1.0 | 12 |
| `basicsr/data/ffhq_blind_dataset.py:FFHQBlindDataset.__len__` | 1.0 | 12 |
| `basicsr/data/transforms.py:<listcomp>` | 1.0 | 12 |
| `basicsr/data/transforms.py:_augment` | 1.0 | 12 |
| `basicsr/data/transforms.py:augment` | 1.0 | 12 |
| `basicsr/utils/file_client.py:FileClient.get` | 1.0 | 12 |
| `basicsr/utils/file_client.py:HardDiskBackend.get` | 1.0 | 12 |
| `basicsr/utils/img_util.py:<listcomp>` | 1.0 | 12 |
| `basicsr/utils/img_util.py:_totensor` | 2.0 | 12 |
| `basicsr/utils/img_util.py:imfrombytes` | 1.0 | 12 |
| `basicsr/utils/img_util.py:img2tensor` | 1.0 | 12 |
| `numpy.clip` | 1.0 | 12 |
| `numpy.frombuffer` | 1.0 | 12 |
| `numpy.ndarray.astype` | 1.0 | 12 |
| `numpy.ndarray.transpose` | 2.0 | 12 |
| `posixpath.basename` | 1.0 | 12 |
| `random.Random.random` | 1.0 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |
| `torch.Tensor.round` | 1.0 | 12 |
| `torchvision.transforms.functional.normalize` | 2.0 | 12 |

</details>

### True/false settings switched (wizard)

{"delivery repeats under the fixed seed": true}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.use_hflip` | True → False | changes the delivery | delivered values: eee11f2edd245eee → f8a94ceba4527c7d |
| `options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.use_corrupt` | False → True | run failed |  |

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

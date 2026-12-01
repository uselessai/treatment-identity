# DDC report: DataLoaderTrain

**Files:** [profile.wizard.json (the record)](profile.wizard.json) · [this loader's page](../README.md)

|  |  |
|---|---|
| report written by | treatment_identity 1.17.0 |

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git bce58e162ed5)

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 128 × 128 × 3 | 1 | [0.0, 1.0] | 3 | False |
| ground truth (`gt`) | 128 × 128 × 3 | 1 | [0.0, 1.0] | 3 | False |

### Frame window

1 frame(s) per item; single image: there is no window to move.

### Input source: read from disk, or made by the loader?

**reads a pre-rendered input**: the stored checkerboard was delivered in all 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 1 of 5 probes arrive rotated (by 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [128, 128] | 1.0113 | 0.988 | 0.023 |  |
| [480, 640] | [128, 128] | 1.0024 | 0.9966 | 0.0057 | 90.0 |
| [480, 480] | [128, 128] | 1.0113 | 0.9861 | 0.0249 |  |
| [640, 480] | [128, 128] | 1.0106 | 0.9861 | 0.0242 |  |
| [854, 480] | [128, 128] | 1.0113 | 0.9861 | 0.0249 |  |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

each of 2 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>16 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `dataset/dataset_denoise.py:DataLoaderTrain.__getitem__` | 1.0 | 12 |
| `dataset/dataset_denoise.py:DataLoaderTrain.__len__` | 1.0 | 12 |
| `numpy.ndarray.astype` | 2.0 | 12 |
| `posixpath.split` | 2.0 | 12 |
| `random.Random.getrandbits` | 1.0 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.rot90` | 1.667 | 10 |
| `torch.Tensor.flip` | 1.0 | 6 |
| `torch.Tensor.permute` | 2.0 | 12 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform0` | 0.167 | 1 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform2` | 0.167 | 1 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform3` | 0.667 | 4 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform4` | 0.167 | 1 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform6` | 0.333 | 2 |
| `utils/dataset_utils.py:Augment_RGB_torch.transform7` | 0.5 | 3 |
| `utils/image_utils.py:load_img` | 2.0 | 12 |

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

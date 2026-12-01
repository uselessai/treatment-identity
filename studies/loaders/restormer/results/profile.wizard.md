# DDC report: Dataset_PairedImage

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
| input (`lq`) | 384 × 384 × 3 | 1 | [0.0, 1.0] | 3 | False |
| ground truth (`gt`) | 384 × 384 × 3 | 1 | [0.0, 1.0] | 3 | False |

### Frame window

1 frame(s) per item; single image: there is no window to move.

### Input source: read from disk, or made by the loader?

**reads a pre-rendered input**: the stored checkerboard was delivered in all 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 5 of 5 probes arrive rotated (by 90, 90, 90, 90, 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [384, 384] | 1.0 | 1.0011 | 0.0011 | 90.0 |
| [480, 640] | [384, 384] | 1.0 | 1.0011 | 0.0011 | 90.0 |
| [480, 480] | [384, 384] | 1.0 | 1.0011 | 0.0011 | 90.0 |
| [640, 480] | [384, 384] | 1.0 | 1.0011 | 0.0011 | 90.0 |
| [854, 480] | [384, 384] | 1.0 | 1.0011 | 0.0011 | 90.0 |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

each of 4 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>22 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `basicsr/data/paired_image_dataset.py:Dataset_PairedImage.__getitem__` | 1.0 | 12 |
| `basicsr/data/paired_image_dataset.py:Dataset_PairedImage.__len__` | 1.0 | 12 |
| `basicsr/data/transforms.py:<listcomp>` | 2.0 | 12 |
| `basicsr/data/transforms.py:data_augmentation` | 2.0 | 12 |
| `basicsr/data/transforms.py:paired_random_crop` | 1.0 | 12 |
| `basicsr/data/transforms.py:random_augmentation` | 1.0 | 12 |
| `basicsr/utils/file_client.py:FileClient.get` | 2.0 | 12 |
| `basicsr/utils/file_client.py:HardDiskBackend.get` | 2.0 | 12 |
| `basicsr/utils/img_util.py:<listcomp>` | 1.0 | 12 |
| `basicsr/utils/img_util.py:_totensor` | 2.0 | 12 |
| `basicsr/utils/img_util.py:imfrombytes` | 2.0 | 12 |
| `basicsr/utils/img_util.py:img2tensor` | 1.0 | 12 |
| `basicsr/utils/img_util.py:padding` | 1.0 | 12 |
| `numpy.flipud` | 0.833 | 5 |
| `numpy.frombuffer` | 2.0 | 12 |
| `numpy.ndarray.astype` | 2.0 | 12 |
| `numpy.ndarray.copy` | 2.0 | 12 |
| `numpy.ndarray.transpose` | 2.0 | 12 |
| `numpy.rot90` | 1.5 | 9 |
| `random.randint` | 3.0 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |

</details>

### True/false settings switched (wizard)

{"delivery repeats under the fixed seed": true}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `Deraining/Options/Deraining_Restormer.yml: datasets.train.geometric_augs` | True → False | changes the delivery | rotated probes: 5 → 0; delivered values: 92ebbdb64a313c44 → 99685cd05fa1a0af |
| `Deraining/Options/Deraining_Restormer.yml: datasets.train.use_shuffle` | None → None | not switched |  |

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

# DDC report: LabDataset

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
| input (`lq`) | 256 × 256 × 1 | 1 | [36.631, 78.198] | 1 | None |
| ground truth (`gt`) | 256 × 256 × 2 | 1 | [-100.564, 90.579] | 2 | False |

### Frame window

1 frame(s) per item; single image: there is no window to move.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**reshape**: the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [256, 256] | 0.2981 | 0.5333 | 0.4411 |  |
| [480, 640] | [256, 256] | 0.3966 | 0.5333 | 0.2564 |  |
| [480, 480] | [256, 256] | 0.5333 | 0.5333 | 0.0 |  |
| [640, 480] | [256, 256] | 0.5333 | 0.4 | 0.25 |  |
| [854, 480] | [256, 256] | 0.5333 | 0.3036 | 0.4307 |  |

Item by item: every one of the 40 items read arrives with the same proportions, so the loader imposes them: reshape (8 items whose source already had those proportions were only rescaled).

### Operations

each of 3 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>16 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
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

{"delivery repeats under the fixed seed": true}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/train/train_ddcolor.yml: datasets.train.use_hflip` | True → False | changes nothing in the delivery |  |
| `options/train/train_ddcolor.yml: datasets.train.do_cutmix` | False → True | changes the delivery | frames: 1 → ; content: reshape → ; input: manufactures its input → ; delivered values: e462f44b4f17f8ca →  |
| `options/train/train_ddcolor.yml: datasets.train.do_fmix` | False → True | changes the delivery | frames: 1 → ; input: manufactures its input → ; delivered values: e462f44b4f17f8ca →  |
| `options/train/train_ddcolor.yml: datasets.train.use_shuffle` | None → None | not switched |  |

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

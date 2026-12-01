# DDC report: MyConcatDataset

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
| input (`lq`) | 48 × 48 × 3 | 1 | [0.0, 255.0] | 3 | False |
| ground truth (`gt`) | 96 × 96 × 3 | 1 | [0.0, 255.0] | 3 | False |

### Frame window

1 frame(s) per item; single image: there is no window to move.

### Input source: read from disk, or made by the loader?

**reads a pre-rendered input**: the stored checkerboard was delivered in all 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 4 of 5 probes arrive rotated (by 90, 90, 90, 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [96, 96] | 1.0 | 0.9956 | 0.0044 | 90.0 |
| [480, 640] | [96, 96] | 1.0 | 0.9957 | 0.0043 | 90.0 |
| [480, 480] | [96, 96] | 1.0 | 0.9957 | 0.0043 | 90.0 |
| [640, 480] | [96, 96] | 1.0 | 0.9751 | 0.0249 |  |
| [854, 480] | [96, 96] | 1.0 | 0.9957 | 0.0043 | 90.0 |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

each of 4 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>22 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `data/common.py:<listcomp>` | 4.0 | 12 |
| `data/common.py:_augment` | 2.0 | 12 |
| `data/common.py:_np2Tensor` | 2.0 | 12 |
| `data/common.py:_set_channel` | 2.0 | 12 |
| `data/common.py:augment` | 1.0 | 12 |
| `data/common.py:get_patch` | 1.0 | 12 |
| `data/common.py:np2Tensor` | 1.0 | 12 |
| `data/common.py:set_channel` | 1.0 | 12 |
| `data/srdata.py:DIV2K.__getitem__` | 1.0 | 12 |
| `data/srdata.py:DIV2K._get_index` | 1.0 | 12 |
| `data/srdata.py:DIV2K._load_file` | 1.0 | 12 |
| `data/srdata.py:DIV2K.get_patch` | 1.0 | 12 |
| `imageio.imread` | 2.0 | 12 |
| `numpy.ascontiguousarray` | 2.0 | 12 |
| `numpy.ndarray.transpose` | 2.833 | 12 |
| `posixpath.basename` | 1.0 | 12 |
| `posixpath.splitext` | 1.0 | 12 |
| `random.Random.random` | 3.0 | 12 |
| `random.randrange` | 2.0 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |
| `torch.Tensor.mul_` | 2.0 | 12 |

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

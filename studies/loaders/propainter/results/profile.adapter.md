# DDC report: propainter.TrainDataset

**Files:** [profile.adapter.json (the record)](profile.adapter.json) · [this loader's page](../README.md)

|  |  |
|---|---|
| subject_commit | e870e79321c3 |
| seconds | 13.1 |
| report written by | treatment_identity 1.17.0 |

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git bce58e162ed5)

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 240 × 432 × 3 | 16 | [-1.0, 1.0] | 3 | False |
| ground truth (`gt`) | 240 × 432 × 3 | 16 | [-1.0, 1.0] | 3 | False |

### Frame window

16 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**reshape**: the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [240, 432] | 0.507 | 0.5 | 0.0137 |  |
| [480, 640] | [240, 432] | 0.678 | 0.5 | 0.2626 |  |
| [480, 480] | [240, 432] | 0.9 | 0.5 | 0.4444 |  |
| [640, 480] | [240, 432] | 0.9 | 0.375 | 0.5833 |  |
| [854, 480] | [240, 432] | 0.9 | 0.2845 | 0.6839 |  |

Item by item: every one of the 40 items read arrives with the same proportions, so the loader imposes them: reshape (8 items whose source already had those proportions were only rescaled).

### Operations

every draw realised the same order.

Order seen: `mask → flip`

<details><summary>2 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `flip` | 0.062 | 12 |
| `mask` | 0.062 | 12 |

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

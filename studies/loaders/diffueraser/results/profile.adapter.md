# DDC report: diffueraser.TrainDataset

**Files:** [profile.adapter.json (the record)](profile.adapter.json) · [this loader's page](../README.md)

|  |  |
|---|---|
| subject_commit | 8e6f279ac753 |
| seconds | 30.8 |
| report written by | treatment_identity 1.17.0 |

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git bce58e162ed5)

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 512 × 512 × 3 | 5 | [-1.0, 1.0] | 3 | False |
| ground truth (`gt`) | 512 × 512 × 3 | 5 | [-1.0, 1.0] | 3 | False |

### Frame window

5 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**rescale**: the content is rescaled by 1.066 and keeps its proportions.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [512, 910] | 1.0673 | 1.0667 | 0.0006 |  |
| [480, 640] | [512, 682] | 1.0633 | 1.0667 | 0.0031 |  |
| [480, 480] | [512, 512] | 1.0667 | 1.0667 | 0.0 |  |
| [640, 480] | [682, 512] | 1.0667 | 1.0656 | 0.001 |  |
| [854, 480] | [910, 512] | 1.0667 | 1.0684 | 0.0016 |  |

Item by item: every one of the 40 items read was delivered the same way: rescale.

### Operations

the adapter exposes no operator instrumentation.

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

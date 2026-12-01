# DDC report: dart.VideoFrameSequenceDataset

**Files:** [profile.adapter.json (the record)](profile.adapter.json) · [this loader's page](../README.md)

|  |  |
|---|---|
| subject_commit | e17b95cee2c2 |
| seconds | 77.1 |
| report written by | treatment_identity 1.17.0 |

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git bce58e162ed5)

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 256 × 256 × 3 | 5 | [-0.365, 1.0] | 3 | True |
| ground truth (`gt`) | 256 × 256 × 3 | 5 | [-1.0, 1.0] | 3 | True |

### Frame window

5 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0108 | 0.9863 | 0.0242 |  |
| [480, 640] | [256, 256] | 1.0107 | 0.9876 | 0.0229 |  |
| [480, 480] | [256, 256] | 1.0113 | 0.9862 | 0.0248 |  |
| [640, 480] | [256, 256] | 1.0106 | 0.9867 | 0.0237 |  |
| [854, 480] | [256, 256] | 1.0107 | 0.9863 | 0.0242 |  |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

12 distinct orders over 12 draws.

Order seen: `CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → ColorJitterStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → ColorJitterStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep`

<details><summary>13 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `ArtifactsDistortStep` | 1.0 | 12 |
| `ColorJitterStep` | 0.5 | 12 |
| `CropStep` | 1.0 | 12 |
| `DownsampleStep` | 1.467 | 12 |
| `FilmGrainStep` | 1.467 | 12 |
| `FixedBlurDistortStep` | 1.467 | 12 |
| `GammaCorrectionStep` | 1.467 | 12 |
| `GroundTruthSharpenStep` | 1.0 | 12 |
| `JpegStep` | 1.0 | 12 |
| `QuantizationStep` | 1.0 | 12 |
| `SizeMatchingStep` | 1.0 | 12 |
| `XAxisMotionStep` | 1.0 | 12 |
| `YAxisMotionStep` | 1.0 | 12 |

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

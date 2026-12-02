# DDC report: dart.VideoFrameSequenceDataset

**Files:** [profile.adapter.json (the record)](profile.adapter.json) · [this loader's page](../README.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and describes what the loader delivered. It judges nothing: there is no requirement here.

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `2028f5297945f03c` | fingerprint of everything delivered in the items asked for to read the frame window |


## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **5** |
| Same frames every time? | **no**: 8 different windows in 8 items: the window moves |
| Size of one frame | input 256 × 256; ground truth 256 × 256 |
| Values (from a pure black and a pure white) | input from -0.365 to 1; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 3 channels, all identical: the colour is lost (one grey image copied three times); ground truth: 3 channels, all identical: the colour is lost (one grey image copied three times) |
| Degraded input | **made from the ground truth** while training |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | no picture arrived turned |
| Operations | 13 functions recorded; their order: **random** |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 256 × 256 × 3 | 5 | -0.365 to 1 | 3 channels, all identical: the colour is lost (one grey image copied three times) |
| ground truth (`gt`) | 256 × 256 × 3 | 5 | -1 to 1 | 3 channels, all identical: the colour is lost (one grey image copied three times) |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

5 frame(s) per item; 8 distinct windows over 8 draws.

This record does not keep the frame numbers item by item (records written before version 1.17.1 do not); the `.trace.md` of a run lists them.

### Where the degraded input comes from

DDC stored a checkerboard as the degraded input and a flat grey as the ground truth, and asked for items: if the checkerboard comes back, the input is read from disk; if not, the loader made it from the ground truth.

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

| Item | Checkerboard came back? (1 = yes, 0 = no) |
|---|---|
| 1 | 0.0 |
| 2 | 0.0 |
| 3 | 0.0 |
| 4 | 0.0 |
| 5 | 0.0 |
| 6 | 0.0 |
| 7 | 0.0 |
| 8 | 0.0 |

### Is the picture cut, resized or stretched?

DDC drew bars of known width in pictures of five proportions and measured their width in what came back: unchanged both ways is a crop, changed equally a resize, changed unequally a stretch.

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0108 | 0.9863 | no |
| [480, 640] | [256, 256] | 1.0107 | 0.9876 | no |
| [480, 480] | [256, 256] | 1.0113 | 0.9862 | no |
| [640, 480] | [256, 256] | 1.0106 | 0.9867 | no |
| [854, 480] | [256, 256] | 1.0107 | 0.9863 | no |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order. 12 distinct orders over 12 draws.

Order seen: `CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → ColorJitterStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → ColorJitterStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep → CropStep → ArtifactsDistortStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → XAxisMotionStep → YAxisMotionStep → FilmGrainStep → FixedBlurDistortStep → GammaCorrectionStep → DownsampleStep → JpegStep → SizeMatchingStep → GroundTruthSharpenStep → QuantizationStep`

<details><summary>The 13 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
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

|  | Value | Name in the record |
|---|---|---|
| random seed DDC fixed | 0 | `probe.seed` |
| frames per item DDC asked for | 5 | `probe.requested_frames` |
| items asked for, to read the frame window | 8 | `probe.window_draws` |
| items asked for, to record the operations | 12 | `probe.operator_draws` |
| items asked for, to see where the input comes from | 8 | `probe.input_source_draws` |
| picture used to read sizes, values and colour | 100 frames, 512x512 signature | `probe.stream_fixture` |
| proportions of the pictures used to see crop, resize or stretch | ["480x854", "480x640", "480x480", "640x480", "854x480"] | `probe.content_sources` |

## About this record

|  | Value | What it is |
|---|---|---|
| Project version | e17b95cee2c2 | git commit of the project: the exact version of its code |
| Seconds | 77.1 | how long the run took |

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

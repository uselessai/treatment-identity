# DDC report: kair.DatasetBlindSR

**Files:** [profile.adapter.json (the record)](profile.adapter.json) · [this loader's page](../README.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and describes what the loader delivered. It judges nothing: there is no requirement here.

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `a100c087e6c6`; a git commit identifies one exact version of DDC's code in its repository)

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `3c10c04f1774317f` | fingerprint of everything delivered in the items asked for to read the frame window |


## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **1** (single images) |
| Same frames every time? | does not apply: the loader delivers single images |
| Size of one frame | input 72 × 72; ground truth 288 × 288 (the ground truth is 4 times the input: super-resolution) |
| Values (from a pure black and a pure white) | input from 35 to 222; ground truth from 0 to 255: the 0–255 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **made from the ground truth** while training |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 3 of 5 pictures arrived turned |
| Operations | 3 functions recorded; their order: **random** |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 72 × 72 × 3 | 1 | 35 to 222 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 288 × 288 × 3 | 1 | 0 to 255 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

1 frame(s) per item; single image: there is no window to move.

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [288, 288] | 1.0 | 0.9939 | no |
| [480, 640] | [288, 288] | 1.0 | 0.9985 | 90° |
| [480, 480] | [288, 288] | 1.0 | 0.9939 | no |
| [640, 480] | [288, 288] | 1.0 | 0.9985 | 90° |
| [854, 480] | [288, 288] | 1.0 | 0.9985 | 90° |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order. 9 distinct orders over 12 draws.

Order seen: `gaussian_noise → jpeg → blur → blur → jpeg`

<details><summary>The 3 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `blur` | 2.0 | 12 |
| `gaussian_noise` | 1.0 | 12 |
| `jpeg` | 2.0 | 12 |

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
| Project version | fc1732f4a451 | git commit of the project: the exact version of its code |
| Seconds | 7.1 | how long the run took |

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

# DDC report: MyConcatDataset

**Files:** [profile.wizard.json (the record)](profile.wizard.json) · [this loader's page](../README.md)

|  |  |
|---|---|
| report written by | treatment_identity 1.17.1 |

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Same frames every time? | does not apply: the loader delivers single images |
| Degraded input |  |
| The picture | not measurable |
| Operations | not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | not delivered |  |  |  |
| ground truth (`gt`) | not delivered |  |  |  |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it.

### Where the degraded input comes from

DDC stored a checkerboard as the degraded input and a flat grey as the ground truth, and asked for items: if the checkerboard comes back, the input is read from disk; if not, the loader made it from the ground truth.

****: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it.

### Is the picture cut, resized or stretched?

DDC drew bars of known width in pictures of five proportions and measured their width in what came back: unchanged both ways is a crop, changed equally a resize, changed unequally a stretch.

**not measurable**: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order. not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it.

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

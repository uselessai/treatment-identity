# DDC report: toy_project.ClipDataset

**Files:** [profile.json (the record)](profile.json) · [profile.trace.md (what DDC did, step by step)](profile.trace.md)

|  |  |
|---|---|
| report written by | treatment_identity 1.17.0 |

## This run

- **DDC that wrote the record:** not recorded (records written before version 1.15 do not name it)
- **DDC that wrote this report:** 1.17.0 (git bce58e162ed5)
- **Step by step:** [profile.trace.md](profile.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 128 × 128 × 3 | 5 | [0.0, 1.0] | 3 | False |
| ground truth (`gt`) | 128 × 128 × 3 | 5 | [0.0, 1.0] | 3 | False |

### Frame window

5 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**reads a pre-rendered input**: the stored checkerboard was delivered in all 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [128, 128] | 1.0106 | 0.9861 | 0.0242 |  |
| [480, 640] | [128, 128] | 1.0106 | 0.9861 | 0.0242 |  |
| [480, 480] | [128, 128] | 1.0113 | 0.9861 | 0.0249 |  |
| [640, 480] | [128, 128] | 1.0113 | 0.9861 | 0.0249 |  |
| [854, 480] | [128, 128] | 1.0106 | 0.9861 | 0.0242 |  |

Item by item: every one of the 40 items read was delivered the same way: crop.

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

From the folder `<treatment-identity>`:

```bash
python -m treatment_identity profile --adapter examples/toy_adapter.py --out examples/out/cli/profile
```

With the same version of DDC: `pip install "git+https://github.com/uselessai/treatment-identity.git@v1.17.0"`.
Every command has `--help` with examples (`python -m treatment_identity --help`).

## How to read the statuses

| Status | Meaning |
|---|---|
| ✅ PASS | the delivery met the declared requirement |
| ❌ FAIL | the delivery contradicts the declared requirement |
| ⚠️ UNDECL | no requirement was declared: the observation is reported without a verdict |
| ➖ N/A | the contract states that this check does not apply to this loader |
| ⏭️ SKIP | a requirement was declared, but DDC could not obtain the observation it needs |

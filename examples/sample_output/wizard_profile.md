# DDC report: ClipDataset

**Files:** [wizard_profile.json (the record)](wizard_profile.json) · [wizard_profile.trace.md (what DDC did, step by step)](wizard_profile.trace.md)

|  |  |
|---|---|
| report written by | treatment_identity 1.17.0 |

## This run

- **DDC that wrote the record:** not recorded (records written before version 1.15 do not name it)
- **DDC that wrote this report:** 1.17.0 (git bce58e162ed5)
- **Step by step:** [wizard_profile.trace.md](wizard_profile.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 128 × 128 × 3 | 5 | [0.0, 1.0] | 3 | False |
| ground truth (`gt`) | 128 × 128 × 3 | 5 | [0.0, 1.0] | 3 | False |

### Frame window

5 frame(s) per item; 7 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**reads a pre-rendered input**: the stored checkerboard was delivered in all 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [128, 128] | 1.0106 | 0.9861 | 0.0242 |  |
| [480, 640] | [128, 128] | 1.0106 | 0.9867 | 0.0237 |  |
| [480, 480] | [128, 128] | 1.0113 | 0.9861 | 0.0249 |  |
| [640, 480] | [128, 128] | 1.0113 | 0.9861 | 0.0249 |  |
| [854, 480] | [128, 128] | 1.0113 | 0.9861 | 0.0249 |  |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

each of 1 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>13 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `data.py:<genexpr>` | 0.9 | 12 |
| `data.py:<listcomp>` | 0.6 | 12 |
| `data.py:ClipDataset.<listcomp>` | 0.4 | 12 |
| `data.py:ClipDataset.__getitem__` | 0.2 | 12 |
| `data.py:ClipDataset.__len__` | 0.2 | 12 |
| `data.py:to_tensor` | 0.4 | 12 |
| `numpy.ndarray.copy` | 0.4 | 12 |
| `numpy.stack` | 0.4 | 12 |
| `random.randint` | 0.6 | 12 |
| `random.Random.random` | 0.2 | 12 |
| `torch.from_numpy` | 0.4 | 12 |
| `torch.Tensor.float` | 0.4 | 12 |
| `torch.Tensor.permute` | 0.4 | 12 |

</details>

### True/false settings switched (wizard)

{"delivery repeats under the fixed seed": true}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options.yml: datasets.train.use_hflip` | True → False | changes the delivery | delivered values: 59a0da321bc89775 → 437a394981a3cc92 |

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

From the folder `<treatment-identity>/examples`:

```bash
python -m treatment_identity.wizard --cwd <treatment-identity>/examples/out/wizard_project --answers <treatment-identity>/examples/out/wizard_answers.json --contract contract_wizard.yml --profile <treatment-identity>/examples/out/wizard_profile.json --certificate <treatment-identity>/examples/out/wizard_certificate.json --follow-config -- python train.py -opt options.yml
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

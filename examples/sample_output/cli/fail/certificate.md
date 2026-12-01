# DDC report: toy_project.ClipDataset

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

|  |  |
|---|---|
| expected_treatment | the requirements of examples/contract_wrong.yml |
| created_utc | 2026-12-01T16:42:48.994255+00:00 |
| schema | treatment-certificate/1.3 |
| note 1 | command: python -m treatment_identity check --adapter examples/toy_adapter.py --contract examples/contract_wrong.yml --out examples/out/cli/fail |
| note 2 | run from: <treatment-identity> |
| report written by | treatment_identity 1.17.0 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 4 checks: 2 FAIL, 2 PASS.

Failed: `requirement:window`, `requirement:content`  
## This run

- **DDC that wrote the record:** 1.17.0 (git bce58e162ed5)
- **DDC that wrote this report:** 1.17.0 (git bce58e162ed5)
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ✅ PASS | `requirement:frames` | 5 | 5 | examples/contract_wrong.yml | frames: declared 5 (examples/contract_wrong.yml); 5 frame(s) per item |
| ❌ FAIL | `requirement:window` | fixed | moves | examples/contract_wrong.yml | window: declared 'fixed' (examples/contract_wrong.yml); 5 frame(s) per item; 8 distinct windows over 8 draws |
| ❌ FAIL | `requirement:content` | reshape | crop | examples/contract_wrong.yml | content: declared 'reshape' (examples/contract_wrong.yml); the content arrives at its original scale: the loader crops it or passes it through whole |
| ✅ PASS | `requirement:value_range` | [0, 1] | {"lq": [0.0, 1.0], "gt": [0.0, 1.0]} | examples/contract_wrong.yml | value_range: declared [0, 1] (examples/contract_wrong.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]} |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:frames</code></summary>

1. **Requirement:** `5` — from `examples/contract_wrong.yml`
2. **What DDC ran and the rule it applied:** Frame-window fixture (a clip whose frame i has every pixel at value i), 8 draws: the number of frames in each delivered item must equal the declared number.
3. **What DDC observed:** `5`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 5 (examples/contract_wrong.yml); 5 frame(s) per item
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 5,
  "observed": 5,
  "source": "examples/contract_wrong.yml"
}
```

</details>

<details><summary>❌ FAIL · <code>requirement:window</code></summary>

1. **Requirement:** `fixed` — from `examples/contract_wrong.yml`
2. **What DDC ran and the rule it applied:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: 'moves' if more than one distinct window appears, 'fixed' if one. N/A for single images.
3. **What DDC observed:** `moves`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. window: declared 'fixed' (examples/contract_wrong.yml); 5 frame(s) per item; 8 distinct windows over 8 draws
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": "fixed",
  "observed": "moves",
  "source": "examples/contract_wrong.yml"
}
```

</details>

<details><summary>❌ FAIL · <code>requirement:content</code></summary>

1. **Requirement:** `reshape` — from `examples/contract_wrong.yml`
2. **What DDC ran and the rule it applied:** Content fixtures with a known period on each axis: measured period / drawn period on each axis; both 1 = crop, equal = rescale, different = reshape (tolerance 0.06).
3. **What DDC observed:** `crop`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. content: declared 'reshape' (examples/contract_wrong.yml); the content arrives at its original scale: the loader crops it or passes it through whole
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": "reshape",
  "observed": "crop",
  "source": "examples/contract_wrong.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:value_range</code></summary>

1. **Requirement:** `[0, 1]` — from `examples/contract_wrong.yml`
2. **What DDC ran and the rule it applied:** Stream fixture: the smallest and largest delivered values of every stream must lie within the declared bounds.
3. **What DDC observed:** `{"lq": [0.0, 1.0], "gt": [0.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. value_range: declared [0, 1] (examples/contract_wrong.yml); delivered {'lq': [0.0, 1.0], 'gt': [0.0, 1.0]}
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "declared": [
    0,
    1
  ],
  "observed": {
    "lq": [
      0.0,
      1.0
    ],
    "gt": [
      0.0,
      1.0
    ]
  },
  "source": "examples/contract_wrong.yml"
}
```

</details>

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

## Environment

|  |  |
|---|---|
| python | 3.10.14 |
| platform | Linux-7.0.0-38-generic-x86_64-desconocido-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.1.2 |
| torchvision | 0.16.2 |
| opencv-python | 4.10.0.84 |
| albumentations | 2.0.8 |
| scipy | 1.14.1 |
| Pillow | 9.5.0 |
| scikit-image | 0.24.0 |
| treatment-identity | 1.17.0 (git bce58e162ed5) |

## How to run this again

From the folder `<treatment-identity>`:

```bash
python -m treatment_identity check --adapter examples/toy_adapter.py --contract examples/contract_wrong.yml --out examples/out/cli/fail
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

# DDC report: toy_project.ClipDataset [reshape]

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

|  |  |
|---|---|
| expected_treatment | contract.yml, and distinct colour channels |
| created_utc | 2026-12-01T13:18:34.302317+00:00 |
| schema | treatment-certificate/1.3 |
| note 1 | command: python 03_mutants.py |
| note 2 | run from: <treatment-identity>/examples |
| report written by | treatment_identity 1.17.0 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 7 checks: 1 FAIL, 6 PASS.

Failed: `requirement:content`  
## Can these checks be trusted?

How DDC itself is validated, and what was run with this report.

- **DDC that wrote the record:** 1.17.0 (git 471d4cf1522d)
- **DDC that wrote this report:** 1.17.0 (git 471d4cf1522d)
- **Record format:** validated against the JSON schema `treatment-certificate/1.3` when it was written.
- **Self-test, run in this environment when this report was written:** ✅ PASSED (17 expected outcomes, 0 wrong, 0.3 s). A reference loader passes every delivery check, six loaders with one introduced defect each fail exactly their own check, and separability and geometry tell equal from different. Run it again with `treatment-identity-selftest`.
- **Controlled validation (Studies 1 and 2 of the article):** eleven introduced defects, each detected by its own check and by no other; no false alarm in 140 runs of the defect-free loader; 34 pairs of defects, both detected in all 170 runs. Data: `studies/data_1.14.0/M_summary.json` in https://github.com/uselessai/treatment-identity.
- **On your own loader:** change one line of a copy of it so that it breaks one property, and check that the matching check fails and no other (`examples/03_mutants.py`).
- **By hand:** below, every verdict opens to show the requirement, its source, what DDC ran, what it observed and the rule it applied; the raw values are in the JSON.
- **Step by step:** the `.trace.md` file listed under *Files* records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

<details><summary>Self-test output</summary>

```
1. reference loader — every exercised delivery gate must PASS
   OK   [PASS] precomputed_input: loader returns the pre-computed input at the loader-output boundary
   OK   [PASS] temporal_window: 8 distinct windows; 27/32 frames (84.4% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set
   OK   [PASS] target_transforms: sharpen applied 1x per frame, as declared
   OK   [PASS] operator_trace: 9 distinct orders over 12 draws
   OK   [PASS] value_range: 2 delivered stream(s) satisfy the declared finite range and fixture anchors
   OK   [PASS] channel_content: 2 delivered stream(s) retain the declared channel content

2. injected defects — each must turn its own gate red
   OK   ignore_precomputed   -> precomputed_input  FAIL
   OK   prefix_window        -> temporal_window    FAIL
   OK   double_sharpen       -> target_transforms  FAIL
   OK   fixed_order          -> operator_trace     FAIL
   OK   value_range          -> value_range        FAIL
   OK   channel_collapse     -> channel_content    FAIL

3. separability — must fail on unexpected equality, pass on real difference
   OK   separability[inert_factor] FAIL (wanted FAIL)
   OK   separability[real_factor]  PASS (wanted PASS)
   OK   separability[declared_same] PASS (wanted PASS)

4. geometry — aspect distortion must fail, faithful upscale must pass
   OK   FAIL (wanted FAIL) — delivered 368x640 distorts the declared 180x320 aspect ratio by 
   OK   PASS (wanted PASS) — delivered 360x640 preserves the declared aspect ratio

SELF-TEST PASSED: the suite discriminates.
```

</details>


## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ✅ PASS | `requirement:frames` | 5 | 5 | contract.yml | frames: declared 5 (contract.yml); 5 frame(s) per item |
| ✅ PASS | `requirement:window` | moves | moves | contract.yml | window: declared 'moves' (contract.yml); 5 frame(s) per item; 8 distinct windows over 8 draws |
| ✅ PASS | `requirement:input` | stored | stored | contract.yml | input: declared 'stored' (contract.yml); the stored checkerboard was delivered in all 8 draws |
| ❌ FAIL | `requirement:content` | crop | reshape | contract.yml | content: declared 'crop' (contract.yml); the loader reshapes the picture: its two axes are scaled differently, by 43.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the da… |
| ✅ PASS | `requirement:value_range` | [0, 1] | {"lq": [0.502, 1.0], "gt": [0.502, 1.0]} | contract.yml | value_range: declared [0, 1] (contract.yml); delivered {'lq': [0.502, 1.0], 'gt': [0.502, 1.0]} |
| ✅ PASS | `requirement:channels` | 3 | 3 | contract.yml | channels: declared 3 (contract.yml); 3 channel(s) |
| ✅ PASS | `channel_content` | {"lq": {"channels": 3, "distinct": true}, "gt": {"channels"… | {"lq": {"channels": [3], "smallest difference between channels": 0.188235294073… | not recorded: declared in the code that called the check | 2 delivered stream(s) retain the declared channel content |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:frames</code></summary>

1. **Requirement:** `5` — from `contract.yml`
2. **What DDC ran and the rule it applied:** Frame-window fixture (a clip whose frame i has every pixel at value i), 8 draws: the number of frames in each delivered item must equal the declared number.
3. **What DDC observed:** `5`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 5 (contract.yml); 5 frame(s) per item
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 5,
  "observed": 5,
  "source": "contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:window</code></summary>

1. **Requirement:** `moves` — from `contract.yml`
2. **What DDC ran and the rule it applied:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: 'moves' if more than one distinct window appears, 'fixed' if one. N/A for single images.
3. **What DDC observed:** `moves`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. window: declared 'moves' (contract.yml); 5 frame(s) per item; 8 distinct windows over 8 draws
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": "moves",
  "observed": "moves",
  "source": "contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:input</code></summary>

1. **Requirement:** `stored` — from `contract.yml`
2. **What DDC ran and the rule it applied:** Stored-input fixture (checkerboard input, flat grey ground truth), 8 draws: 'stored' if the checkerboard comes back in all 8 (score >= 0.8), 'made' if in none.
3. **What DDC observed:** `stored`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. input: declared 'stored' (contract.yml); the stored checkerboard was delivered in all 8 draws
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": "stored",
  "observed": "stored",
  "source": "contract.yml"
}
```

</details>

<details><summary>❌ FAIL · <code>requirement:content</code></summary>

1. **Requirement:** `crop` — from `contract.yml`
2. **What DDC ran and the rule it applied:** Content fixtures with a known period on each axis: measured period / drawn period on each axis; both 1 = crop, equal = rescale, different = reshape (tolerance 0.06).
3. **What DDC observed:** `reshape`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. content: declared 'crop' (contract.yml); the loader reshapes the picture: its two axes are scaled differently, by 43.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "declared": "crop",
  "observed": "reshape",
  "source": "contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:value_range</code></summary>

1. **Requirement:** `[0, 1]` — from `contract.yml`
2. **What DDC ran and the rule it applied:** Stream fixture: the smallest and largest delivered values of every stream must lie within the declared bounds.
3. **What DDC observed:** `{"lq": [0.502, 1.0], "gt": [0.502, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. value_range: declared [0, 1] (contract.yml); delivered {'lq': [0.502, 1.0], 'gt': [0.502, 1.0]}
5. **Raw evidence** (in the JSON, `gates[4].evidence`):

```json
{
  "declared": [
    0,
    1
  ],
  "observed": {
    "lq": [
      0.502,
      1.0
    ],
    "gt": [
      0.502,
      1.0
    ]
  },
  "source": "contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:channels</code></summary>

1. **Requirement:** `3` — from `contract.yml`
2. **What DDC ran and the rule it applied:** Stream fixture: the number of channels of the delivered ground truth (or input) must equal the declared number.
3. **What DDC observed:** `3`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. channels: declared 3 (contract.yml); 3 channel(s)
5. **Raw evidence** (in the JSON, `gates[5].evidence`):

```json
{
  "declared": 3,
  "observed": 3,
  "source": "contract.yml"
}
```

</details>

<details><summary>✅ PASS · <code>channel_content</code></summary>

1. **Requirement:** `{"lq": {"channels": 3, "distinct": true}, "gt": {"channels": 3, "distinct": true}}` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Content-signature fixture (a different pattern in each channel): channel count as declared and, when required, every pair of channels still different.
3. **What DDC observed:** `{"lq": {"channels": [3], "smallest difference between channels": 0.18823529407382011}, "gt": {"channels": [3], "smallest difference between channels": 0.18823529407382011}}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) retain the declared channel content
5. **Raw evidence** (in the JSON, `gates[6].evidence`):

```json
{
  "boundary": "loader_output",
  "streams": {
    "lq": {
      "declared_channels": 3,
      "observed_channels": [
        3,
        3,
        3,
        3,
        3
      ],
      "require_distinct_channels": true,
      "channel_atol": 1e-05,
      "minimum_pairwise_channel_mae": 0.18823529407382011,
      "pairwise_comparisons": 15
    },
    "gt": {
      "declared_channels": 3,
      "observed_channels": [
        3,
        3,
        3,
        3,
        3
      ],
      "require_distinct_channels": true,
      "channel_atol": 1e-05,
      "minimum_pairwise_channel_mae": 0.18823529407382011,
      "pairwise_comparisons": 15
    }
  }
}
```

</details>

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 128 × 128 × 3 | 5 | [0.502, 1.0] | 3 | False |
| ground truth (`gt`) | 128 × 128 × 3 | 5 | [0.502, 1.0] | 3 | False |

### Frame window

5 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**reads a pre-rendered input**: the stored checkerboard was delivered in all 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]`

### Content scale: crop, rescale, reshape or turn?

**reshape**: the loader reshapes the picture: its two axes are scaled differently, by 43.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [128, 128] | 0.1517 | 0.2667 | 0.4312 |  |
| [480, 640] | [128, 128] | 0.2 | 0.2667 | 0.25 |  |
| [480, 480] | [128, 128] | 0.2667 | 0.2667 | 0.0 |  |
| [640, 480] | [128, 128] | 0.2667 | 0.2 | 0.25 |  |
| [854, 480] | [128, 128] | 0.2667 | 0.1518 | 0.4307 |  |

Item by item: every one of the 40 items read arrives with the same proportions, so the loader imposes them: reshape (8 items whose source already had those proportions were only rescaled).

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
| treatment-identity | 1.17.0 (git 471d4cf1522d) |

## How to run this again

From the folder `<treatment-identity>/examples`:

```bash
python 03_mutants.py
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

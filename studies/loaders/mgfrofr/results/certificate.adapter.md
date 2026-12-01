# DDC report: MgfrOFR

**Files:** [certificate.adapter.json (the record)](certificate.adapter.json) · [certificate.adapter.checks.csv (one row per check)](certificate.adapter.checks.csv) · [this loader's page](../README.md)

|  |  |
|---|---|
| expected_treatment | MgfrOFR native degradation regime; no pre-computed branch declared; windowed temporal sampling; target transformation unspecified in the frozen corpus; fixed-probe operator-variation audit policy |
| created_utc | 2026-11-03T14:24:59.680888+00:00 |
| schema | treatment-certificate/1.3 |
| repository | /tmp/claude-1001/-home-laura/45c51082-565b-4b59-a489-041303b1129b/scratchpad/pristine/zMgfrOFR |
| commit | 0302b90142d6bee69a6091790db621bfc031bf23 |
| working_tree_dirty | false |
| report written by | treatment_identity 1.17.0 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 10 checks: 3 FAIL, 2 PASS, 5 UNDECL.

Failed: `temporal_window`, `operator_trace`, `geometry`  
No requirement declared: `precomputed_input`, `target_transforms`, `separability[MgfrOFR_vs_RTN]`, `separability[MgfrOFR_vs_RRTN]`, `separability[MgfrOFR_vs_MambaOFR]`

## Can these checks be trusted?

How DDC itself is validated, and what was run with this report.

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git 83252a238bc4, modified)
- **Record format:** validated against the JSON schema `treatment-certificate/1.3` when it was written.
- **Self-test, run in this environment when this report was written:** ✅ PASSED (17 expected outcomes, 0 wrong, 0.9 s). A reference loader passes every delivery check, six loaders with one introduced defect each fail exactly their own check, and separability and geometry tell equal from different. Run it again with `treatment-identity-selftest`.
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
| ⚠️ UNDECL | `precomputed_input` |  |  | no explicit applicability contract supplied | precomputed-input applicability was not declared; documentary silence is not inapplicability |
| ❌ FAIL | `temporal_window` | consecutive frames, in a window that moves between draws | [[0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, … | not recorded: declared in the code that called the check | every one of the 8 entries returned the clip prefix [0, 1, 2, 3, 4]; no window variation was observed. Observed 5/32 frames (15.6%) under this probe; source inspection is required for an exhaustive claim. |
| ⚠️ UNDECL | `target_transforms` | 0 |  | not recorded: declared in the code that called the check | observed sharpen 1x per target frame; no expected count was declared in the inspected contract |
| ❌ FAIL | `operator_trace` | random_permutation | ["blur->downsample->noise->jpeg"] | not recorded: declared in the code that called the check | policy declared 'random_permutation' but all 12 draws executed the same order: blur->downsample->noise->jpeg. This establishes no observed order variation; inspect source to determine the cause. |
| ✅ PASS | `value_range` | {"lq": {"range": [-1.0, 1.0], "extrema required": false}, "… | {"lq": [-0.7411764860153198, 0.9843137264251709], "gt": [-1.0, 1.0]} | not recorded: declared in the code that called the check | 2 delivered stream(s) satisfy the declared finite range |
| ✅ PASS | `channel_content` | {"lq": {"channels": 3, "distinct": false}, "gt": {"channels… | {"lq": {"channels": [3], "smallest difference between channels": null}, "gt": {… | not recorded: declared in the code that called the check | 2 delivered stream(s) retain the declared channel content |
| ⚠️ UNDECL | `separability[MgfrOFR_vs_RTN]` |  |  | no cross-project distinction requirement supplied | paired outputs observed; no requirement of identity or distinction was supplied |
| ⚠️ UNDECL | `separability[MgfrOFR_vs_RRTN]` |  |  | no cross-project distinction requirement supplied | paired outputs observed; no requirement of identity or distinction was supplied |
| ⚠️ UNDECL | `separability[MgfrOFR_vs_MambaOFR]` |  |  | no cross-project distinction requirement supplied | paired outputs observed; no requirement of identity or distinction was supplied |
| ❌ FAIL | `geometry` | [180, 320] |  | not recorded: declared in the code that called the check | delivered 368x640 distorts the declared 180x320 aspect ratio by 2.17%; metrics computed here are not on the declared geometry |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>⚠️ UNDECL · <code>precomputed_input</code></summary>

1. **Requirement:** none declared — from `no explicit applicability contract supplied`
2. **What DDC ran and the rule it applied:** Checkerboard input and flat grey ground truth; the generator that would build an input is replaced by one that raises if called. PASS if the checkerboard is delivered and the generator is never reached.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. precomputed-input applicability was not declared; documentary silence is not inapplicability
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared_use_precomputed": false,
  "sentinel_generator": true,
  "generators_disabled": [
    "degradation_video_list_4",
    "degradation_video_list_4_one_channel",
    "degradation_video_list_5",
    "standard_degradation_pipeline"
  ],
  "generator_reached": false,
  "bimodality": 0.0,
  "value_range": "inferred",
  "n_frames_delivered": 5,
  "expectation_origin": "no explicit applicability contract supplied"
}
```

</details>

<details><summary>❌ FAIL · <code>temporal_window</code></summary>

1. **Requirement:** `consecutive frames, in a window that moves between draws` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: each item must hold the requested number of consecutive frames, and the window must move between draws.
3. **What DDC observed:** `[[0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4]]`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. every one of the 8 entries returned the clip prefix [0, 1, 2, 3, 4]; no window variation was observed. Observed 5/32 frames (15.6%) under this probe; source inspection is required for an exhaustive claim.
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "windows_observed": [
    [
      0,
      1,
      2,
      3,
      4
    ],
    [
      0,
      1,
      2,
      3,
      4
    ],
    [
      0,
      1,
      2,
      3,
      4
    ],
    [
      0,
      1,
      2,
      3,
      4
    ],
    [
      0,
      1,
      2,
      3,
      4
    ],
    [
      0,
      1,
      2,
      3,
      4
    ],
    [
      0,
      1,
      2,
      3,
      4
    ],
    [
      0,
      1,
      2,
      3,
      4
    ]
  ],
  "distinct_windows": 1,
  "unique_frames": [
    0,
    1,
    2,
    3,
    4
  ],
  "coverage_of_clip": 0.1562,
  "n_probe": 8,
  "rng": {
    "seed": 0,
    "seeded": [
      "python.random",
      "numpy.random",
      "torch"
    ],
    "uncontrolled": [
      "albumentations"
    ]
  },
  "coverage_is_exhaustive": false
}
```

</details>

<details><summary>⚠️ UNDECL · <code>target_transforms</code></summary>

1. **Requirement:** `0` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** The named transformation of the ground truth is recorded while items are drawn: calls per delivered frame must equal the declared count.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. observed sharpen 1x per target frame; no expected count was declared in the inspected contract
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "transform": "sharpen",
  "calls": 3,
  "frames": 3,
  "calls_per_frame": 1.0,
  "expected_per_frame": 0,
  "publication_declares_it": false,
  "delivered_gt_sha256_16": "357480255fddd5c0"
}
```

</details>

<details><summary>❌ FAIL · <code>operator_trace</code></summary>

1. **Requirement:** `random_permutation` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** 12 draws while the named operations are recorded: the orders seen must agree with the declared policy (a random policy needs at least two distinct orders).
3. **What DDC observed:** `["blur->downsample->noise->jpeg"]`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. policy declared 'random_permutation' but all 12 draws executed the same order: blur->downsample->noise->jpeg. This establishes no observed order variation; inspect source to determine the cause.
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "declared_policy": "random_permutation",
  "draws": 12,
  "distinct_orders": 1,
  "orders_observed": [
    "blur->downsample->noise->jpeg"
  ],
  "decision_scope": "fixed-probe order variation, not distributional randomness",
  "minimum_distinct_orders": 2
}
```

</details>

<details><summary>✅ PASS · <code>value_range</code></summary>

1. **Requirement:** `{"lq": {"range": [-1.0, 1.0], "extrema required": false}, "gt": {"range": [-1.0, 1.0], "extrema required": false}}` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Content-signature fixture (every crop holds pure 0 and 255 pixels): delivered values within the declared bounds and, when required, the 0/255 anchors arriving at those bounds.
3. **What DDC observed:** `{"lq": [-0.7411764860153198, 0.9843137264251709], "gt": [-1.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) satisfy the declared finite range
5. **Raw evidence** (in the JSON, `gates[4].evidence`):

```json
{
  "boundary": "loader_output",
  "streams": {
    "lq": {
      "declared": [
        -1.0,
        1.0
      ],
      "atol": 1e-05,
      "require_finite": true,
      "require_extrema": false,
      "finite": true,
      "dtype": "float32",
      "observed": [
        -0.7411764860153198,
        0.9843137264251709
      ]
    },
    "gt": {
      "declared": [
        -1.0,
        1.0
      ],
      "atol": 1e-05,
      "require_finite": true,
      "require_extrema": false,
      "finite": true,
      "dtype": "float32",
      "observed": [
        -1.0,
        1.0
      ]
    }
  }
}
```

</details>

<details><summary>✅ PASS · <code>channel_content</code></summary>

1. **Requirement:** `{"lq": {"channels": 3, "distinct": false}, "gt": {"channels": 3, "distinct": false}}` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Content-signature fixture (a different pattern in each channel): channel count as declared and, when required, every pair of channels still different.
3. **What DDC observed:** `{"lq": {"channels": [3], "smallest difference between channels": null}, "gt": {"channels": [3], "smallest difference between channels": null}}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) retain the declared channel content
5. **Raw evidence** (in the JSON, `gates[5].evidence`):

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
      "require_distinct_channels": false,
      "channel_atol": 1e-05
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
      "require_distinct_channels": false,
      "channel_atol": 1e-05
    }
  }
}
```

</details>

<details><summary>⚠️ UNDECL · <code>separability[MgfrOFR_vs_RTN]</code></summary>

1. **Requirement:** none declared — from `no cross-project distinction requirement supplied`
2. **What DDC ran and the rule it applied:** Both conditions run on the same fixtures and seeds; arrays compared pairwise on a 0-255 scale: a difference above 1e-6 counts as different.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. paired outputs observed; no requirement of identity or distinction was supplied
5. **Raw evidence** (in the JSON, `gates[6].evidence`):

```json
{
  "declared": null,
  "tolerance": 1e-06,
  "seeds": [
    1234,
    1235,
    1236,
    1237,
    1238,
    1239,
    1240,
    1241,
    1242,
    1243,
    1244,
    1245,
    1246,
    1247,
    1248,
    1249
  ],
  "draws": [
    {
      "seed": 1234,
      "max_abs_delta_0_255": 0.22745096683502197,
      "mae_0_255": 0.06685145463294855
    },
    {
      "seed": 1235,
      "max_abs_delta_0_255": 0.32549020648002625,
      "mae_0_255": 0.08155893354220704
    },
    {
      "seed": 1236,
      "max_abs_delta_0_255": 0.37254901230335236,
      "mae_0_255": 0.11140791952614866
    },
    {
      "seed": 1237,
      "max_abs_delta_0_255": 0.4156862795352936,
      "mae_0_255": 0.05934692248168479
    },
    {
      "seed": 1238,
      "max_abs_delta_0_255": 0.5294117918238044,
      "mae_0_255": 0.07188170700427084
    },
    {
      "seed": 1239,
      "max_abs_delta_0_255": 0.3529411852359772,
      "mae_0_255": 0.06347273877812161
    },
    {
      "seed": 1240,
      "max_abs_delta_0_255": 0.29019609093666077,
      "mae_0_255": 0.06695549170399318
    },
    {
      "seed": 1241,
      "max_abs_delta_0_255": 0.48627452552318573,
      "mae_0_255": 0.060137427023922406
    },
    {
      "seed": 1242,
      "max_abs_delta_0_255": 0.4352941196411848,
      "mae_0_255": 0.05234088710100574
    },
    {
      "seed": 1243,
      "max_abs_delta_0_255": 0.30980393290519714,
      "mae_0_255": 0.11621987978287507
    },
    {
      "seed": 1244,
      "max_abs_delta_0_255": 0.3803921863436699,
      "mae_0_255": 0.05344446464914654
    },
    {
      "seed": 1245,
      "max_abs_delta_0_255": 0.4745098277926445,
      "mae_0_255": 0.06718463277441818
    },
    {
      "seed": 1246,
      "max_abs_delta_0_255": 0.09019607305526733,
      "mae_0_255": 0.02407673284081587
    },
    {
      "seed": 1247,
      "max_abs_delta_0_255": 0.603921577334404,
      "mae_0_255": 0.0785165838588
    },
    {
      "seed": 1248,
      "max_abs_delta_0_255": 0.18431374430656433,
      "mae_0_255": 0.04748711312762074
    },
    {
      "seed": 1249,
      "max_abs_delta_0_255": 0.2980392277240753,
      "mae_0_255": 0.0814603196522512
    }
  ],
  "distributional_test": false,
  "value_range_a": [
    0.0,
    255.0
  ],
  "value_range_b": [
    0.0,
    255.0
  ],
  "exchangeability_justification": null,
  "max_abs_delta_0_255": 0.603921577334404,
  "mean_paired_mae_0_255": 0.06889645053001439,
  "draws_distinguishable": 16,
  "boundary": "generator_output",
  "streams_observed": [
    "lq"
  ],
  "streams_discarded": [
    "gt"
  ],
  "generator_variant": "4",
  "intervention": "color_jitter temporarily replaced by luminance conversion",
  "expectation_origin": "no cross-project distinction requirement supplied"
}
```

</details>

<details><summary>⚠️ UNDECL · <code>separability[MgfrOFR_vs_RRTN]</code></summary>

1. **Requirement:** none declared — from `no cross-project distinction requirement supplied`
2. **What DDC ran and the rule it applied:** Both conditions run on the same fixtures and seeds; arrays compared pairwise on a 0-255 scale: a difference above 1e-6 counts as different.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. paired outputs observed; no requirement of identity or distinction was supplied
5. **Raw evidence** (in the JSON, `gates[7].evidence`):

```json
{
  "declared": null,
  "tolerance": 1e-06,
  "seeds": [
    1234,
    1235,
    1236,
    1237,
    1238,
    1239,
    1240,
    1241,
    1242,
    1243,
    1244,
    1245,
    1246,
    1247,
    1248,
    1249
  ],
  "draws": [
    {
      "seed": 1234,
      "max_abs_delta_0_255": 0.22745096683502197,
      "mae_0_255": 0.06685145463294855
    },
    {
      "seed": 1235,
      "max_abs_delta_0_255": 0.32549020648002625,
      "mae_0_255": 0.08155893354220704
    },
    {
      "seed": 1236,
      "max_abs_delta_0_255": 0.37254901230335236,
      "mae_0_255": 0.11140791952614866
    },
    {
      "seed": 1237,
      "max_abs_delta_0_255": 0.4156862795352936,
      "mae_0_255": 0.05934692248168479
    },
    {
      "seed": 1238,
      "max_abs_delta_0_255": 0.5294117918238044,
      "mae_0_255": 0.07188170700427084
    },
    {
      "seed": 1239,
      "max_abs_delta_0_255": 0.3529411852359772,
      "mae_0_255": 0.06347273877812161
    },
    {
      "seed": 1240,
      "max_abs_delta_0_255": 0.29019609093666077,
      "mae_0_255": 0.06695549170399318
    },
    {
      "seed": 1241,
      "max_abs_delta_0_255": 0.48627452552318573,
      "mae_0_255": 0.060137427023922406
    },
    {
      "seed": 1242,
      "max_abs_delta_0_255": 0.4352941196411848,
      "mae_0_255": 0.05234088710100574
    },
    {
      "seed": 1243,
      "max_abs_delta_0_255": 0.30980393290519714,
      "mae_0_255": 0.11621987978287507
    },
    {
      "seed": 1244,
      "max_abs_delta_0_255": 0.3803921863436699,
      "mae_0_255": 0.05344446464914654
    },
    {
      "seed": 1245,
      "max_abs_delta_0_255": 0.4745098277926445,
      "mae_0_255": 0.06718463277441818
    },
    {
      "seed": 1246,
      "max_abs_delta_0_255": 0.09019607305526733,
      "mae_0_255": 0.02407673284081587
    },
    {
      "seed": 1247,
      "max_abs_delta_0_255": 0.603921577334404,
      "mae_0_255": 0.0785165838588
    },
    {
      "seed": 1248,
      "max_abs_delta_0_255": 0.18431374430656433,
      "mae_0_255": 0.04748711312762074
    },
    {
      "seed": 1249,
      "max_abs_delta_0_255": 0.2980392277240753,
      "mae_0_255": 0.0814603196522512
    }
  ],
  "distributional_test": false,
  "value_range_a": [
    0.0,
    255.0
  ],
  "value_range_b": [
    0.0,
    255.0
  ],
  "exchangeability_justification": null,
  "max_abs_delta_0_255": 0.603921577334404,
  "mean_paired_mae_0_255": 0.06889645053001439,
  "draws_distinguishable": 16,
  "boundary": "generator_output",
  "streams_observed": [
    "lq"
  ],
  "streams_discarded": [
    "gt"
  ],
  "generator_variant": "4",
  "intervention": "color_jitter temporarily replaced by luminance conversion",
  "expectation_origin": "no cross-project distinction requirement supplied"
}
```

</details>

<details><summary>⚠️ UNDECL · <code>separability[MgfrOFR_vs_MambaOFR]</code></summary>

1. **Requirement:** none declared — from `no cross-project distinction requirement supplied`
2. **What DDC ran and the rule it applied:** Both conditions run on the same fixtures and seeds; arrays compared pairwise on a 0-255 scale: a difference above 1e-6 counts as different.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. paired outputs observed; no requirement of identity or distinction was supplied
5. **Raw evidence** (in the JSON, `gates[8].evidence`):

```json
{
  "declared": null,
  "tolerance": 1e-06,
  "seeds": [
    1234,
    1235,
    1236,
    1237,
    1238,
    1239,
    1240,
    1241,
    1242,
    1243,
    1244,
    1245,
    1246,
    1247,
    1248,
    1249
  ],
  "draws": [
    {
      "seed": 1234,
      "max_abs_delta_0_255": 0.22745096683502197,
      "mae_0_255": 0.06685145463294855
    },
    {
      "seed": 1235,
      "max_abs_delta_0_255": 0.32549020648002625,
      "mae_0_255": 0.08155893354220704
    },
    {
      "seed": 1236,
      "max_abs_delta_0_255": 0.37254901230335236,
      "mae_0_255": 0.11140791952614866
    },
    {
      "seed": 1237,
      "max_abs_delta_0_255": 0.4156862795352936,
      "mae_0_255": 0.05934692248168479
    },
    {
      "seed": 1238,
      "max_abs_delta_0_255": 0.5294117918238044,
      "mae_0_255": 0.07188170700427084
    },
    {
      "seed": 1239,
      "max_abs_delta_0_255": 0.3529411852359772,
      "mae_0_255": 0.06347273877812161
    },
    {
      "seed": 1240,
      "max_abs_delta_0_255": 0.29019609093666077,
      "mae_0_255": 0.06695549170399318
    },
    {
      "seed": 1241,
      "max_abs_delta_0_255": 0.48627452552318573,
      "mae_0_255": 0.060137427023922406
    },
    {
      "seed": 1242,
      "max_abs_delta_0_255": 0.4352941196411848,
      "mae_0_255": 0.05234088710100574
    },
    {
      "seed": 1243,
      "max_abs_delta_0_255": 0.30980393290519714,
      "mae_0_255": 0.11621987978287507
    },
    {
      "seed": 1244,
      "max_abs_delta_0_255": 0.3803921863436699,
      "mae_0_255": 0.05344446464914654
    },
    {
      "seed": 1245,
      "max_abs_delta_0_255": 0.4745098277926445,
      "mae_0_255": 0.06718463277441818
    },
    {
      "seed": 1246,
      "max_abs_delta_0_255": 0.09019607305526733,
      "mae_0_255": 0.02407673284081587
    },
    {
      "seed": 1247,
      "max_abs_delta_0_255": 0.603921577334404,
      "mae_0_255": 0.0785165838588
    },
    {
      "seed": 1248,
      "max_abs_delta_0_255": 0.18431374430656433,
      "mae_0_255": 0.04748711312762074
    },
    {
      "seed": 1249,
      "max_abs_delta_0_255": 0.2980392277240753,
      "mae_0_255": 0.0814603196522512
    }
  ],
  "distributional_test": false,
  "value_range_a": [
    0.0,
    255.0
  ],
  "value_range_b": [
    0.0,
    255.0
  ],
  "exchangeability_justification": null,
  "max_abs_delta_0_255": 0.603921577334404,
  "mean_paired_mae_0_255": 0.06889645053001439,
  "draws_distinguishable": 16,
  "boundary": "generator_output",
  "streams_observed": [
    "lq"
  ],
  "streams_discarded": [
    "gt"
  ],
  "generator_variant": "4",
  "intervention": "color_jitter temporarily replaced by luminance conversion",
  "expectation_origin": "no cross-project distinction requirement supplied"
}
```

</details>

<details><summary>❌ FAIL · <code>geometry</code></summary>

1. **Requirement:** `[180, 320]` — from `not recorded: declared in the code that called the check`
2. **What DDC ran and the rule it applied:** Shape of the predictions against the shape of the references used for scoring: the aspect ratio must agree within 0.5 %.
3. **What DDC observed:** see the evidence
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. delivered 368x640 distorts the declared 180x320 aspect ratio by 2.17%; metrics computed here are not on the declared geometry
5. **Raw evidence** (in the JSON, `gates[9].evidence`):

```json
{
  "delivered": [
    368,
    640
  ],
  "declared": [
    180,
    320
  ],
  "delivered_aspect": 1.73913,
  "declared_aspect": 1.77778,
  "aspect_error": 0.02174,
  "shape_source": "recorded from the evaluation loaders of this study; not re-executed by the gate",
  "scale_ratio_y": 2.0444444444444443,
  "scale_ratio_x": 2.0
}
```

</details>

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 64 × 64 × 3 | 5 | [-0.373, 0.396] | 3 | True |
| ground truth (`gt`) | 64 × 64 × 3 | 5 | [-1.0, 1.0] | 3 | True |

### Frame window

5 frame(s) per item; the same window in all 8 draws.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**not measurable**: no probe delivered a tile large enough, or a pattern fine enough, for a period to be read on both axes; nothing is claimed rather than something the measurement cannot support.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [64, 64] |  |  |  |  |
| [480, 640] | [64, 64] |  |  |  |  |
| [480, 480] | [64, 64] |  |  |  |  |
| [640, 480] | [64, 64] |  |  |  |  |
| [854, 480] | [64, 64] |  |  |  |  |

Item by item: no item delivered a readable pattern.

### Operations

every draw realised the same order.

Order seen: `sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter`

<details><summary>6 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `blur` | 1.0 | 12 |
| `color_jitter` | 1.0 | 12 |
| `downsample` | 1.0 | 12 |
| `jpeg` | 1.0 | 12 |
| `noise` | 1.0 | 12 |
| `sharpen` | 1.0 | 12 |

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

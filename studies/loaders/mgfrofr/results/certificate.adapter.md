# DDC report: MgfrOFR

**Files:** [certificate.adapter.json (the record)](certificate.adapter.json) · [certificate.adapter.checks.csv (one row per check)](certificate.adapter.checks.csv) · [this loader's page](../README.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 10 checks: 3 FAIL, 2 PASS, 5 UNDECL.

What does not agree:

- **The frame window moves (a different clip each time)**: every one of the 8 items returned the first frames of the clip, [0, 1, 2, 3, 4]; no window variation was observed. In all, the items used 5 of the clip's 32 frames (15.6%).
- **Order of the operations**: required 'random' but all 12 items executed the same order: blur → downsample → noise → jpeg. The order never changed; the cause is in the code.
- **Shape of the pictures used for scoring**: delivered 368x640 distorts the declared 180x320 aspect ratio by 2.17%; scores computed on these pictures are not on the declared shape

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `a100c087e6c6`; a git commit identifies one exact version of DDC's code in its repository)

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Random generators DDC could not fix:** albumentations (library-internal RNG, outside random/numpy/torch seeds). What depends on them may change from one run to another; run again to confirm a verdict that depends on chance.

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `training_seed` | 0 | seed of the training run, as the loader received it |
| `render_seed` | 1234 | seed with which the degradations were made |
| `data_order_seed` | not exposed: this loader draws sample order from the global RNG via the framework sampler | seed of the order in which items are drawn |
| `gt_stream_sha256` | `04282962e6f81aaa…` | fingerprint of every ground-truth value delivered |
| `lq_stream_sha256` | `6b40aa7a008efea0…` | fingerprint of every input value delivered |
| `window.digest` | `c4818c618bda1bb0` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ⚠️ UNDECL | Where the degraded input comes from | — | nobody stated whether the input should be read from disk or made from the ground truth, so there is nothing to compare with | — |
| ❌ FAIL | The frame window moves (a different clip each time) | consecutive frames, in a window that moves between items | every one of the 8 items returned the first frames of the clip, [0, 1, 2, 3, 4]; no window variation was observed. In all, the items used 5 of the clip's 32 frames (15.6%). | the code that called the check |
| ⚠️ UNDECL | Operations applied to the ground truth | — | observed sharpen 1x per ground truth frame; nobody stated how many times it should run | the code that called the check |
| ❌ FAIL | Order of the operations | random | required 'random' but all 12 items executed the same order: blur → downsample → noise → jpeg. The order never changed; the cause is in the code. | the code that called the check |
| ✅ PASS | Range of the delivered values | input from -1 to 1; ground truth from -1 to 1 | 2 delivered streams satisfy the declared finite range | the code that called the check |
| ✅ PASS | Colour channels keep their content | input 3 channels; ground truth 3 channels | 2 delivered streams retain the declared channel content | the code that called the check |
| ⚠️ UNDECL | The two conditions deliver different data (MgfrOFR and RTN) | — | DDC compared what the two deliver, but nobody stated whether they should differ | — |
| ⚠️ UNDECL | The two conditions deliver different data (MgfrOFR and RRTN) | — | DDC compared what the two deliver, but nobody stated whether they should differ | — |
| ⚠️ UNDECL | The two conditions deliver different data (MgfrOFR and MambaOFR) | — | DDC compared what the two deliver, but nobody stated whether they should differ | — |
| ❌ FAIL | Shape of the pictures used for scoring | [180, 320] | delivered 368x640 distorts the declared 180x320 aspect ratio by 2.17%; scores computed on these pictures are not on the declared shape | the code that called the check |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>⚠️ UNDECL · Where the degraded input comes from</summary>

Name in the record and in the CSV: `precomputed_input`.

1. **Requirement:** none declared — from `no explicit applicability contract supplied`
2. **What DDC did, and how it decided:** Checkerboard input and flat grey ground truth; the generator that would build an input is replaced by one that raises if called. PASS if the checkerboard is delivered and the generator is never reached.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. precomputed-input applicability was not declared; documentary silence is not inapplicability
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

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

<details><summary>❌ FAIL · The frame window moves (a different clip each time)</summary>

Name in the record and in the CSV: `temporal_window`.

1. **Requirement:** `consecutive frames, in a window that moves between draws` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** Frame-window fixture, 8 draws, every delivered frame decoded back to its index: each item must hold the requested number of consecutive frames, and the window must move between draws.
3. **What DDC observed:** `[[0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4]]`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. every one of the 8 entries returned the clip prefix [0, 1, 2, 3, 4]; no window variation was observed. Observed 5/32 frames (15.6%) under this probe; source inspection is required for an exhaustive claim.
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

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

<details><summary>⚠️ UNDECL · Operations applied to the ground truth</summary>

Name in the record and in the CSV: `target_transforms`.

1. **Requirement:** `0` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** The named transformation of the ground truth is recorded while items are drawn: calls per delivered frame must equal the declared count.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. observed sharpen 1x per target frame; no expected count was declared in the inspected contract
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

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

<details><summary>❌ FAIL · Order of the operations</summary>

Name in the record and in the CSV: `operator_trace`.

1. **Requirement:** `random_permutation` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** 12 draws while the named operations are recorded: the orders seen must agree with the declared policy (a random policy needs at least two distinct orders).
3. **What DDC observed:** `["blur->downsample->noise->jpeg"]`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. policy declared 'random_permutation' but all 12 draws executed the same order: blur->downsample->noise->jpeg. This establishes no observed order variation; inspect source to determine the cause.
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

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

<details><summary>✅ PASS · Range of the delivered values</summary>

Name in the record and in the CSV: `value_range`.

1. **Requirement:** `{"lq": {"range": [-1.0, 1.0], "extrema required": false}, "gt": {"range": [-1.0, 1.0], "extrema required": false}}` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** Content-signature fixture (every crop holds pure 0 and 255 pixels): delivered values within the declared bounds and, when required, the 0/255 anchors arriving at those bounds.
3. **What DDC observed:** `{"lq": [-0.7411764860153198, 0.9843137264251709], "gt": [-1.0, 1.0]}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) satisfy the declared finite range
5. **The values DDC recorded** (in the JSON, `gates[4].evidence`):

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

<details><summary>✅ PASS · Colour channels keep their content</summary>

Name in the record and in the CSV: `channel_content`.

1. **Requirement:** `{"lq": {"channels": 3, "distinct": false}, "gt": {"channels": 3, "distinct": false}}` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** Content-signature fixture (a different pattern in each channel): channel count as declared and, when required, every pair of channels still different.
3. **What DDC observed:** `{"lq": {"channels": [3], "smallest difference between channels": null}, "gt": {"channels": [3], "smallest difference between channels": null}}`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. 2 delivered stream(s) retain the declared channel content
5. **The values DDC recorded** (in the JSON, `gates[5].evidence`):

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

<details><summary>⚠️ UNDECL · The two conditions deliver different data (MgfrOFR and RTN)</summary>

Name in the record and in the CSV: `separability[MgfrOFR_vs_RTN]`.

1. **Requirement:** none declared — from `no cross-project distinction requirement supplied`
2. **What DDC did, and how it decided:** Both conditions run on the same fixtures and seeds; arrays compared pairwise on a 0-255 scale: a difference above 1e-6 counts as different.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. paired outputs observed; no requirement of identity or distinction was supplied
5. **The values DDC recorded** (in the JSON, `gates[6].evidence`):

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

<details><summary>⚠️ UNDECL · The two conditions deliver different data (MgfrOFR and RRTN)</summary>

Name in the record and in the CSV: `separability[MgfrOFR_vs_RRTN]`.

1. **Requirement:** none declared — from `no cross-project distinction requirement supplied`
2. **What DDC did, and how it decided:** Both conditions run on the same fixtures and seeds; arrays compared pairwise on a 0-255 scale: a difference above 1e-6 counts as different.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. paired outputs observed; no requirement of identity or distinction was supplied
5. **The values DDC recorded** (in the JSON, `gates[7].evidence`):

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

<details><summary>⚠️ UNDECL · The two conditions deliver different data (MgfrOFR and MambaOFR)</summary>

Name in the record and in the CSV: `separability[MgfrOFR_vs_MambaOFR]`.

1. **Requirement:** none declared — from `no cross-project distinction requirement supplied`
2. **What DDC did, and how it decided:** Both conditions run on the same fixtures and seeds; arrays compared pairwise on a 0-255 scale: a difference above 1e-6 counts as different.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⚠️ UNDECL — no requirement was declared: the observation is reported without a verdict. paired outputs observed; no requirement of identity or distinction was supplied
5. **The values DDC recorded** (in the JSON, `gates[8].evidence`):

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

<details><summary>❌ FAIL · Shape of the pictures used for scoring</summary>

Name in the record and in the CSV: `geometry`.

1. **Requirement:** `[180, 320]` — from `not recorded: declared in the code that called the check`
2. **What DDC did, and how it decided:** Shape of the predictions against the shape of the references used for scoring: the aspect ratio must agree within 0.5 %.
3. **What DDC observed:** see the evidence
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. delivered 368x640 distorts the declared 180x320 aspect ratio by 2.17%; metrics computed here are not on the declared geometry
5. **The values DDC recorded** (in the JSON, `gates[9].evidence`):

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

### In short

|  | What DDC found |
|---|---|
| Frames per item | **5** |
| Same frames every time? | **yes**: all 8 items held the same frames: the window never moves |
| Size of one frame | input 64 × 64; ground truth 64 × 64 |
| Values (from a pure black and a pure white) | input from -0.373 to 0.396; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 3 channels, all identical: the colour is lost (one grey image copied three times); ground truth: 3 channels, all identical: the colour is lost (one grey image copied three times) |
| Degraded input | **made from the ground truth** while training |
| The picture | not measurable |
| Operations | 6 functions recorded; their order: **fixed** |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 64 × 64 × 3 | 5 | -0.373 to 0.396 | 3 channels, all identical: the colour is lost (one grey image copied three times) |
| ground truth (`gt`) | 64 × 64 × 3 | 5 | -1 to 1 | 3 channels, all identical: the colour is lost (one grey image copied three times) |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

5 frame(s) per item; the same window in all 8 draws.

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

**not measurable**: no probe delivered a tile large enough, or a pattern fine enough, for a period to be read on both axes; nothing is claimed rather than something the measurement cannot support.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [64, 64] |  |  | no |
| [480, 640] | [64, 64] |  |  | no |
| [480, 480] | [64, 64] |  |  | no |
| [640, 480] | [64, 64] |  |  | no |
| [854, 480] | [64, 64] |  |  | no |

Item by item: no item delivered a readable pattern.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order. every draw realised the same order.

Order seen: `sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter`

<details><summary>The 6 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `blur` | 1.0 | 12 |
| `color_jitter` | 1.0 | 12 |
| `downsample` | 1.0 | 12 |
| `jpeg` | 1.0 | 12 |
| `noise` | 1.0 | 12 |
| `sharpen` | 1.0 | 12 |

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
| Requirements judged | MgfrOFR native degradation regime; no pre-computed branch declared; windowed temporal sampling; target transformation unspecified in the frozen corpus; fixed-probe operator-variation audit policy | where the requirements come from |
| Written on | 2026-11-03T14:24:59.680888+00:00 | date and time of the run, in universal time (UTC) |
| Project | /tmp/claude-1001/-home-laura/45c51082-565b-4b59-a489-041303b1129b/scratchpad/pristine/zMgfrOFR | the folder or repository of the project checked |
| Project version | 0302b90142d6bee69a6091790db621bfc031bf23 | git commit of the project: the exact version of its code |
| Project changed locally | false | true if the project's code had changes not saved in git |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |

## The computer it ran on

The versions of Python and of the packages that read the pictures. A computer with other versions may read some pictures differently.

|  |  |
|---|---|
| Python | 3.10.14 |
| system | Linux-7.0.0-38-generic-x86_64-desconocido-with-glibc2.43 |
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

# DDC report: TrainDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T15:06:02.679426+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.0 |

## Result: ✅ PASS

Every declared requirement was met. 4 checks: 4 PASS.

## Can these checks be trusted?

How DDC itself is validated, and what was run with this report.

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with, from the name of the data folder; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git 471d4cf1522d)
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
| ✅ PASS | `requirement:short_side` | 512 | [{"stored": "stream fixture", "delivered": [512, 512]}, {"stored": [480, 854], … | command line: resolution | short_side: declared 512 (command line: resolution); all 6 stored sizes delivered with shorter side 512 |
| ✅ PASS | `requirement:frames` | 10 | 10 | command line: nframes | frames: declared 10 (command line: nframes); 10 frame(s) per item |
| ✅ PASS | `follows:short_side` |  | [{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], … |  | command line: resolution changed to 256: the delivery follows |
| ✅ PASS | `follows:frames` |  | 5 |  | command line: nframes changed to 5: the delivery follows |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:short_side</code></summary>

1. **Requirement:** `512` — from `command line: resolution`
2. **What DDC ran and the rule it applied:** The shorter delivered side, for the stream fixture and the five content fixtures, must equal the declared value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [512, 512]}, {"stored": [480, 854], "delivered": [512, 910]}, {"stored": [480, 640], "delivered": [512, 682]}, {"stored": [480, 480], "delivered": [512, 512]}, {"stored": [640, 480], "delivered": [682, 512]}, {"stored": [854, 480], "delivered": [910, 512]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. short_side: declared 512 (command line: resolution); all 6 stored sizes delivered with shorter side 512
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 512,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        512,
        512
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        512,
        910
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        512,
        682
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        512,
        512
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        682,
        512
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        910,
        512
      ]
    }
  ],
  "source": "command line: resolution"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:frames</code></summary>

1. **Requirement:** `10` — from `command line: nframes`
2. **What DDC ran and the rule it applied:** Frame-window fixture (a clip whose frame i has every pixel at value i), 8 draws: the number of frames in each delivered item must equal the declared number.
3. **What DDC observed:** `10`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 10 (command line: nframes); 10 frame(s) per item
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 10,
  "observed": 10,
  "source": "command line: nframes"
}
```

</details>

<details><summary>✅ PASS · <code>follows:short_side</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 455]}, {"stored": [480, 640], "delivered": [256, 341]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [341, 256]}, {"stored": [854, 480], "delivered": [455, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. command line: resolution changed to 256: the delivery follows
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "requirement": "short_side",
  "setting": "command line: resolution",
  "from": 512,
  "to": 256,
  "expected": 256,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        256,
        256
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        256,
        455
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        256,
        341
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        256,
        256
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        341,
        256
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        455,
        256
      ]
    }
  ],
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>✅ PASS · <code>follows:frames</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `5`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. command line: nframes changed to 5: the delivery follows
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "requirement": "frames",
  "setting": "command line: nframes",
  "from": 10,
  "to": 5,
  "expected": 5,
  "observed": 5,
  "status": "PASS",
  "error": null
}
```

</details>

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 512 × 512 × 3 | 10 | [-1.0, 1.0] | 3 | False |
| ground truth (`gt`) | 512 × 512 × 3 | 10 | [-1.0, 1.0] | 3 | False |

### Frame window

10 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**rescale**: the content is rescaled by 1.066 and keeps its proportions.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [512, 910] | 1.0673 | 1.0667 | 0.0006 |  |
| [480, 640] | [512, 682] | 1.0633 | 1.0667 | 0.0031 |  |
| [480, 480] | [512, 512] | 1.0667 | 1.0667 | 0.0 |  |
| [640, 480] | [682, 512] | 1.0667 | 1.0656 | 0.001 |  |
| [854, 480] | [910, 512] | 1.0667 | 1.0684 | 0.0016 |  |

Item by item: every one of the 40 items read was delivered the same way: rescale.

### Operations

each of 7 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>44 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `dataset/load_dataset.py:TrainDataset.__getitem__` | 0.1 | 12 |
| `dataset/load_dataset.py:TrainDataset.__len__` | 0.1 | 12 |
| `dataset/load_dataset.py:TrainDataset._aug` | 3.0 | 12 |
| `dataset/load_dataset.py:TrainDataset.tokenize_captions` | 0.1 | 12 |
| `dataset/utils.py:create_random_shape_with_random_motion` | 0.1 | 12 |
| `dataset/utils.py:get_random_shape` | 0.1 | 12 |
| `dataset/utils.py:get_random_velocity` | 0.142 | 12 |
| `dataset/utils.py:random_accelerate` | 0.375 | 5 |
| `dataset/utils.py:random_move_control_points` | 0.375 | 5 |
| `decord.cpu` | 0.1 | 12 |
| `matplotlib.backend_bases.get_width_height` | 0.1 | 12 |
| `matplotlib.backends.backend_agg.draw` | 0.1 | 12 |
| `matplotlib.figure.add_subplot` | 0.1 | 12 |
| `matplotlib.pyplot.close` | 0.1 | 12 |
| `matplotlib.pyplot.figure` | 0.1 | 12 |
| `numpy.array` | 2.1 | 12 |
| `numpy.clip` | 0.75 | 5 |
| `numpy.core.multiarray.where` | 0.1 | 12 |
| `numpy.frombuffer` | 0.1 | 12 |
| `numpy.full` | 0.1 | 12 |
| `numpy.linspace` | 0.1 | 12 |
| `numpy.max` | 0.4 | 12 |
| `numpy.min` | 0.4 | 12 |
| `numpy.ndarray.astype` | 2.575 | 12 |
| `numpy.ndarray.reshape` | 0.1 | 12 |
| `numpy.random.mtrand.RandomState.normal` | 0.792 | 5 |
| `numpy.random.mtrand.RandomState.random` | 0.1 | 12 |
| `numpy.random.mtrand.RandomState.uniform` | 0.242 | 12 |
| `numpy.stack` | 0.1 | 12 |
| `numpy.zeros` | 0.475 | 12 |
| `PIL.Image.convert` | 0.475 | 12 |
| `PIL.Image.crop` | 0.1 | 12 |
| `PIL.Image.fromarray` | 3.675 | 12 |
| `PIL.Image.paste` | 0.475 | 12 |
| `PIL.Image.size` | 1.525 | 12 |
| `posixpath.join` | 0.1 | 12 |
| `random.randint` | 0.7 | 12 |
| `random.Random.random` | 0.2 | 12 |
| `random.uniform` | 0.1 | 12 |
| `torch.get_rng_state` | 0.1 | 12 |
| `torch.set_rng_state` | 3.0 | 12 |
| `torch.stack` | 0.3 | 12 |
| `torchvision.transforms.transforms.__call__` | 3.0 | 12 |
| `transformers.tokenization_utils_base.__call__` | 0.1 | 12 |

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
| python | 3.9.19 |
| platform | Linux-7.0.0-38-generic-x86_64-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.3.1 |
| torchvision | 0.18.1 |
| opencv-python | 4.9.0.80 |
| albumentations | None |
| scipy | 1.13.1 |
| Pillow | 10.4.0 |
| scikit-image | None |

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

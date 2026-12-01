# DDC report: TrainDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T15:01:25.315392+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.0 |

## Result: ➖ INCONCLUSIVE

No check passed. 0 checks: .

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

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.


## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 240 × 432 × 3 | 8 | [-1.0, 1.0] | 3 | False |
| ground truth (`gt`) | 240 × 432 × 3 | 8 | [-1.0, 1.0] | 3 | False |

### Frame window

8 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**reshape**: the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [240, 432] | 0.5069 | 0.5 | 0.0137 |  |
| [480, 640] | [240, 432] | 0.678 | 0.5 | 0.2625 |  |
| [480, 480] | [240, 432] | 0.9 | 0.5 | 0.4444 |  |
| [640, 480] | [240, 432] | 0.9 | 0.375 | 0.5833 |  |
| [854, 480] | [240, 432] | 0.9 | 0.2845 | 0.6839 |  |

Item by item: every one of the 40 items read arrives with the same proportions, so the loader imposes them: reshape (8 items whose source already had those proportions were only rescaled).

### Operations

each of 10 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>59 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `core/dataset.py:TrainDataset.__getitem__` | 0.125 | 12 |
| `core/dataset.py:TrainDataset.__len__` | 0.125 | 12 |
| `core/dataset.py:TrainDataset._sample_index` | 0.125 | 12 |
| `core/dataset.py:TrainDataset.load_item` | 0.125 | 12 |
| `core/utils.py:<listcomp>` | 0.177 | 12 |
| `core/utils.py:build_file_dict` | 1.0 | 12 |
| `core/utils.py:create_random_shape_with_random_motion` | 0.125 | 12 |
| `core/utils.py:get_random_shape` | 0.125 | 12 |
| `core/utils.py:get_random_velocity` | 0.167 | 12 |
| `core/utils.py:GroupRandomHorizontalFlip.__call__` | 0.125 | 12 |
| `core/utils.py:GroupRandomHorizontalFlip.__init__` | 0.125 | 12 |
| `core/utils.py:imread` | 1.0 | 12 |
| `core/utils.py:random_accelerate` | 1.625 | 4 |
| `core/utils.py:random_move_control_points` | 1.625 | 4 |
| `core/utils.py:Stack.__call__` | 0.25 | 12 |
| `core/utils.py:ToTorchFormatTensor.__call__` | 0.25 | 12 |
| `matplotlib.backend_bases.get_width_height` | 0.125 | 12 |
| `matplotlib.backends.backend_agg.draw` | 0.125 | 12 |
| `matplotlib.backends.backend_agg.tostring_rgb` | 0.125 | 12 |
| `matplotlib.figure.add_subplot` | 0.125 | 12 |
| `matplotlib.pyplot.close` | 0.125 | 12 |
| `numpy.array` | 0.125 | 12 |
| `numpy.core.overrides.amax` | 0.5 | 12 |
| `numpy.core.overrides.amin` | 0.5 | 12 |
| `numpy.core.overrides.clip` | 3.25 | 4 |
| `numpy.core.overrides.expand_dims` | 1.0 | 12 |
| `numpy.core.overrides.linspace` | 0.125 | 12 |
| `numpy.core.overrides.stack` | 0.375 | 12 |
| `numpy.core.overrides.where` | 0.125 | 12 |
| `numpy.frombuffer` | 0.125 | 12 |
| `numpy.full` | 0.125 | 12 |
| `numpy.ndarray.astype` | 1.875 | 12 |
| `numpy.ndarray.reshape` | 0.125 | 12 |
| `numpy.random.mtrand.RandomState.normal` | 3.292 | 4 |
| `numpy.random.mtrand.RandomState.random` | 0.125 | 12 |
| `numpy.random.mtrand.RandomState.uniform` | 0.292 | 12 |
| `numpy.zeros` | 1.75 | 12 |
| `PIL.Image.convert` | 2.75 | 12 |
| `PIL.Image.crop` | 0.125 | 12 |
| `PIL.Image.fromarray` | 1.875 | 12 |
| `PIL.Image.mode` | 0.25 | 12 |
| `PIL.Image.open` | 1.0 | 12 |
| `PIL.Image.paste` | 1.75 | 12 |
| `PIL.Image.resize` | 1.0 | 12 |
| `PIL.Image.size` | 5.25 | 12 |
| `PIL.Image.transpose` | 0.417 | 5 |
| `posixpath.join` | 1.0 | 12 |
| `random.randint` | 0.875 | 12 |
| `random.Random.random` | 0.125 | 12 |
| `random.sample` | 0.125 | 12 |
| `random.uniform` | 0.125 | 12 |
| `torch.from_numpy` | 0.25 | 12 |
| `torch.Tensor.contiguous` | 0.25 | 12 |
| `torch.Tensor.div` | 0.25 | 12 |
| `torch.Tensor.float` | 0.25 | 12 |
| `torch.Tensor.permute` | 0.25 | 12 |
| `torchvision.transforms.transforms.__call__` | 0.25 | 12 |
| `zipfile.namelist` | 1.0 | 12 |
| `zipfile.read` | 1.0 | 12 |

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
| python | 3.8.20 |
| platform | Linux-7.0.0-38-generic-x86_64-with-glibc2.17 |
| numpy | 1.24.3 |
| torch | 1.13.1 |
| torchvision | 0.14.1 |
| opencv-python | 4.10.0.84 |
| albumentations | None |
| scipy | 1.10.1 |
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

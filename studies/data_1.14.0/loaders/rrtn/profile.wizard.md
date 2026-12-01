# DDC report: Film_dataset_1

**Files:** [profile.wizard.json (the record)](profile.wizard.json) · [this loader's page](README.md)

|  |  |
|---|---|
| report written by | treatment_identity 1.17.0 |

## Can these checks be trusted?

How DDC itself is validated, and what was run with this report.

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with, from the name of the data folder; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git 471d4cf1522d)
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


## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 128 × 128 × 1 | 7 | [-0.427, 0.302] | 1 | None |
| ground truth (`gt`) | 128 × 128 × 1 | 7 | [-1.0, 1.0] | 1 | None |

### Frame window

7 frame(s) per item; 7 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 2 of 5 probes arrive rotated (by 90, 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [128, 128] | 1.0113 | 0.9862 | 0.0248 |  |
| [480, 640] | [128, 128] | 1.0024 | 0.9966 | 0.0057 | 90.0 |
| [480, 480] | [128, 128] | 1.0113 | 0.9862 | 0.0248 |  |
| [640, 480] | [128, 128] | 1.0024 | 0.9966 | 0.0057 | 90.0 |
| [854, 480] | [128, 128] | 1.0106 | 0.9882 | 0.0222 |  |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

each of 28 functions made its calls in the same order in every draw (recorded: every call of the project's code).

Order: **fixed**.

<details><summary>91 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `albumentations.core.transforms_interface.__call__` | 1.0 | 12 |
| `albumentations.core.validation.custom_init` | 1.0 | 12 |
| `math.cos` | 0.643 | 9 |
| `math.radians` | 0.643 | 9 |
| `math.sin` | 0.643 | 9 |
| `numpy.arange` | 0.833 | 5 |
| `numpy.array` | 10.548 | 12 |
| `numpy.clip` | 12.167 | 12 |
| `numpy.core.multiarray.dot` | 1.75 | 7 |
| `numpy.core.multiarray.where` | 0.679 | 12 |
| `numpy.dstack` | 1.0 | 12 |
| `numpy.expand_dims` | 3.0 | 12 |
| `numpy.hstack` | 0.214 | 3 |
| `numpy.linalg.linalg.inv` | 0.583 | 7 |
| `numpy.mean` | 0.679 | 12 |
| `numpy.meshgrid` | 0.417 | 5 |
| `numpy.nan_to_num` | 1.0 | 12 |
| `numpy.ndarray.astype` | 11.0 | 12 |
| `numpy.ndarray.max` | 0.417 | 5 |
| `numpy.ndarray.sum` | 0.417 | 5 |
| `numpy.ndarray.transpose` | 3.167 | 12 |
| `numpy.random.mtrand.RandomState.normal` | 1.0 | 12 |
| `numpy.random.mtrand.RandomState.permutation` | 0.143 | 12 |
| `numpy.random.mtrand.RandomState.rand` | 0.143 | 12 |
| `numpy.repeat` | 1.0 | 12 |
| `numpy.reshape` | 1.0 | 12 |
| `numpy.seterr` | 1.0 | 12 |
| `numpy.sum` | 1.226 | 11 |
| `numpy.zeros` | 0.583 | 7 |
| `os.walk` | 0.179 | 12 |
| `PIL.Image.convert` | 7.786 | 12 |
| `PIL.Image.crop` | 1.321 | 12 |
| `PIL.Image.filter` | 0.381 | 9 |
| `PIL.Image.fromarray` | 6.214 | 12 |
| `PIL.Image.open` | 1.786 | 12 |
| `PIL.Image.resize` | 2.786 | 12 |
| `PIL.Image.rotate` | 0.643 | 9 |
| `PIL.Image.save` | 1.0 | 12 |
| `PIL.Image.size` | 4.321 | 12 |
| `PIL.ImageEnhance.enhance` | 0.429 | 9 |
| `posix.listdir` | 0.143 | 12 |
| `posixpath.basename` | 0.143 | 12 |
| `posixpath.dirname` | 0.571 | 12 |
| `posixpath.join` | 1.143 | 12 |
| `random.choice` | 1.143 | 12 |
| `random.randint` | 5.667 | 12 |
| `random.Random.random` | 3.167 | 12 |
| `random.sample` | 3.464 | 12 |
| `random.uniform` | 5.179 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.stack` | 0.286 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:_compose_alpha` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:addition` | 0.452 | 10 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:multiply` | 0.357 | 10 |
| `VP_code/data/Data_Degradation/blend_modes/__init__.py:subtract` | 0.19 | 6 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:center_crop` | 0.643 | 9 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:moving_line_texture_generator` | 0.25 | 3 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:rotatedRectWithMaxArea` | 0.643 | 9 |
| `VP_code/data/Data_Degradation/texture_augmentation.py:texture_generator` | 0.75 | 9 |
| `VP_code/data/Data_Degradation/util.py:<listcomp>` | 0.143 | 12 |
| `VP_code/data/Data_Degradation/util.py:add_blur_fixed` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:add_sharpening` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:anisotropic_Gaussian` | 0.583 | 7 |
| `VP_code/data/Data_Degradation/util.py:color_jitter` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:degradation_v3` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:degradation_video_list_4_one_channel` | 0.143 | 12 |
| `VP_code/data/Data_Degradation/util.py:downsampling_artifact_v3_fixed` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:fspecial` | 0.417 | 5 |
| `VP_code/data/Data_Degradation/util.py:fspecial_gaussian` | 0.417 | 5 |
| `VP_code/data/Data_Degradation/util.py:gaussian_noise_artifact_v2` | 0.536 | 12 |
| `VP_code/data/Data_Degradation/util.py:getfilelist` | 0.143 | 12 |
| `VP_code/data/Data_Degradation/util.py:getfilelist_001` | 0.036 | 3 |
| `VP_code/data/Data_Degradation/util.py:gm_blur_kernel` | 0.583 | 7 |
| `VP_code/data/Data_Degradation/util.py:jpeg_artifact_v2` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:moving_line_texture_blending` | 0.25 | 3 |
| `VP_code/data/Data_Degradation/util.py:np_to_pil` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:pil_to_np` | 1.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:random_scaling` | 2.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:speckle_noise_artifact_v2` | 0.464 | 12 |
| `VP_code/data/Data_Degradation/util.py:texture_blending` | 0.75 | 9 |
| `VP_code/data/Data_Degradation/util.py:transfer_1` | 2.0 | 12 |
| `VP_code/data/Data_Degradation/util.py:transfer_2` | 1.0 | 12 |
| `VP_code/data/dataset.py:Film_dataset_1.__getitem__` | 0.143 | 12 |
| `VP_code/data/dataset.py:Film_dataset_1.__len__` | 0.143 | 12 |
| `VP_code/utils/data_util.py:<listcomp>` | 0.571 | 12 |
| `VP_code/utils/data_util.py:_augment` | 2.0 | 12 |
| `VP_code/utils/data_util.py:_totensor` | 2.0 | 12 |
| `VP_code/utils/data_util.py:augment` | 0.143 | 12 |
| `VP_code/utils/data_util.py:img2tensor` | 0.143 | 12 |
| `VP_code/utils/data_util.py:paired_random_crop` | 0.143 | 12 |

</details>

### True/false settings switched (wizard)

{"delivery repeats under the fixed seed": false}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `configs/rrtn.yaml: datasets.train.is_train` | True → False | changes the delivery | frames: 7 → 100; window: 7 → 1; target shape: [128, 128, 1] → [368, 368, 1]; input shape: [128, 128, 1] → [368, 368, 1]; content: crop → rescale; rotated probes: 2 → 0 |
| `configs/rrtn.yaml: datasets.train.random_reverse` | False → True | changes the delivery | window: 7 → 8; rotated probes: 2 → 1 |
| `configs/rrtn.yaml: datasets.train.use_flip` | True → False | changes the delivery | window: 7 → 6; rotated probes: 2 → 3 |
| `configs/rrtn.yaml: datasets.train.use_shuffle` | None → None | not switched |  |
| `configs/rrtn.yaml: datasets.train.normalizing` | True → False | changes nothing the profile measures |  |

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

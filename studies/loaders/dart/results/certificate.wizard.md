# DDC report: VideoFrameSequenceDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](../README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T15:11:24.558559+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.0 |

## Result: ✅ PASS

Every declared requirement was met. 4 checks: 4 PASS.

## Can these checks be trusted?

How DDC itself is validated, and what was run with this report.

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git a41fdc960965, modified)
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
| ✅ PASS | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], … | configs/train.yaml: data.crop_size | patch: declared 256 (configs/train.yaml: data.crop_size); all 6 stored sizes delivered as [256, 256] |
| ✅ PASS | `requirement:frames` | 7 | 7 | configs/train.yaml: data.num_frames | frames: declared 7 (configs/train.yaml: data.num_frames); 7 frame(s) per item |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], … |  | configs/train.yaml: data.crop_size changed to 128: the delivery follows |
| ✅ PASS | `follows:frames` |  | 3 |  | configs/train.yaml: data.num_frames changed to 3: the delivery follows |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>✅ PASS · <code>requirement:patch</code></summary>

1. **Requirement:** `256` — from `configs/train.yaml: data.crop_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 256]}, {"stored": [480, 640], "delivered": [256, 256]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [256, 256]}, {"stored": [854, 480], "delivered": [256, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared 256 (configs/train.yaml: data.crop_size); all 6 stored sizes delivered as [256, 256]
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 256,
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
        256
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        256,
        256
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
        256,
        256
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        256,
        256
      ]
    }
  ],
  "source": "configs/train.yaml: data.crop_size"
}
```

</details>

<details><summary>✅ PASS · <code>requirement:frames</code></summary>

1. **Requirement:** `7` — from `configs/train.yaml: data.num_frames`
2. **What DDC ran and the rule it applied:** Frame-window fixture (a clip whose frame i has every pixel at value i), 8 draws: the number of frames in each delivered item must equal the declared number.
3. **What DDC observed:** `7`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 7 (configs/train.yaml: data.num_frames); 7 frame(s) per item
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 7,
  "observed": 7,
  "source": "configs/train.yaml: data.num_frames"
}
```

</details>

<details><summary>✅ PASS · <code>follows:patch</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/train.yaml: data.crop_size changed to 128: the delivery follows
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

```json
{
  "requirement": "patch",
  "setting": "configs/train.yaml: data.crop_size",
  "from": 256,
  "to": 128,
  "expected": 128,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        128,
        128
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        128,
        128
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        128,
        128
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        128,
        128
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        128,
        128
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        128,
        128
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
3. **What DDC observed:** `3`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/train.yaml: data.num_frames changed to 3: the delivery follows
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

```json
{
  "requirement": "frames",
  "setting": "configs/train.yaml: data.num_frames",
  "from": 7,
  "to": 3,
  "expected": 3,
  "observed": 3,
  "status": "PASS",
  "error": null
}
```

</details>

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 256 × 256 × 3 | 7 | [-0.365, 0.906] | 3 | True |
| ground truth (`gt`) | 256 × 256 × 3 | 7 | [-1.0, 1.0] | 3 | True |

### Frame window

7 frame(s) per item; 8 distinct windows over 8 draws.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 1 of 5 probes arrive rotated (by 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0108 | 0.9871 | 0.0235 |  |
| [480, 640] | [256, 256] | 1.0107 | 0.9864 | 0.024 |  |
| [480, 480] | [256, 256] | 1.0106 | 0.9871 | 0.0233 |  |
| [640, 480] | [256, 256] | 1.0024 | 0.9966 | 0.0058 | 90.0 |
| [854, 480] | [256, 256] | 1.0108 | 0.9876 | 0.0229 |  |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

the calls made by 6 of 51 functions ran in different orders: absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.apply_to_mask, absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.distort, absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.rebuild, absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.apply_to_mask, absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.distort, absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.rebuild (recorded: every call of the project's code).

Order: **random**.

Functions whose calls changed order between draws: `{"absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.apply_to_mask": {"pairs": 61, "example": ["absolute_degradation/distortions/steps/abstract_distort_step.py:DownsampleStep.was_applied_last_call", "absolute_degradation/distortions/steps/abstract_distort_step.py:FilmGrainStep.was_applied_last_call"], "calls": ["absolute_degradation/distortions/steps/abstract_distort_step.py:XAxisMotionStep.was_applied_last_call", "absolute_degradation/distortions/steps/motion_step.py:XAxisMotionStep.apply_to_mask", "absolute_degradation/distortions/steps/abstract_distort_step.py:Downsa…`

<details><summary>188 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `absolute_degradation/distortions/degradation_pipeline.py:DegradationPipeline.__call__` | 0.143 | 12 |
| `absolute_degradation/distortions/degradation_pipeline.py:DegradationPipeline.sample_degradation_degree` | 0.143 | 12 |
| `absolute_degradation/distortions/noise_blur.py:anisotropic_Gaussian` | 1.762 | 9 |
| `absolute_degradation/distortions/noise_blur.py:fspecial_gaussian` | 1.238 | 8 |
| `absolute_degradation/distortions/noise_blur.py:gm_blur_kernel` | 1.762 | 9 |
| `absolute_degradation/distortions/noise_type.py:all_types` | 0.286 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:ArtifactsDistortStep.__call__` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:ColorJitterStep.__call__` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:ColorJitterStep.was_applied_last_call` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:ComposeDistortStep.__call__` | 2.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:ComposeDistortStep.was_applied_last_call` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:ComposeNegativeStep.__call__` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:ComposeNegativeStep.was_applied_last_call` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:CropStep.__call__` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:DownsampleStep.__call__` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:DownsampleStep.was_applied_last_call` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:FilmGrainStep.__call__` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:FilmGrainStep.was_applied_last_call` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:FixedBlurDistortStep.__call__` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:FixedBlurDistortStep.was_applied_last_call` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:GammaCorrectionStep.__call__` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:GammaCorrectionStep.was_applied_last_call` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:GroundTruthSharpenStep.__call__` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:GroundTruthSharpenStep.was_applied_last_call` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:JpegStep.__call__` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:JpegStep.was_applied_last_call` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:QuantizationStep.__call__` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:QuantizationStep.was_applied_last_call` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:SizeMatchingStep.__call__` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:SizeMatchingStep.was_applied_last_call` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:XAxisMotionStep.__call__` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:XAxisMotionStep.was_applied_last_call` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:YAxisMotionStep.__call__` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/abstract_distort_step.py:YAxisMotionStep.was_applied_last_call` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/artifacts_step.py:ArtifactsDistortStep._make_texture_slot` | 1.369 | 12 |
| `absolute_degradation/distortions/steps/artifacts_step.py:ArtifactsDistortStep._refresh_expired_slots` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/artifacts_step.py:ArtifactsDistortStep.distort` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/artifacts_step.py:ArtifactsDistortStep.rebuild` | 0.143 | 12 |
| `absolute_degradation/distortions/steps/blur_step.py:FixedBlurDistortStep._get_anisotropic_gaussian_kernel` | 1.762 | 9 |
| `absolute_degradation/distortions/steps/blur_step.py:FixedBlurDistortStep._get_isotropic_gaussian_kernel` | 1.238 | 8 |
| `absolute_degradation/distortions/steps/blur_step.py:FixedBlurDistortStep.apply_to_mask` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/blur_step.py:FixedBlurDistortStep.distort` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/blur_step.py:FixedBlurDistortStep.rebuild` | 0.286 | 12 |
| `absolute_degradation/distortions/steps/color_jitter_step.py:ColorJitterStep.distort` | 0.476 | 12 |
| `absolute_degradation/distortions/steps/color_jitter_step.py:ColorJitterStep.rebuild` | 0.143 | 12 |
| `absolute_degradation/distortions/steps/compose_negative_step.py:ComposeNegativeStep.distort` | 0.5 | 12 |
| `absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.apply_to_mask` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.distort` | 2.0 | 12 |
| `absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.rebuild` | 0.286 | 12 |
| `absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.apply_to_mask` | 0.5 | 12 |
| `absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.distort` | 0.5 | 12 |
| `absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.rebuild` | 0.143 | 12 |
| `absolute_degradation/distortions/steps/crop_step.py:CropStep._resolve_coords` | 0.143 | 12 |
| `absolute_degradation/distortions/steps/crop_step.py:CropStep.distort` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/crop_step.py:CropStep.rebuild` | 0.143 | 12 |
| `absolute_degradation/distortions/steps/downsample_step.py:DownsampleStep.apply_to_mask` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/downsample_step.py:DownsampleStep.distort` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/downsample_step.py:DownsampleStep.rebuild` | 0.286 | 12 |
| `absolute_degradation/distortions/steps/downsample_step.py:DownsampleStep.scale_factor` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/film_gain_step.py:FilmGrainStep._apply_film_grain` | 0.774 | 10 |
| `absolute_degradation/distortions/steps/film_gain_step.py:FilmGrainStep._apply_gaussian_noise` | 0.357 | 4 |
| `absolute_degradation/distortions/steps/film_gain_step.py:FilmGrainStep._apply_speckle_noise` | 0.369 | 5 |
| `absolute_degradation/distortions/steps/film_gain_step.py:FilmGrainStep.distort` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/film_gain_step.py:FilmGrainStep.noise_std` | 0.726 | 8 |
| `absolute_degradation/distortions/steps/film_gain_step.py:FilmGrainStep.rebuild` | 0.286 | 12 |
| `absolute_degradation/distortions/steps/gamma_correction_step.py:GammaCorrectionStep.distort` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/gamma_correction_step.py:GammaCorrectionStep.gamma` | 1.5 | 12 |
| `absolute_degradation/distortions/steps/gamma_correction_step.py:GammaCorrectionStep.rebuild` | 0.286 | 12 |
| `absolute_degradation/distortions/steps/ground_truth_sharpen_step.py:_add_sharpening` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/ground_truth_sharpen_step.py:GroundTruthSharpenStep.distort` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/ground_truth_sharpen_step.py:GroundTruthSharpenStep.rebuild` | 0.143 | 12 |
| `absolute_degradation/distortions/steps/jpeg_step.py:JpegStep._sample_quality_for_frame` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/jpeg_step.py:JpegStep.apply_to_mask` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/jpeg_step.py:JpegStep.distort` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/jpeg_step.py:JpegStep.rebuild` | 0.143 | 12 |
| `absolute_degradation/distortions/steps/motion_step.py:_scale_crop` | 2.0 | 12 |
| `absolute_degradation/distortions/steps/motion_step.py:XAxisMotionStep.apply_to_mask` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/motion_step.py:XAxisMotionStep.distort` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/motion_step.py:XAxisMotionStep.get_shift` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/motion_step.py:XAxisMotionStep.rebuild` | 0.143 | 12 |
| `absolute_degradation/distortions/steps/motion_step.py:YAxisMotionStep.apply_to_mask` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/motion_step.py:YAxisMotionStep.distort` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/motion_step.py:YAxisMotionStep.get_shift` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/motion_step.py:YAxisMotionStep.get_theta` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/motion_step.py:YAxisMotionStep.rebuild` | 0.143 | 12 |
| `absolute_degradation/distortions/steps/quantization_step.py:QuantizationStep.distort` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/quantization_step.py:QuantizationStep.rebuild` | 0.143 | 12 |
| `absolute_degradation/distortions/steps/size_matching_step.py:SizeMatchingStep.apply_to_mask` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/size_matching_step.py:SizeMatchingStep.distort` | 1.0 | 12 |
| `absolute_degradation/distortions/steps/size_matching_step.py:SizeMatchingStep.rebuild` | 0.143 | 12 |
| `absolute_degradation/scratches/film_scratch_generator.py:FilmScratchGenerator._create_scratch_instance` | 0.107 | 3 |
| `absolute_degradation/scratches/film_scratch_generator.py:FilmScratchGenerator._generate_spatial_path` | 0.5 | 3 |
| `absolute_degradation/scratches/film_scratch_generator.py:FilmScratchGenerator._generate_temporal_drift` | 0.214 | 3 |
| `absolute_degradation/scratches/film_scratch_generator.py:FilmScratchGenerator._get_noise_slice` | 1.893 | 3 |
| `absolute_degradation/scratches/film_scratch_generator.py:FilmScratchGenerator._reset_noise_buffer` | 0.036 | 3 |
| `absolute_degradation/scratches/film_scratch_generator.py:FilmScratchGenerator.apply_vertical_scratches` | 0.143 | 12 |
| `absolute_degradation/textures/blending/blend_mode.py:random_mode` | 0.857 | 12 |
| `absolute_degradation/textures/blending/blend_models.py:_compose_alpha` | 1.917 | 12 |
| `absolute_degradation/textures/blending/blend_models.py:addition` | 0.821 | 12 |
| `absolute_degradation/textures/blending/blend_models.py:multiply` | 0.69 | 12 |
| `absolute_degradation/textures/blending/blend_models.py:subtract` | 0.405 | 9 |
| `absolute_degradation/textures/blending/texture_blender.py:apply_blending` | 1.917 | 12 |
| `absolute_degradation/textures/blending/texture_blender.py:moving_line_texture_blending` | 0.5 | 6 |
| `absolute_degradation/textures/blending/texture_blender.py:texture_blending` | 1.417 | 12 |
| `absolute_degradation/textures/texture.py:Texture.__init__` | 1.44 | 12 |
| `absolute_degradation/textures/texture.py:Texture._load_texture` | 1.44 | 12 |
| `absolute_degradation/textures/texture.py:Texture.copy` | 1.869 | 12 |
| `absolute_degradation/textures/texture.py:Texture.crop` | 0.071 | 6 |
| `absolute_degradation/textures/texture.py:Texture.image_to_rgba` | 1.917 | 12 |
| `absolute_degradation/textures/texture.py:Texture.resize` | 0.071 | 6 |
| `absolute_degradation/textures/texture.py:Texture.resolution` | 0.071 | 6 |
| `absolute_degradation/textures/texture.py:Texture.should_erode` | 1.369 | 12 |
| `absolute_degradation/textures/texture.py:Texture.should_skip_resize` | 1.095 | 12 |
| `absolute_degradation/textures/texture_augmentation.py:center_crop` | 1.095 | 12 |
| `absolute_degradation/textures/texture_augmentation.py:enhance_contrast_pil_like` | 0.845 | 12 |
| `absolute_degradation/textures/texture_augmentation.py:ensure_min_size` | 2.464 | 12 |
| `absolute_degradation/textures/texture_augmentation.py:moving_line_texture_generator` | 0.5 | 6 |
| `absolute_degradation/textures/texture_augmentation.py:offset_crop` | 1.702 | 12 |
| `absolute_degradation/textures/texture_augmentation.py:resize` | 0.405 | 12 |
| `absolute_degradation/textures/texture_augmentation.py:rotate` | 1.095 | 12 |
| `absolute_degradation/textures/texture_augmentation.py:rotated_rect_with_max_area` | 1.095 | 12 |
| `absolute_degradation/textures/texture_augmentation.py:texture_generator` | 1.369 | 12 |
| `absolute_degradation/textures/texture_type.py:from_path` | 1.44 | 12 |
| `absolute_degradation/utils/image_utils.py:rgb2gray` | 1.0 | 12 |
| `absolute_degradation/utils/io_utils.py:read_texture` | 1.44 | 12 |
| `albumentations.core.composition.__call__` | 0.143 | 12 |
| `albumentations.core.transforms_interface.__call__` | 0.476 | 12 |
| `copy.deepcopy` | 1.869 | 12 |
| `enum.<genexpr>` | 4.857 | 12 |
| `math.ceil` | 0.667 | 11 |
| `math.cos` | 1.095 | 12 |
| `math.radians` | 1.095 | 12 |
| `math.sin` | 1.095 | 12 |
| `numpy.all` | 1.917 | 12 |
| `numpy.arange` | 6.714 | 12 |
| `numpy.array` | 3.952 | 10 |
| `numpy.asarray` | 0.262 | 12 |
| `numpy.ascontiguousarray` | 0.429 | 12 |
| `numpy.clip` | 31.464 | 12 |
| `numpy.convolve` | 0.393 | 3 |
| `numpy.cumsum` | 0.5 | 3 |
| `numpy.dstack` | 1.917 | 12 |
| `numpy.eye` | 1.762 | 9 |
| `numpy.linspace` | 0.321 | 3 |
| `numpy.max` | 0.5 | 3 |
| `numpy.mean` | 2.762 | 12 |
| `numpy.meshgrid` | 3.0 | 12 |
| `numpy.min` | 0.5 | 3 |
| `numpy.nan_to_num` | 1.917 | 12 |
| `numpy.ndarray.astype` | 34.429 | 12 |
| `numpy.ndarray.clip` | 6.405 | 12 |
| `numpy.ndarray.copy` | 6.012 | 12 |
| `numpy.ndarray.fill` | 0.25 | 3 |
| `numpy.ndarray.max` | 2.512 | 11 |
| `numpy.ndarray.mean` | 0.774 | 10 |
| `numpy.ndarray.min` | 1.774 | 10 |
| `numpy.ndarray.std` | 0.774 | 10 |
| `numpy.ndarray.sum` | 1.238 | 8 |
| `numpy.ndarray.transpose` | 0.286 | 12 |
| `numpy.ones` | 0.512 | 8 |
| `numpy.repeat` | 1.917 | 12 |
| `numpy.reshape` | 1.917 | 12 |
| `numpy.roll` | 1.202 | 12 |
| `numpy.seterr` | 1.917 | 12 |
| `numpy.stack` | 2.19 | 12 |
| `numpy.sum` | 1.762 | 9 |
| `numpy.zeros` | 1.786 | 12 |
| `pathlib.exists` | 1.44 | 12 |
| `pathlib.name` | 6.143 | 12 |
| `pathlib.parent` | 6.286 | 12 |
| `pathlib.relative_to` | 0.143 | 12 |
| `random.choice` | 5.083 | 12 |
| `random.choices` | 0.429 | 12 |
| `random.randint` | 4.357 | 12 |
| `random.Random.random` | 1.714 | 12 |
| `random.shuffle` | 0.286 | 12 |
| `random.uniform` | 10.286 | 12 |
| `src/data/degradation_connector.py:_grayscale_to_desired_channels` | 2.0 | 12 |
| `src/data/degradation_connector.py:_to_desired_channels` | 2.0 | 12 |
| `src/data/degradation_connector.py:_to_float_mask_2d` | 1.0 | 12 |
| `src/data/degradation_connector.py:_to_grayscale_stream` | 0.143 | 12 |
| `src/data/degradation_connector.py:OnlineDegradationFn.__call__` | 0.143 | 12 |
| `src/data/utils.py:load_rgb` | 1.0 | 12 |
| `src/data/video_frame_sequence_dataset.py:VideoFrameSequenceDataset.__getitem__` | 0.143 | 12 |
| `src/data/video_frame_sequence_dataset.py:VideoFrameSequenceDataset.__len__` | 0.143 | 12 |
| `src/data/video_frame_sequence_dataset.py:VideoFrameSequenceDataset._get_frame` | 1.0 | 12 |
| `src/data/video_frame_sequence_dataset.py:VideoFrameSequenceDataset._load_frame` | 1.0 | 12 |
| `torch.from_numpy` | 0.429 | 12 |

</details>

### True/false settings switched (wizard)

{"delivery repeats under the fixed seed": false}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `configs/train.yaml: data.preload` | False → True | not observable: with this value the dataset loaded its data when it was built | frames: 7 → ; window: 8 → ; target shape: [256, 256, 3] → ; input shape: [256, 256, 3] → ; content: crop → ; rotated probes: 1 → 0; input: manufactures its input →  |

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
| python | 3.12.5 |
| platform | Linux-7.0.0-38-generic-x86_64-with-glibc2.43 |
| numpy | 2.3.4 |
| torch | 2.9.0+cu126 |
| torchvision | 0.24.0+cu126 |
| opencv-python | 4.11.0.86 |
| albumentations | 2.0.8 |
| scipy | 1.16.2 |
| Pillow | 13.0.0 |
| scikit-image | 0.26.0 |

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

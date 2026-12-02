# DDC report: VideoFrameSequenceDataset

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ✅ PASS

Every declared requirement was met. 4 checks: 4 PASS.

## This run

- **DDC that wrote the record:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got different data (fingerprints `7a551cb7dbe2c9d9` and `aac9c5f39344ef39`): something in the loader draws at random outside the generators DDC fixes. The loader called albumentations, a library that keeps a random generator of its own: the probable cause. What depends on chance may change from one run to another; run again to confirm such a verdict.

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `1e79d67f5d7e13d7` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ✅ PASS | Size of the delivered ground truth | 256 | all 6 stored sizes delivered as [256, 256] | configs/train.yaml: data.crop_size |
| ✅ PASS | Frames per item | 7 | 7 frames per item | configs/train.yaml: data.num_frames |
| ✅ PASS | Follows a change of the configuration: size of the delivered ground truth | the delivery follows the change | configs/train.yaml: data.crop_size changed to 128: the delivery follows | — |
| ✅ PASS | Follows a change of the configuration: frames per item | the delivery follows the change | configs/train.yaml: data.num_frames changed to 3: the delivery follows | — |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>✅ PASS · Size of the delivered ground truth</summary>

Name in the record and in the CSV: `requirement:patch`.

1. **Requirement:** `256` — from `configs/train.yaml: data.crop_size`
2. **What DDC did, and how it decided:** DDC stores pictures of six sizes (a 512 x 512 square and five of other proportions) and measures the ground truth that comes back: PASS if all six have this size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 256]}, {"stored": [480, 640], "delivered": [256, 256]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [256, 256]}, {"stored": [854, 480], "delivered": [256, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared 256 (configs/train.yaml: data.crop_size); all 6 stored sizes delivered as [256, 256]
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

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

<details><summary>✅ PASS · Frames per item</summary>

Name in the record and in the CSV: `requirement:frames`.

1. **Requirement:** `7` — from `configs/train.yaml: data.num_frames`
2. **What DDC did, and how it decided:** DDC stores a clip in which every pixel of frame i has the value i, asks the loader for items and counts the frames in each: PASS if each item has this many.
3. **What DDC observed:** `7`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 7 (configs/train.yaml: data.num_frames); 7 frame(s) per item
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 7,
  "observed": 7,
  "source": "configs/train.yaml: data.num_frames"
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: size of the delivered ground truth</summary>

Name in the record and in the CSV: `follows:patch`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/train.yaml: data.crop_size changed to 128: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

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

<details><summary>✅ PASS · Follows a change of the configuration: frames per item</summary>

Name in the record and in the CSV: `follows:frames`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `3`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. configs/train.yaml: data.num_frames changed to 3: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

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

### In short

|  | What DDC found |
|---|---|
| Frames per item | **7** |
| Same frames every time? | **no**: 8 different windows in 8 items: the window moves |
| Size of one frame | input 256 × 256; ground truth 256 × 256 |
| Values (from a pure black and a pure white) | input from -0.365 to 0.906; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 3 channels, all identical: the colour is lost (one grey image copied three times); ground truth: 3 channels, all identical: the colour is lost (one grey image copied three times) |
| Degraded input | **made from the ground truth** while training |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 1 of 5 pictures arrived turned |
| Operations | 188 functions recorded; their order: **random** |
| Same items twice, same seed | **different** (probable cause: albumentations): what depends on chance may change between runs |
| True/false settings switched | 1; 0 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 256 × 256 × 3 | 7 | -0.365 to 0.906 | 3 channels, all identical: the colour is lost (one grey image copied three times) |
| ground truth (`gt`) | 256 × 256 × 3 | 7 | -1 to 1 | 3 channels, all identical: the colour is lost (one grey image copied three times) |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

7 frame(s) per item; 8 distinct windows over 8 draws.

| Item | Frames delivered |
|---|---|
| 1 | frames 0, 0, 1, 2, 3, 4, 5 |
| 2 | frames 0–6 |
| 3 | frames 1–7 |
| 4 | frames 2–8 |
| 5 | frames 3–9 |
| 6 | frames 4–10 |
| 7 | frames 5–11 |
| 8 | frames 6–12 |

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 1 of 5 probes arrive rotated (by 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0108 | 0.9871 | no |
| [480, 640] | [256, 256] | 1.0107 | 0.9864 | no |
| [480, 480] | [256, 256] | 1.0106 | 0.9871 | no |
| [640, 480] | [256, 256] | 1.0113 | 0.9862 | no |
| [854, 480] | [256, 256] | 1.0024 | 0.9966 | 90° |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). the calls made by 6 of 51 functions ran in different orders: absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.apply_to_mask, absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.distort, absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.rebuild, absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.apply_to_mask, absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.distort, absolute_degradation/distortions/steps/compose_step.py:ComposeNegativeStep.rebuild.

Order: **random**.

Functions whose calls changed order between items: `{"absolute_degradation/distortions/steps/compose_step.py:ComposeDistortStep.apply_to_mask": {"pairs": 61, "example": ["absolute_degradation/distortions/steps/abstract_distort_step.py:DownsampleStep.was_applied_last_call", "absolute_degradation/distortions/steps/abstract_distort_step.py:FilmGrainStep.was_applied_last_call"], "calls": ["absolute_degradation/distortions/steps/abstract_distort_step.py:XAxisMotionStep.was_applied_last_call", "absolute_degradation/distortions/steps/motion_step.py:XAxisMotionStep.apply_to_mask", "absolute_degradation/distortions/steps/abstract_distort_step.py:Downsa…`

<details><summary>The 188 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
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

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. The loader does not deliver the same thing twice with the same seed, so a change below may not be caused by the switch. A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `configs/train.yaml: data.preload` | False → True | not observable: with this value the dataset loaded its data when it was built | frames per item: 7 → nothing delivered; frames per item, read on the window clip: 8 → nothing delivered; size of the ground truth: [256, 256, 3] → nothing delivered; size of the input: [256, 256, 3] … |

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
| Requirements judged | the requirements of the project's configuration | where the requirements come from |
| Written on | 2026-12-02T14:18:23.961934+00:00 | date and time of the run, in universal time (UTC) |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |
| Note 1 | command: python -m treatment_identity.wizard --cwd /path/to/zDART/repo --answers /home/laura/02ImproveData/gith… | the command that wrote this record |
| Note 2 | run from: /path/to/zDART/repo | the folder it was run from |

## The computer it ran on

The versions of Python and of the packages that read the pictures. A computer with other versions may read some pictures differently.

|  |  |
|---|---|
| Python | 3.12.5 |
| system | Linux-7.0.0-38-generic-x86_64-with-glibc2.43 |
| numpy | 2.3.4 |
| torch | 2.9.0+cu126 |
| torchvision | 0.24.0+cu126 |
| opencv-python | 4.11.0.86 |
| albumentations | 2.0.8 |
| scipy | 1.16.2 |
| Pillow | 13.0.0 |
| scikit-image | 0.26.0 |
| treatment-identity | 1.17.1 (git 8885765c2a95) |

## How to run this again

From the folder `/path/to/zDART/repo`:

```bash
python -m treatment_identity.wizard --cwd /path/to/zDART/repo --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/dart/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/dart/results/rerun_1.17.1/wizard --follow-config -- python scripts/train.py +trainer.num_sanity_val_steps=0 '~logger'
```

With the same version of DDC: `pip install "git+https://github.com/uselessai/treatment-identity.git@v1.17.1"`.
Every command has `--help` with examples (`python -m treatment_identity --help`).

## How to read the statuses

| Status | Meaning |
|---|---|
| ✅ PASS | the delivery met the declared requirement |
| ❌ FAIL | the delivery contradicts the declared requirement |
| ⚠️ UNDECL | no requirement was declared: the observation is reported without a verdict |
| ➖ N/A | the contract states that this check does not apply to this loader |
| ⏭️ SKIP | a requirement was declared, but DDC could not obtain the observation it needs |

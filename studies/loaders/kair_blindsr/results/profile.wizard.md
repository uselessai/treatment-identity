# DDC report: DatasetBlindSR

**Files:** [profile.wizard.json (the record)](profile.wizard.json) · [this loader's page](../README.md)

|  |  |
|---|---|
| report written by | treatment_identity 1.17.0 |

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.0 (git bce58e162ed5)

## What the loader delivered (profile)

### Streams: what the model receives

| Stream | One frame (H × W × C) | Frames per item | Value range | Channels | Identical channels |
|---|---|---|---|---|---|
| input (`lq`) | 72 × 72 × 3 | 1 | [0.137, 0.871] | 3 | False |
| ground truth (`gt`) | 288 × 288 × 3 | 1 | [0.0, 1.0] | 3 | False |

### Frame window

the delivered frames carry no recoverable index.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees).

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [288, 288] | 1.0 | 0.9939 | 0.0061 |  |
| [480, 640] | [288, 288] | 1.0 | 0.9985 | 0.0015 | 90.0 |
| [480, 480] | [288, 288] | 1.0 | 0.9939 | 0.0061 |  |
| [640, 480] | [288, 288] | 1.0 | 0.9985 | 0.0015 | 90.0 |
| [854, 480] | [288, 288] | 1.0 | 0.9985 | 0.0015 | 90.0 |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

the calls made by 1 of 11 functions ran in different orders: utils/utils_blindsr.py:degradation_bsrgan (recorded: every call of the project's code).

Order: **random**.

Functions whose calls changed order between draws: `{"utils/utils_blindsr.py:degradation_bsrgan": {"pairs": 5, "example": ["numpy.expand_dims", "utils/utils_blindsr.py:add_Gaussian_noise"], "calls": ["random.sample", "utils/utils_blindsr.py:add_Gaussian_noise", "random.uniform", "utils/utils_blindsr.py:fspecial", "utils/utils_blindsr.py:shift_pixel", "numpy.ndarray.sum", "numpy.expand_dims", "random.choice", "utils/utils_blindsr.py:random_crop"]}}`

<details><summary>55 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `data/dataset_blindsr.py:DatasetBlindSR.__getitem__` | 1.0 | 12 |
| `data/dataset_blindsr.py:DatasetBlindSR.__len__` | 1.0 | 12 |
| `numpy.allclose` | 0.167 | 2 |
| `numpy.arange` | 2.667 | 10 |
| `numpy.array` | 4.667 | 10 |
| `numpy.ascontiguousarray` | 2.0 | 12 |
| `numpy.clip` | 3.583 | 12 |
| `numpy.core.multiarray.dot` | 4.167 | 11 |
| `numpy.diag` | 0.167 | 2 |
| `numpy.expand_dims` | 2.25 | 12 |
| `numpy.flipud` | 0.333 | 4 |
| `numpy.linalg.linalg.inv` | 1.167 | 10 |
| `numpy.linalg.linalg.svd` | 0.167 | 2 |
| `numpy.meshgrid` | 1.083 | 10 |
| `numpy.ndarray.astype` | 1.0 | 12 |
| `numpy.ndarray.clip` | 1.917 | 12 |
| `numpy.ndarray.copy` | 2.0 | 12 |
| `numpy.ndarray.max` | 1.083 | 10 |
| `numpy.ndarray.round` | 1.917 | 12 |
| `numpy.ndarray.sum` | 1.333 | 10 |
| `numpy.prod` | 1.0 | 12 |
| `numpy.random.mtrand.RandomState.multivariate_normal` | 0.167 | 2 |
| `numpy.random.mtrand.RandomState.normal` | 0.833 | 10 |
| `numpy.random.mtrand.RandomState.rand` | 1.417 | 12 |
| `numpy.random.mtrand.RandomState.randint` | 1.0 | 12 |
| `numpy.rot90` | 0.667 | 8 |
| `numpy.sum` | 1.167 | 10 |
| `numpy.tile` | 1.0 | 12 |
| `numpy.transpose` | 0.167 | 2 |
| `numpy.zeros` | 1.167 | 10 |
| `posixpath.basename` | 1.0 | 12 |
| `posixpath.splitext` | 1.0 | 12 |
| `random.choice` | 1.833 | 12 |
| `random.randint` | 9.917 | 12 |
| `random.Random.random` | 10.333 | 12 |
| `random.sample` | 1.0 | 12 |
| `random.uniform` | 1.0 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |
| `torch.Tensor.permute` | 2.0 | 12 |
| `utils/utils_blindsr.py:add_blur` | 2.0 | 12 |
| `utils/utils_blindsr.py:add_Gaussian_noise` | 1.0 | 12 |
| `utils/utils_blindsr.py:add_JPEG_noise` | 1.917 | 12 |
| `utils/utils_blindsr.py:anisotropic_Gaussian` | 1.167 | 10 |
| `utils/utils_blindsr.py:degradation_bsrgan` | 1.0 | 12 |
| `utils/utils_blindsr.py:fspecial` | 1.083 | 10 |
| `utils/utils_blindsr.py:fspecial_gaussian` | 1.083 | 10 |
| `utils/utils_blindsr.py:gm_blur_kernel` | 1.167 | 10 |
| `utils/utils_blindsr.py:random_crop` | 1.0 | 12 |
| `utils/utils_blindsr.py:shift_pixel` | 0.25 | 3 |
| `utils/utils_image.py:augment_img` | 1.0 | 12 |
| `utils/utils_image.py:imread_uint` | 1.0 | 12 |
| `utils/utils_image.py:single2tensor3` | 2.0 | 12 |
| `utils/utils_image.py:single2uint` | 1.917 | 12 |
| `utils/utils_image.py:uint2single` | 2.917 | 12 |

</details>

### True/false settings switched (wizard)

{"delivery repeats under the fixed seed": true}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/train_bsrgan_x4_psnr.json: datasets.train.use_sharp` | False → True | changes nothing in the delivery |  |
| `options/train_bsrgan_x4_psnr.json: datasets.train.dataloader_shuffle` | None → None | not switched |  |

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

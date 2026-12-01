# DDC report: FFHQDegradationDataset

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
| input (`lq`) | 512 × 512 × 3 | 1 | [-0.671, 0.702] | 3 | False |
| ground truth (`gt`) | 512 × 512 × 3 | 1 | [-1.0, 1.0] | 3 | False |

### Frame window

1 frame(s) per item; single image: there is no window to move.

### Input source: read from disk, or made by the loader?

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

Score of the stored checkerboard in each draw (1 = it came back): `[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]`

### Content scale: crop, rescale, reshape or turn?

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole.

One row per fixture of known proportions. Scale = period of the pattern measured in the delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H, W) | Delivered (H, W) | Scale across | Scale down | Difference between axes | Turned (°) |
|---|---|---|---|---|---|
| [480, 854] | [480, 854] | 1.0016 | 1.0 | 0.0016 |  |
| [480, 640] | [480, 640] | 1.0044 | 1.0 | 0.0044 |  |
| [480, 480] | [480, 480] | 1.0 | 1.0 | 0.0 |  |
| [640, 480] | [640, 480] | 1.0 | 1.0 | 0.0 |  |
| [854, 480] | [854, 480] | 1.0 | 1.0026 | 0.0026 |  |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

the calls made by 1 of 3 functions ran in different orders: gfpgan/data/ffhq_degradation_dataset.py:color_jitter_pt (recorded: every call of the project's code).

Order: **random**.

Functions whose calls changed order between draws: `{"gfpgan/data/ffhq_degradation_dataset.py:color_jitter_pt": {"pairs": 4, "example": ["torchvision.transforms.functional.adjust_brightness", "torchvision.transforms.functional.adjust_hue"], "calls": ["torch.randperm", "torchvision.transforms.functional.adjust_brightness", "torchvision.transforms.functional.adjust_contrast", "torchvision.transforms.functional.adjust_hue", "torchvision.transforms.functional.adjust_saturation"]}}`

<details><summary>25 operations: how many times each ran per delivered frame</summary>

| Function | Calls per delivered frame | Draws in which it ran (of 12) |
|---|---|---|
| `basicsr.data.degradations.random_add_gaussian_noise` | 1.0 | 12 |
| `basicsr.data.degradations.random_add_jpg_compression` | 1.0 | 12 |
| `basicsr.data.degradations.random_mixed_kernels` | 1.0 | 12 |
| `basicsr.data.transforms.augment` | 1.0 | 12 |
| `basicsr.imfrombytes` | 1.0 | 12 |
| `basicsr.img2tensor` | 1.0 | 12 |
| `basicsr.utils.file_client.get` | 1.0 | 12 |
| `gfpgan/data/ffhq_degradation_dataset.py:color_jitter` | 0.417 | 5 |
| `gfpgan/data/ffhq_degradation_dataset.py:color_jitter_pt` | 0.167 | 2 |
| `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__getitem__` | 1.0 | 12 |
| `gfpgan/data/ffhq_degradation_dataset.py:FFHQDegradationDataset.__len__` | 1.0 | 12 |
| `numpy.clip` | 0.417 | 5 |
| `numpy.ndarray.astype` | 0.417 | 5 |
| `numpy.random.mtrand.RandomState.uniform` | 4.417 | 12 |
| `torch.clamp` | 1.0 | 12 |
| `torch.randperm` | 0.167 | 2 |
| `torch.tensor` | 0.667 | 2 |
| `torch.Tensor.item` | 0.667 | 2 |
| `torch.Tensor.round` | 1.0 | 12 |
| `torch.Tensor.uniform_` | 0.667 | 2 |
| `torchvision.transforms.functional.adjust_brightness` | 0.167 | 2 |
| `torchvision.transforms.functional.adjust_contrast` | 0.167 | 2 |
| `torchvision.transforms.functional.adjust_hue` | 0.167 | 2 |
| `torchvision.transforms.functional.adjust_saturation` | 0.167 | 2 |
| `torchvision.transforms.functional.normalize` | 2.0 | 12 |

</details>

### True/false settings switched (wizard)

{"delivery repeats under the fixed seed": true}

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/train_gfpgan_v1.yml: datasets.train.use_hflip` | True → False | changes the delivery | delivered values: ac2ba9e06f3fc451 → 593673bb2059d82a |
| `options/train_gfpgan_v1.yml: datasets.train.use_shuffle` | None → None | not switched |  |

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

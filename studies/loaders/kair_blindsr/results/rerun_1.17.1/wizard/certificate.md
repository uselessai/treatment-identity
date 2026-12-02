# DDC report: DatasetBlindSR

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 4 checks: 1 FAIL, 2 PASS, 1 SKIP.

What does not agree:

- **Size of the delivered ground truth** — required by `contract.yml`: stored stream fixture delivered [288, 288]; stored [480, 854] delivered [288, 288]; stored [480, 640] delivered [288, 288]; stored [480, 480] delivered [288, 288]; stored [640, 480] delivered [288, 288]; stored [854, 480] delivered [288, 288]

## This run

- **DDC that wrote the record:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got exactly the same data (fingerprints `b7135f00e67f56de` and `b7135f00e67f56de`).

## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ✅ PASS | Ground truth size ÷ input size | 4 | ground truth [288, 288], input [72, 72] | options/train_bsrgan_x4_psnr.json: scale |
| ❌ FAIL | Size of the delivered ground truth | 320 | stored stream fixture delivered [288, 288]; stored [480, 854] delivered [288, 288]; stored [480, 640] delivered [288, 288]; stored [480, 480] delivered [288, 288]; stored [640, 480] delivered [288, 288]; stored [854, 480] delivered [288, 288] | contract.yml |
| ✅ PASS | Follows a change of the configuration: ground truth size ÷ input size | the delivery follows the change | options/train_bsrgan_x4_psnr.json: scale changed to 2: the delivery follows | — |
| ⏭️ SKIP | Follows a change of the configuration: size of the delivered ground truth | the delivery follows the change | options/train_bsrgan_x4_psnr.json: datasets.train.H_size changed to 240: the run failed: ValueError: img size (240X240) is too small! | — |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>✅ PASS · Ground truth size ÷ input size</summary>

Name in the record and in the CSV: `requirement:scale`.

1. **Requirement:** `4` — from `options/train_bsrgan_x4_psnr.json: scale`
2. **What DDC did, and how it decided:** The height of the delivered ground truth divided by the height of the delivered input.
3. **What DDC observed:** `4.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 4 (options/train_bsrgan_x4_psnr.json: scale); target [288, 288], input [72, 72]
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 4,
  "observed": 4.0,
  "source": "options/train_bsrgan_x4_psnr.json: scale"
}
```

</details>

<details><summary>❌ FAIL · Size of the delivered ground truth</summary>

Name in the record and in the CSV: `requirement:patch`.

1. **Requirement:** `320` — from `/home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/contract.yml`
   (replaces `{"declared": 320, "source": "options/train_bsrgan_x4_psnr.json: datasets.train.H_size"}`)
2. **What DDC did, and how it decided:** DDC stores pictures of six sizes (a 512 x 512 square and five of other proportions) and measures the ground truth that comes back: PASS if all six have this size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [288, 288]}, {"stored": [480, 854], "delivered": [288, 288]}, {"stored": [480, 640], "delivered": [288, 288]}, {"stored": [480, 480], "delivered": [288, 288]}, {"stored": [640, 480], "delivered": [288, 288]}, {"stored": [854, 480], "delivered": [288, 288]}]`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. patch: declared 320 (/home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/contract.yml); stored stream fixture delivered [288, 288]; stored [480, 854] delivered [288, 288]; stored [480, 640] delivered [288, 288]; stored [480, 480] delivered [288, 288]; stored [640, 480] delivered [288, 288]; stored [854, 480] delivered [288, 288]
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 320,
  "observed": [
    {
      "stored": "stream fixture",
      "delivered": [
        288,
        288
      ]
    },
    {
      "stored": [
        480,
        854
      ],
      "delivered": [
        288,
        288
      ]
    },
    {
      "stored": [
        480,
        640
      ],
      "delivered": [
        288,
        288
      ]
    },
    {
      "stored": [
        480,
        480
      ],
      "delivered": [
        288,
        288
      ]
    },
    {
      "stored": [
        640,
        480
      ],
      "delivered": [
        288,
        288
      ]
    },
    {
      "stored": [
        854,
        480
      ],
      "delivered": [
        288,
        288
      ]
    }
  ],
  "source": "/home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/contract.yml",
  "replaces": {
    "declared": 320,
    "source": "options/train_bsrgan_x4_psnr.json: datasets.train.H_size"
  }
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: ground truth size ÷ input size</summary>

Name in the record and in the CSV: `follows:scale`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `2.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/train_bsrgan_x4_psnr.json: scale changed to 2: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

```json
{
  "requirement": "scale",
  "setting": "options/train_bsrgan_x4_psnr.json: scale",
  "from": 4,
  "to": 2,
  "expected": 2,
  "observed": 2.0,
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>⏭️ SKIP · Follows a change of the configuration: size of the delivered ground truth</summary>

Name in the record and in the CSV: `follows:patch`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⏭️ SKIP — a requirement was declared, but DDC could not obtain the observation it needs. options/train_bsrgan_x4_psnr.json: datasets.train.H_size changed to 240: the run failed: ValueError: img size (240X240) is too small!
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

```json
{
  "requirement": "patch",
  "setting": "options/train_bsrgan_x4_psnr.json: datasets.train.H_size",
  "from": 320,
  "to": 240,
  "expected": 240,
  "observed": null,
  "status": "SKIP",
  "error": "ValueError: img size (240X240) is too small!"
}
```

</details>

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **1** (single images) |
| Same frames every time? | does not apply: the loader delivers single images |
| Size of one frame | input 72 × 72; ground truth 288 × 288 (the ground truth is 4 times the input: super-resolution) |
| Values (from a pure black and a pure white) | input from 0.137 to 0.871; ground truth from 0 to 1: the 0–1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **made from the ground truth** while training |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 3 of 5 pictures arrived turned |
| Operations | 55 functions recorded; their order: **random** |
| Same items twice, same seed | **identical**: the run can be repeated |
| True/false settings switched | 2; 0 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 72 × 72 × 3 | 1 | 0.137 to 0.871 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 288 × 288 × 3 | 1 | 0 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

the delivered frames carry no recoverable index.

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [288, 288] | 1.0 | 0.9939 | no |
| [480, 640] | [288, 288] | 1.0 | 0.9985 | 90° |
| [480, 480] | [288, 288] | 1.0 | 0.9939 | no |
| [640, 480] | [288, 288] | 1.0 | 0.9985 | 90° |
| [854, 480] | [288, 288] | 1.0 | 0.9985 | 90° |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). the calls made by 1 of 11 functions ran in different orders: utils/utils_blindsr.py:degradation_bsrgan.

Order: **random**.

Functions whose calls changed order between items: `{"utils/utils_blindsr.py:degradation_bsrgan": {"pairs": 5, "example": ["numpy.expand_dims", "utils/utils_blindsr.py:add_Gaussian_noise"], "calls": ["random.sample", "utils/utils_blindsr.py:add_Gaussian_noise", "random.uniform", "utils/utils_blindsr.py:fspecial", "utils/utils_blindsr.py:shift_pixel", "numpy.ndarray.sum", "numpy.expand_dims", "random.choice", "utils/utils_blindsr.py:random_crop"]}}`

<details><summary>The 55 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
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

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. Before switching anything it checked that the loader delivers exactly the same thing twice with the same seed, so a change below is caused by the switch. A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/train_bsrgan_x4_psnr.json: datasets.train.use_sharp` | False → True | changes nothing in the delivery |  |
| `options/train_bsrgan_x4_psnr.json: datasets.train.dataloader_shuffle` | — | not switched |  |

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
| Requirements judged | the requirements of the project's configuration and of /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/contract.yml | where the requirements come from |
| Written on | 2026-12-02T14:48:55.710618+00:00 | date and time of the run, in universal time (UTC) |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |
| Note 1 | command: python -m treatment_identity.wizard --cwd /path/to/zKAIR --answers /home/laura/02ImproveData/github/tr… | the command that wrote this record |
| Note 2 | run from: /path/to/zKAIR | the folder it was run from |

## The computer it ran on

The versions of Python and of the packages that read the pictures. A computer with other versions may read some pictures differently.

|  |  |
|---|---|
| Python | 3.10.14 |
| system | Linux-7.0.0-38-generic-x86_64-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.1.2 |
| torchvision | 0.16.2 |
| opencv-python | 4.10.0.84 |
| albumentations | 2.0.8 |
| scipy | 1.13.1 |
| Pillow | 9.5.0 |
| scikit-image | 0.24.0 |
| treatment-identity | 1.17.1 (git 8885765c2a95) |

## How to run this again

From the folder `/path/to/zKAIR`:

```bash
python -m treatment_identity.wizard --cwd /path/to/zKAIR --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/results/rerun_1.17.1/wizard --follow-config --contract /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_blindsr/contract.yml -- python main_train_psnr.py --opt options/train_bsrgan_x4_psnr.json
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

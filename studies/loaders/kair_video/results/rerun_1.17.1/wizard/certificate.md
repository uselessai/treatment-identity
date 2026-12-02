# DDC report: VideoRecurrentTrainDataset

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ✅ PASS

Every declared requirement was met. 9 checks: 9 PASS.

## This run

- **DDC that wrote the record:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got exactly the same data (fingerprints `6970e3b808e5a46a` and `6970e3b808e5a46a`).

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `6970e3b808e5a46a` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ✅ PASS | Ground truth size ÷ input size | 4 | ground truth [256, 256], input [64, 64] | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale |
| ✅ PASS | Where the degraded input comes from | stored | the stored checkerboard was delivered in all 8 items | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.t… |
| ✅ PASS | Frames per item | 30 | 30 frames per item | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.t… |
| ✅ PASS | Size of the delivered ground truth | 256 | all 6 stored sizes delivered as [256, 256] | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.t… |
| ✅ PASS | Pictures turned | allowed | 3 of 5 pictures rotated | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.t… |
| ✅ PASS | Follows a change of the configuration: ground truth size ÷ input size | the delivery follows the change | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale changed to 2: the delivery follows | — |
| ✅ PASS | Follows a change of the configuration: frames per item | the delivery follows the change | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame changed to 15: the delivery follows | — |
| ✅ PASS | Follows a change of the configuration: size of the delivered ground truth | the delivery follows the change | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size changed to 128: the delivery follows | — |
| ✅ PASS | Follows a change of the configuration: pictures turned | the delivery follows the change | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot changed to False: the delivery follows | — |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>✅ PASS · Ground truth size ÷ input size</summary>

Name in the record and in the CSV: `requirement:scale`.

1. **Requirement:** `4` — from `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale`
2. **What DDC did, and how it decided:** The height of the delivered ground truth divided by the height of the delivered input.
3. **What DDC observed:** `4.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 4 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale); target [256, 256], input [64, 64]
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 4,
  "observed": 4.0,
  "source": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale"
}
```

</details>

<details><summary>✅ PASS · Where the degraded input comes from</summary>

Name in the record and in the CSV: `requirement:input`.

1. **Requirement:** `stored` — from `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataroot_lq`
2. **What DDC did, and how it decided:** DDC stores a checkerboard as the degraded input and a flat grey as the ground truth, and asks for 8 items: 'stored' if the checkerboard arrives in all 8 (the input is read from disk), 'made' if in none (the input is made from the ground truth).
3. **What DDC observed:** `stored`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. input: declared 'stored' (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": "stored",
  "observed": "stored",
  "source": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataroot_lq"
}
```

</details>

<details><summary>✅ PASS · Frames per item</summary>

Name in the record and in the CSV: `requirement:frames`.

1. **Requirement:** `30` — from `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame`
2. **What DDC did, and how it decided:** DDC stores a clip in which every pixel of frame i has the value i, asks the loader for items and counts the frames in each: PASS if each item has this many.
3. **What DDC observed:** `30`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. frames: declared 30 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame); 30 frame(s) per item
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": 30,
  "observed": 30,
  "source": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame"
}
```

</details>

<details><summary>✅ PASS · Size of the delivered ground truth</summary>

Name in the record and in the CSV: `requirement:patch`.

1. **Requirement:** `256` — from `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size`
2. **What DDC did, and how it decided:** DDC stores pictures of six sizes (a 512 x 512 square and five of other proportions) and measures the ground truth that comes back: PASS if all six have this size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 256]}, {"stored": [480, 640], "delivered": [256, 256]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [256, 256]}, {"stored": [854, 480], "delivered": [256, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared 256 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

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
  "source": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size"
}
```

</details>

<details><summary>✅ PASS · Pictures turned</summary>

Name in the record and in the CSV: `requirement:rotation`.

1. **Requirement:** `allowed` — from `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot`
2. **What DDC did, and how it decided:** DDC stores pictures of bars, asks for items and looks at whether the bars arrive at an angle: 'none' requires that no item arrives turned, 'present' that at least one does, 'allowed' accepts either.
3. **What DDC observed:** `3 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. rotation: declared 'allowed' (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot); 3 of 5 probes rotated
5. **The values DDC recorded** (in the JSON, `gates[4].evidence`):

```json
{
  "declared": "allowed",
  "observed": "3 of 5 probes rotated",
  "source": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot"
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: ground truth size ÷ input size</summary>

Name in the record and in the CSV: `follows:scale`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `2.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale changed to 2: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[5].evidence`):

```json
{
  "requirement": "scale",
  "setting": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale",
  "from": 4,
  "to": 2,
  "expected": 2,
  "observed": 2.0,
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: frames per item</summary>

Name in the record and in the CSV: `follows:frames`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `15`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame changed to 15: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[6].evidence`):

```json
{
  "requirement": "frames",
  "setting": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame",
  "from": 30,
  "to": 15,
  "expected": 15,
  "observed": 15,
  "status": "PASS",
  "error": null
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: size of the delivered ground truth</summary>

Name in the record and in the CSV: `follows:patch`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size changed to 128: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[7].evidence`):

```json
{
  "requirement": "patch",
  "setting": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size",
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

<details><summary>✅ PASS · Follows a change of the configuration: pictures turned</summary>

Name in the record and in the CSV: `follows:rotation`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `0 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot changed to False: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[8].evidence`):

```json
{
  "requirement": "rotation",
  "setting": "options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot",
  "from": "allowed",
  "to": false,
  "expected": "none",
  "observed": "0 of 5 probes rotated",
  "status": "PASS",
  "error": null
}
```

</details>

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **30** |
| Same frames every time? | **no**: 8 different windows in 8 items: the window moves |
| Size of one frame | input 64 × 64; ground truth 256 × 256 (the ground truth is 4 times the input: super-resolution) |
| Values (from a pure black and a pure white) | input from 0.592 to 1; ground truth from 0 to 1: the 0–1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **read from disk** (stored pairs) |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 3 of 5 pictures arrived turned |
| Operations | 21 functions recorded; their order: **fixed** |
| Same items twice, same seed | **identical**: the run can be repeated |
| True/false settings switched | 4; 2 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 64 × 64 × 3 | 30 | 0.592 to 1 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 256 × 256 × 3 | 30 | 0 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

30 frame(s) per item; 8 distinct windows over 8 draws.

| Item | Frames delivered |
|---|---|
| 1 | frames 0–29 |
| 2 | frames 1–30 |
| 3 | frames 2–31 |
| 4 | frames 3–32 |
| 5 | frames 4–33 |
| 6 | frames 5–34 |
| 7 | frames 6–35 |
| 8 | frames 7–36 |

### Where the degraded input comes from

DDC stored a checkerboard as the degraded input and a flat grey as the ground truth, and asked for items: if the checkerboard comes back, the input is read from disk; if not, the loader made it from the ground truth.

**reads a pre-rendered input**: the stored checkerboard was delivered in all 8 draws.

| Item | Checkerboard came back? (1 = yes, 0 = no) |
|---|---|
| 1 | 1.0 |
| 2 | 1.0 |
| 3 | 1.0 |
| 4 | 1.0 |
| 5 | 1.0 |
| 6 | 1.0 |
| 7 | 1.0 |
| 8 | 1.0 |

### Is the picture cut, resized or stretched?

DDC drew bars of known width in pictures of five proportions and measured their width in what came back: unchanged both ways is a crop, changed equally a resize, changed unequally a stretch.

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [256, 256] | 1.0107 | 0.9863 | no |
| [480, 640] | [256, 256] | 1.0024 | 0.9966 | 90° |
| [480, 480] | [256, 256] | 1.0107 | 0.9869 | no |
| [640, 480] | [256, 256] | 1.0024 | 0.9966 | 90° |
| [854, 480] | [256, 256] | 1.0024 | 0.9966 | 90° |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 3 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 21 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `data/dataset_video_train.py:VideoRecurrentTrainDataset.__getitem__` | 0.036 | 12 |
| `data/dataset_video_train.py:VideoRecurrentTrainDataset.__len__` | 0.036 | 12 |
| `numpy.frombuffer` | 2.167 | 12 |
| `numpy.ndarray.astype` | 2.167 | 12 |
| `numpy.ndarray.transpose` | 2.333 | 12 |
| `random.choice` | 0.036 | 12 |
| `random.randint` | 0.067 | 12 |
| `random.Random.random` | 0.1 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.is_tensor` | 0.036 | 12 |
| `torch.stack` | 0.067 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |
| `utils/utils_video.py:<listcomp>` | 0.133 | 12 |
| `utils/utils_video.py:_augment` | 2.0 | 12 |
| `utils/utils_video.py:_totensor` | 2.0 | 12 |
| `utils/utils_video.py:augment` | 0.033 | 12 |
| `utils/utils_video.py:FileClient.get` | 2.167 | 12 |
| `utils/utils_video.py:HardDiskBackend.get` | 2.167 | 12 |
| `utils/utils_video.py:imfrombytes` | 2.167 | 12 |
| `utils/utils_video.py:img2tensor` | 0.033 | 12 |
| `utils/utils_video.py:paired_random_crop` | 0.036 | 12 |

</details>

### True/false settings switched (wizard)

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. Before switching anything it checked that the loader delivers exactly the same thing twice with the same seed, so a change below is caused by the switch. A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.test_mode` | False → True | run failed |  |
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.random_reverse` | False → True | changes the delivery | the operations that ran change; the delivered images change (fingerprint `6970e3b808e5a46a` → `42ebadb2d87b0beb`) |
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_hflip` | True → False | changes the delivery | pictures turned (of 5): 3 → 2; the operations that ran change; the delivered images change (fingerprint `6970e3b808e5a46a` → `eecd29817b3568af`) |
| `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataloader_shuffle` | — | not switched |  |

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
| Written on | 2026-12-02T14:03:05.110595+00:00 | date and time of the run, in universal time (UTC) |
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
| scipy | 1.14.1 |
| Pillow | 9.5.0 |
| scikit-image | 0.24.0 |
| treatment-identity | 1.17.1 (git 8885765c2a95) |

## How to run this again

From the folder `/path/to/zKAIR`:

```bash
python -m treatment_identity.wizard --cwd /path/to/zKAIR --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_video/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/kair_video/results/rerun_1.17.1/wizard --follow-config -- python main_train_vrt.py --opt options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json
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

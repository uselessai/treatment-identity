# DDC report: LabDataset

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 5 checks: 1 FAIL, 4 PASS.

What does not agree:

- **Follows a change of the configuration: pictures turned**: options/train/train_ddcolor.yml: datasets.train.use_rot changed to True: the delivery does not follow (observed '0 of 5 pictures rotated')

## This run

- **DDC that wrote the record:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got exactly the same data (fingerprints `e462f44b4f17f8ca` and `e462f44b4f17f8ca`).

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `e462f44b4f17f8ca` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ✅ PASS | Ground truth size ÷ input size | 1 | ground truth [256, 256], input [256, 256] | options/train/train_ddcolor.yml: scale |
| ✅ PASS | Size of the delivered ground truth | 256 | all 6 stored sizes delivered as [256, 256] | options/train/train_ddcolor.yml: datasets.train.gt_size |
| ✅ PASS | Pictures turned | none | 0 of 5 pictures rotated | options/train/train_ddcolor.yml: datasets.train.use_rot |
| ✅ PASS | Follows a change of the configuration: size of the delivered ground truth | the delivery follows the change | options/train/train_ddcolor.yml: datasets.train.gt_size changed to 128: the delivery follows | — |
| ❌ FAIL | Follows a change of the configuration: pictures turned | the delivery follows the change | options/train/train_ddcolor.yml: datasets.train.use_rot changed to True: the delivery does not follow (observed '0 of 5 pictures rotated') | — |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>✅ PASS · Ground truth size ÷ input size</summary>

Name in the record and in the CSV: `requirement:scale`.

1. **Requirement:** `1` — from `options/train/train_ddcolor.yml: scale`
2. **What DDC did, and how it decided:** The height of the delivered ground truth divided by the height of the delivered input.
3. **What DDC observed:** `1.0`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. scale: declared 1 (options/train/train_ddcolor.yml: scale); target [256, 256], input [256, 256]
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 1,
  "observed": 1.0,
  "source": "options/train/train_ddcolor.yml: scale"
}
```

</details>

<details><summary>✅ PASS · Size of the delivered ground truth</summary>

Name in the record and in the CSV: `requirement:patch`.

1. **Requirement:** `256` — from `options/train/train_ddcolor.yml: datasets.train.gt_size`
2. **What DDC did, and how it decided:** DDC stores pictures of six sizes (a 512 x 512 square and five of other proportions) and measures the ground truth that comes back: PASS if all six have this size.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [256, 256]}, {"stored": [480, 854], "delivered": [256, 256]}, {"stored": [480, 640], "delivered": [256, 256]}, {"stored": [480, 480], "delivered": [256, 256]}, {"stored": [640, 480], "delivered": [256, 256]}, {"stored": [854, 480], "delivered": [256, 256]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. patch: declared 256 (options/train/train_ddcolor.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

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
  "source": "options/train/train_ddcolor.yml: datasets.train.gt_size"
}
```

</details>

<details><summary>✅ PASS · Pictures turned</summary>

Name in the record and in the CSV: `requirement:rotation`.

1. **Requirement:** `none` — from `options/train/train_ddcolor.yml: datasets.train.use_rot`
2. **What DDC did, and how it decided:** DDC stores pictures of bars, asks for items and looks at whether the bars arrive at an angle: 'none' requires that no item arrives turned, 'present' that at least one does, 'allowed' accepts either.
3. **What DDC observed:** `0 of 5 probes rotated`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. rotation: declared 'none' (options/train/train_ddcolor.yml: datasets.train.use_rot); 0 of 5 probes rotated
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

```json
{
  "declared": "none",
  "observed": "0 of 5 probes rotated",
  "source": "options/train/train_ddcolor.yml: datasets.train.use_rot"
}
```

</details>

<details><summary>✅ PASS · Follows a change of the configuration: size of the delivered ground truth</summary>

Name in the record and in the CSV: `follows:patch`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `[{"stored": "stream fixture", "delivered": [128, 128]}, {"stored": [480, 854], "delivered": [128, 128]}, {"stored": [480, 640], "delivered": [128, 128]}, {"stored": [480, 480], "delivered": [128, 128]}, {"stored": [640, 480], "delivered": [128, 128]}, {"stored": [854, 480], "delivered": [128, 128]}]`
4. **Verdict:** ✅ PASS — the delivery met the declared requirement. options/train/train_ddcolor.yml: datasets.train.gt_size changed to 128: the delivery follows
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

```json
{
  "requirement": "patch",
  "setting": "options/train/train_ddcolor.yml: datasets.train.gt_size",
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

<details><summary>❌ FAIL · Follows a change of the configuration: pictures turned</summary>

Name in the record and in the CSV: `follows:rotation`.

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** `0 of 5 probes rotated`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. options/train/train_ddcolor.yml: datasets.train.use_rot changed to True: the delivery does not follow (observed '0 of 5 probes rotated')
5. **The values DDC recorded** (in the JSON, `gates[4].evidence`):

```json
{
  "requirement": "rotation",
  "setting": "options/train/train_ddcolor.yml: datasets.train.use_rot",
  "from": "none",
  "to": true,
  "expected": "present",
  "observed": "0 of 5 probes rotated",
  "status": "FAIL",
  "error": null
}
```

</details>

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **1** (single images) |
| Same frames every time? | does not apply: the loader delivers single images |
| Size of one frame | input 256 × 256; ground truth 256 × 256 |
| Values (from a pure black and a pure white) | input from 36.631 to 78.198; ground truth from -100.564 to 90.579: no usual image convention |
| Colour | input: 1 channel: grey; ground truth: 2 channels (as the two colour channels of Lab) |
| Degraded input | **made from the ground truth** while training |
| The picture | **stretched** (reshape): resized differently across and down |
| Turned | no picture arrived turned |
| Operations | 16 functions recorded; their order: **fixed** |
| Same items twice, same seed | **identical**: the run can be repeated |
| True/false settings switched | 4; 2 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 256 × 256 × 1 | 1 | 36.631 to 78.198 | 1 channel: grey |
| ground truth (`gt`) | 256 × 256 × 2 | 1 | -100.564 to 90.579 | 2 channels (as the two colour channels of Lab) |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

1 frame(s) per item; single image: there is no window to move.

| Item | Frames delivered |
|---|---|
| 1 | frame 128 |
| 2 | frame 128 |
| 3 | frame 128 |
| 4 | frame 128 |
| 5 | frame 128 |
| 6 | frame 128 |
| 7 | frame 128 |
| 8 | frame 128 |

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

**reshape**: the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [256, 256] | 0.2981 | 0.5333 | no |
| [480, 640] | [256, 256] | 0.3966 | 0.5333 | no |
| [480, 480] | [256, 256] | 0.5333 | 0.5333 | no |
| [640, 480] | [256, 256] | 0.5333 | 0.4 | no |
| [854, 480] | [256, 256] | 0.5333 | 0.3036 | no |

Item by item: every one of the 40 items read arrives with the same proportions, so the loader imposes them: reshape (8 items whose source already had those proportions were only rescaled).

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 3 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 16 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `basicsr/data/lab_dataset.py:LabDataset.__getitem__` | 1.0 | 12 |
| `basicsr/data/lab_dataset.py:LabDataset.__len__` | 1.0 | 12 |
| `basicsr/data/lab_dataset.py:LabDataset.ab2int` | 1.0 | 12 |
| `basicsr/data/transforms.py:rgb2lab` | 1.0 | 12 |
| `basicsr/utils/file_client.py:FileClient.get` | 1.0 | 12 |
| `basicsr/utils/file_client.py:HardDiskBackend.get` | 1.0 | 12 |
| `basicsr/utils/img_util.py:<listcomp>` | 1.0 | 12 |
| `basicsr/utils/img_util.py:_totensor` | 2.0 | 12 |
| `basicsr/utils/img_util.py:imfrombytes` | 1.0 | 12 |
| `basicsr/utils/img_util.py:img2tensor` | 1.0 | 12 |
| `numpy.frombuffer` | 1.0 | 12 |
| `numpy.ndarray.astype` | 1.0 | 12 |
| `numpy.ndarray.transpose` | 2.0 | 12 |
| `numpy.round` | 2.0 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |

</details>

### True/false settings switched (wizard)

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. Before switching anything it checked that the loader delivers exactly the same thing twice with the same seed, so a change below is caused by the switch. A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `options/train/train_ddcolor.yml: datasets.train.use_hflip` | True → False | changes nothing in the delivery |  |
| `options/train/train_ddcolor.yml: datasets.train.do_cutmix` | False → True | changes the delivery | frames per item: 1 → nothing delivered; how the picture is treated: reshape → nothing delivered; where the input comes from: manufactures its input → nothing delivered; the operations that ran change… |
| `options/train/train_ddcolor.yml: datasets.train.do_fmix` | False → True | changes the delivery | frames per item: 1 → nothing delivered; where the input comes from: manufactures its input → nothing delivered; the operations that ran change; the delivered images change (fingerprint `e462f44b4f17f… |
| `options/train/train_ddcolor.yml: datasets.train.use_shuffle` | — | not switched |  |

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
| Written on | 2026-12-02T14:51:59.681856+00:00 | date and time of the run, in universal time (UTC) |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |
| Note 1 | command: python -m treatment_identity.wizard --cwd /path/to/zDDColor --answers /home/laura/02ImproveData/github… | the command that wrote this record |
| Note 2 | run from: /path/to/zDDColor | the folder it was run from |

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

From the folder `/path/to/zDDColor`:

```bash
python -m treatment_identity.wizard --cwd /path/to/zDDColor --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/ddcolor_lab/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/ddcolor_lab/results/rerun_1.17.1/wizard --follow-config -- python basicsr/train.py -opt options/train/train_ddcolor.yml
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

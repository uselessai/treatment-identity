# DDC report: MyConcatDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](../README.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 4 checks: 1 FAIL, 1 N/A, 2 SKIP.

What does not agree:

- **Follows a change of the configuration: size of the delivered ground truth**: command line: patch_size changed to 48: the delivery does not follow (observed None)

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1

## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ➖ N/A | Ground truth size ÷ input size | 2 | no stored input and ground truth pair is delivered | command line: scale |
| ⏭️ SKIP | Size of the delivered ground truth | 96 | no delivered size was read | command line: patch_size |
| ⏭️ SKIP | Follows a change of the configuration: ground truth size ÷ input size | the delivery follows the change | command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/home/DATA/laura/02ImproveData/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000002x4.png' | — |
| ❌ FAIL | Follows a change of the configuration: size of the delivered ground truth | the delivery follows the change | command line: patch_size changed to 48: the delivery does not follow (observed None) | — |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>➖ N/A · Ground truth size ÷ input size</summary>

1. **Requirement:** `2` — from `command line: scale`
2. **What DDC did, and how it decided:** The height of the delivered ground truth divided by the height of the delivered input.
3. **What DDC observed:** see the evidence
4. **Verdict:** ➖ N/A — the contract states that this check does not apply to this loader. scale: declared 2 (command line: scale); no stored input and target pair is delivered
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 2,
  "observed": null,
  "source": "command line: scale"
}
```

</details>

<details><summary>⏭️ SKIP · Size of the delivered ground truth</summary>

1. **Requirement:** `96` — from `command line: patch_size`
2. **What DDC did, and how it decided:** DDC stores pictures of six sizes (a 512 x 512 square and five of other proportions) and measures the ground truth that comes back: PASS if all six have this size.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⏭️ SKIP — a requirement was declared, but DDC could not obtain the observation it needs. patch: declared 96 (command line: patch_size); no delivered size was read
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 96,
  "observed": null,
  "source": "command line: patch_size"
}
```

</details>

<details><summary>⏭️ SKIP · Follows a change of the configuration: ground truth size ÷ input size</summary>

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⏭️ SKIP — a requirement was declared, but DDC could not obtain the observation it needs. command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/home/DATA/laura/02ImproveData/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000002x4.png'
5. **The values DDC recorded** (in the JSON, `gates[2].evidence`):

```json
{
  "requirement": "scale",
  "setting": "command line: scale",
  "from": 2,
  "to": 4,
  "expected": 4,
  "observed": null,
  "status": "SKIP",
  "error": "FileNotFoundError: No such file: '/home/DATA/laura/02ImproveData/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000002x4.png'"
}
```

</details>

<details><summary>❌ FAIL · Follows a change of the configuration: size of the delivered ground truth</summary>

1. **Requirement:** none declared
2. **What DDC did, and how it decided:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** see the evidence
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. command line: patch_size changed to 48: the delivery does not follow (observed None)
5. **The values DDC recorded** (in the JSON, `gates[3].evidence`):

```json
{
  "requirement": "patch",
  "setting": "command line: patch_size",
  "from": 96,
  "to": 48,
  "expected": 48,
  "observed": null,
  "status": "FAIL",
  "error": null
}
```

</details>

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Same frames every time? | does not apply: the loader delivers single images |
| Degraded input |  |
| The picture | not measurable |
| Operations | not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | not delivered |  |  |  |
| ground truth (`gt`) | not delivered |  |  |  |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it.

### Where the degraded input comes from

DDC stored a checkerboard as the degraded input and a flat grey as the ground truth, and asked for items: if the checkerboard comes back, the input is read from disk; if not, the loader made it from the ground truth.

****: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it.

### Is the picture cut, resized or stretched?

DDC drew bars of known width in pictures of five proportions and measured their width in what came back: unchanged both ways is a crop, changed equally a resize, changed unequally a stretch.

**not measurable**: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order. not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not reach it.

### How the profile was taken

|  |  |
|---|---|
| random seed DDC fixed | 0 |
| frames per item DDC asked for | 5 |
| items asked for, to read the frame window | 8 |
| items asked for, to record the operations | 12 |
| items asked for, to see where the input comes from | 8 |
| picture used to read sizes, values and colour | 100 frames, 512x512 signature |
| proportions of the pictures used to see crop, resize or stretch | ["480x854", "480x640", "480x480", "640x480", "854x480"] |

## About this record

|  |  |
|---|---|
| requirements judged | the requirements of the project's configuration |
| written on (UTC) | 2026-11-03T15:44:40.994877+00:00 |
| record format | treatment-certificate/1.3 |

## The computer it ran on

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

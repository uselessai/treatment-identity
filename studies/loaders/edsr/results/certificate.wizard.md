# DDC report: MyConcatDataset

**Files:** [certificate.wizard.json (the record)](certificate.wizard.json) · [certificate.wizard.checks.csv (one row per check)](certificate.wizard.checks.csv) · [this loader's page](../README.md)

|  |  |
|---|---|
| expected_treatment | the requirements of the project's configuration |
| created_utc | 2026-11-03T15:44:40.994877+00:00 |
| schema | treatment-certificate/1.3 |
| report written by | treatment_identity 1.17.1 |

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 4 checks: 1 FAIL, 1 N/A, 2 SKIP.

Failed: `follows:patch`  
## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1

## Verdicts

| Status | Check | Declared | Observed | Source of the requirement | What DDC says |
|---|---|---|---|---|---|
| ➖ N/A | `requirement:scale` | 2 |  | command line: scale | scale: declared 2 (command line: scale); no stored input and target pair is delivered |
| ⏭️ SKIP | `requirement:patch` | 96 |  | command line: patch_size | patch: declared 96 (command line: patch_size); no delivered size was read |
| ⏭️ SKIP | `follows:scale` |  |  |  | command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/home/DATA/laura/02ImproveData/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000002x4.png' |
| ❌ FAIL | `follows:patch` |  |  |  | command line: patch_size changed to 48: the delivery does not follow (observed None) |

### Trace of each verdict

Open one to follow it from the requirement to the status: where the requirement comes from, what DDC ran, what it observed, the rule, and the raw values.

<details><summary>➖ N/A · <code>requirement:scale</code></summary>

1. **Requirement:** `2` — from `command line: scale`
2. **What DDC ran and the rule it applied:** Height of the delivered ground truth divided by the height of the delivered input must equal the declared scale.
3. **What DDC observed:** see the evidence
4. **Verdict:** ➖ N/A — the contract states that this check does not apply to this loader. scale: declared 2 (command line: scale); no stored input and target pair is delivered
5. **Raw evidence** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": 2,
  "observed": null,
  "source": "command line: scale"
}
```

</details>

<details><summary>⏭️ SKIP · <code>requirement:patch</code></summary>

1. **Requirement:** `96` — from `command line: patch_size`
2. **What DDC ran and the rule it applied:** The size delivered from the 512 x 512 stream fixture and from the five content fixtures (16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⏭️ SKIP — a requirement was declared, but DDC could not obtain the observation it needs. patch: declared 96 (command line: patch_size); no delivered size was read
5. **Raw evidence** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": 96,
  "observed": null,
  "source": "command line: patch_size"
}
```

</details>

<details><summary>⏭️ SKIP · <code>follows:scale</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** see the evidence
4. **Verdict:** ⏭️ SKIP — a requirement was declared, but DDC could not obtain the observation it needs. command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/home/DATA/laura/02ImproveData/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000002x4.png'
5. **Raw evidence** (in the JSON, `gates[2].evidence`):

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

<details><summary>❌ FAIL · <code>follows:patch</code></summary>

1. **Requirement:** none declared
2. **What DDC ran and the rule it applied:** The configured value was changed as the project reads it (no file is modified), the loader run again and the delivery measured again: PASS if it follows the new value.
3. **What DDC observed:** see the evidence
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. command line: patch_size changed to 48: the delivery does not follow (observed None)
5. **Raw evidence** (in the JSON, `gates[3].evidence`):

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
| python | 3.10.14 |
| platform | Linux-7.0.0-38-generic-x86_64-with-glibc2.43 |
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

# DDC report: MambaOFR

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ❌ FAIL

At least one declared requirement was contradicted by the delivery. 2 checks: 2 FAIL.

What does not agree:

- **The frame window moves (a different clip each time)** — required by `studies/loaders/mambaofr/contract.yml`: 5 frames per item; the same window in all 8 items
- **Order of the operations** — required by `studies/loaders/mambaofr/contract.yml`: every item realised the same order

## This run

- **DDC that wrote the record:** 1.17.1 (exact code: git commit `82419769cafc`; a git commit identifies one exact version of DDC's code in its repository)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `82419769cafc`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got different data (fingerprints `5addb679004dd4df` and `1829a55c883fd11e`): something in the loader draws at random outside the generators DDC fixes. The loader loaded albumentations, a library that keeps a random generator of its own; its calls were not recorded, so this is a probable cause, not an observed one. What depends on chance may change from one run to another; run again to confirm such a verdict.

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `d2b41da8373c8406` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|
| ❌ FAIL | The frame window moves (a different clip each time) | moves | 5 frames per item; the same window in all 8 items | studies/loaders/mambaofr/contract.yml |
| ❌ FAIL | Order of the operations | random | every item realised the same order | studies/loaders/mambaofr/contract.yml |

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.

<details><summary>❌ FAIL · The frame window moves (a different clip each time)</summary>

Name in the record and in the CSV: `requirement:window`.

1. **Requirement:** `moves` — from `studies/loaders/mambaofr/contract.yml`
2. **What DDC did, and how it decided:** The same clip (frame i painted with the number i): DDC asks for 8 items and reads which frames each one holds. 'moves' if the 8 items do not all hold the same frames, 'fixed' if they all do. Not applicable (N/A) to loaders of single images.
3. **What DDC observed:** `fixed`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. window: declared 'moves' (studies/loaders/mambaofr/contract.yml); 5 frame(s) per item; the same window in all 8 draws
5. **The values DDC recorded** (in the JSON, `gates[0].evidence`):

```json
{
  "declared": "moves",
  "observed": "fixed",
  "source": "studies/loaders/mambaofr/contract.yml"
}
```

</details>

<details><summary>❌ FAIL · Order of the operations</summary>

Name in the record and in the CSV: `requirement:operator_order`.

1. **Requirement:** `random` — from `studies/loaders/mambaofr/contract.yml`
2. **What DDC did, and how it decided:** DDC asks for 12 items and notes, for each one, the order in which the operations (blur, noise, compression, ...) ran: 'fixed' if the order was the same in all 12, 'random' if it changed. DDC sees the operations only if they are recorded: through the wizard always, through an adapter only those it wraps with a CallRecorder.
3. **What DDC observed:** `fixed`
4. **Verdict:** ❌ FAIL — the delivery contradicts the declared requirement. operator_order: declared 'random' (studies/loaders/mambaofr/contract.yml); every draw realised the same order
5. **The values DDC recorded** (in the JSON, `gates[1].evidence`):

```json
{
  "declared": "random",
  "observed": "fixed",
  "source": "studies/loaders/mambaofr/contract.yml"
}
```

</details>

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **5** |
| Same frames every time? | **yes**: all 8 items held the same frames (frames 0–4): the window never moves |
| Size of one frame | input 64 × 64; ground truth 64 × 64 |
| Values (from a pure black and a pure white) | input from -0.349 to 0.475; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 3 channels, all identical: the colour is lost (one grey image copied three times); ground truth: 3 channels, all identical: the colour is lost (one grey image copied three times) |
| Degraded input | **made from the ground truth** while training |
| The picture | not measurable |
| Operations | 6 functions recorded; their order: **fixed** |
| Same items twice, same seed | **different** (probable cause: albumentations): what depends on chance may change between runs |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 64 × 64 × 3 | 5 | -0.349 to 0.475 | 3 channels, all identical: the colour is lost (one grey image copied three times) |
| ground truth (`gt`) | 64 × 64 × 3 | 5 | -1 to 1 | 3 channels, all identical: the colour is lost (one grey image copied three times) |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

5 frame(s) per item; the same window in all 8 draws.

| Item | Frames delivered |
|---|---|
| 1 | frames 0–4 |
| 2 | frames 0–4 |
| 3 | frames 0–4 |
| 4 | frames 0–4 |
| 5 | frames 0–4 |
| 6 | frames 0–4 |
| 7 | frames 0–4 |
| 8 | frames 0–4 |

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

**not measurable**: no probe delivered a tile large enough, or a pattern fine enough, for a period to be read on both axes; nothing is claimed rather than something the measurement cannot support.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [64, 64] |  |  | no |
| [480, 640] | [64, 64] |  |  | no |
| [480, 480] | [64, 64] |  |  | no |
| [640, 480] | [64, 64] |  |  | no |
| [854, 480] | [64, 64] |  |  | no |

Item by item: no item delivered a readable pattern.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order. every draw realised the same order.

Order seen: `sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter → sharpen → blur → downsample → noise → jpeg → color_jitter`

<details><summary>The 6 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `blur` | 1.0 | 12 |
| `color_jitter` | 1.0 | 12 |
| `downsample` | 1.0 | 12 |
| `jpeg` | 1.0 | 12 |
| `noise` | 1.0 | 12 |
| `sharpen` | 1.0 | 12 |

</details>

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
| Requirements judged | the requirements of studies/loaders/mambaofr/contract.yml | where the requirements come from |
| Written on | 2026-12-02T13:50:04.774400+00:00 | date and time of the run, in universal time (UTC) |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |
| Note 1 | command: python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter --adapter-args '{"name": "MambaOFR", "repo": "/home/DATA/laura/02ImproveData/ddc_wizard_projects/MambaO… | the command that wrote this record |
| Note 2 | run from: /home/DATA/laura/02ImproveData/github/treatment-identity | the folder it was run from |

## The computer it ran on

The versions of Python and of the packages that read the pictures. A computer with other versions may read some pictures differently.

|  |  |
|---|---|
| Python | 3.10.14 |
| system | Linux-7.0.0-38-generic-x86_64-desconocido-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.1.2 |
| torchvision | 0.16.2 |
| opencv-python | 4.10.0.84 |
| albumentations | 2.0.8 |
| scipy | 1.14.1 |
| Pillow | 9.5.0 |
| scikit-image | 0.24.0 |
| treatment-identity | 1.17.1 (git 82419769cafc) |

## How to run this again

From the folder `/home/DATA/laura/02ImproveData/github/treatment-identity`:

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter --adapter-args '{"name": "MambaOFR", "repo": "/home/DATA/laura/02ImproveData/ddc_wizard_projects/MambaOFR", "channels": 3, "texture_bank": "/home/DATA/laura/02ImproveData/zMambaOFR/noise_data"}' --contract studies/loaders/mambaofr/contract.yml --out studies/loaders/mambaofr/results/rerun_1.17.1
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

# DDC report: LabDataset

**Files:** [profile.wizard.json (the record)](profile.wizard.json) · [this loader's page](../README.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and describes what the loader delivered. It judges nothing: there is no requirement here.

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `a100c087e6c6`; a git commit identifies one exact version of DDC's code in its repository)

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same items twice with the same seed and got exactly the same data.

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `e462f44b4f17f8ca` | fingerprint of everything delivered in the items asked for to read the frame window |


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

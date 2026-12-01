# DDC report: Dataset_PairedImage

**Files:** [profile.wizard.json (the record)](profile.wizard.json) · [this loader's page](../README.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and describes what the loader delivered. It judges nothing: there is no requirement here.

## This run

- **DDC that wrote the record:** 1.14.0 (the release the studies were run with; records of this release do not name it themselves)
- **DDC that wrote this report:** 1.17.1

## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **1** (single images) |
| Same frames every time? | does not apply: the loader delivers single images |
| Size of one frame | input 384 × 384; ground truth 384 × 384 |
| Values (from a pure black and a pure white) | input from 0 to 1; ground truth from 0 to 1: the 0–1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **read from disk** (stored pairs) |
| The picture | **cut out** (crop): the picture keeps its scale |
| Turned | 5 of 5 pictures arrived turned |
| Operations | 22 functions recorded; their order: **fixed** |
| True/false settings switched | 2; 1 change what is delivered |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 384 × 384 × 3 | 1 | 0 to 1 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 384 × 384 × 3 | 1 | 0 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

1 frame(s) per item; single image: there is no window to move.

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

**crop**: the content arrives at its original scale: the loader crops it or passes it through whole; 5 of 5 probes arrive rotated (by 90, 90, 90, 90, 90 degrees).

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [384, 384] | 1.0 | 1.0011 | 90° |
| [480, 640] | [384, 384] | 1.0 | 1.0011 | 90° |
| [480, 480] | [384, 384] | 1.0 | 1.0011 | 90° |
| [640, 480] | [384, 384] | 1.0 | 1.0011 | 90° |
| [854, 480] | [384, 384] | 1.0 | 1.0011 | 90° |

Item by item: every one of the 40 items read was delivered the same way: crop.

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). each of 4 functions made its calls in the same order in every draw.

Order: **fixed**.

<details><summary>The 22 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `basicsr/data/paired_image_dataset.py:Dataset_PairedImage.__getitem__` | 1.0 | 12 |
| `basicsr/data/paired_image_dataset.py:Dataset_PairedImage.__len__` | 1.0 | 12 |
| `basicsr/data/transforms.py:<listcomp>` | 2.0 | 12 |
| `basicsr/data/transforms.py:data_augmentation` | 2.0 | 12 |
| `basicsr/data/transforms.py:paired_random_crop` | 1.0 | 12 |
| `basicsr/data/transforms.py:random_augmentation` | 1.0 | 12 |
| `basicsr/utils/file_client.py:FileClient.get` | 2.0 | 12 |
| `basicsr/utils/file_client.py:HardDiskBackend.get` | 2.0 | 12 |
| `basicsr/utils/img_util.py:<listcomp>` | 1.0 | 12 |
| `basicsr/utils/img_util.py:_totensor` | 2.0 | 12 |
| `basicsr/utils/img_util.py:imfrombytes` | 2.0 | 12 |
| `basicsr/utils/img_util.py:img2tensor` | 1.0 | 12 |
| `basicsr/utils/img_util.py:padding` | 1.0 | 12 |
| `numpy.flipud` | 0.833 | 5 |
| `numpy.frombuffer` | 2.0 | 12 |
| `numpy.ndarray.astype` | 2.0 | 12 |
| `numpy.ndarray.copy` | 2.0 | 12 |
| `numpy.ndarray.transpose` | 2.0 | 12 |
| `numpy.rot90` | 1.5 | 9 |
| `random.randint` | 3.0 | 12 |
| `torch.from_numpy` | 2.0 | 12 |
| `torch.Tensor.float` | 2.0 | 12 |

</details>

### True/false settings switched (wizard)

The wizard switched, one at a time, each true/false setting of the loader's part of the configuration, and looked at whether what is delivered changes. Before switching anything it checked that the loader delivers exactly the same thing twice with the same seed, so a change below is caused by the switch.

| Setting | Switched | Effect | What changed |
|---|---|---|---|
| `Deraining/Options/Deraining_Restormer.yml: datasets.train.geometric_augs` | True → False | changes the delivery | pictures turned (of 5): 5 → 0; the operations that ran change; the delivered images change |
| `Deraining/Options/Deraining_Restormer.yml: datasets.train.use_shuffle` | — | not switched |  |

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

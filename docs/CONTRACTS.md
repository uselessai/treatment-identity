# Writing a contract

A **contract** says what a loader must deliver. DDC runs the loader, describes
what it delivered (the profile) and judges each requirement of the contract
against it: `PASS` if the delivery meets it, `FAIL` if it contradicts it.
Whatever the contract does not mention is still described, but not judged.

**How much work is it?** A contract is a short YAML file, usually two to ten
lines, one per requirement:

```yaml
requirements:
  window: moves         # the frame window must change between items
  content: crop         # pictures are cropped, never deformed
```

Start from a template, check it, run it:

```bash
python -m treatment_identity requirements --template > contract.yml   # a commented contract to fill in
python -m treatment_identity requirements                             # every requirement and its values
python -m treatment_identity check --adapter my_adapter.py --contract contract.yml
```

A wrong contract is refused before anything runs (exit status 2), with what
is wrong and how to write it:

```
contract.yml: the contract has 2 problems:
  - 'window: move' is not valid; window takes moves | fixed, for example 'window: moves'
  - unknown requirement 'contnet'; known: frames, window, patch, short_side, scale, input, ...
```

The contracts of the article's studies are in
[`studies/loaders/<loader>/contract.yml`](../studies/loaders/README.md), next to
the results they produced.

## Every requirement

An **item** is what the training code receives from the loader in one step (`dataset[i]`): the frames of the input and of the ground truth. "DDC asks for 12 items" means that DDC calls the loader 12 times, on pictures it wrote itself, whose content it knows.

| Requirement | Values | Example | How DDC judges it | Judged through |
|---|---|---|---|---|
| `frames` | a whole number ≥ 1 | `frames: 5` | DDC stores a clip in which every pixel of frame i has the value i, asks the loader for items and counts the frames in each: PASS if each item has this many | adapter, wizard |
| `window` | moves \| fixed | `window: moves` | the same clip (frame i painted with the number i): DDC asks for 8 items and reads which frames each one holds. 'moves' if the 8 items do not all hold the same frames, 'fixed' if they all do. Not applicable (N/A) to loaders of single images | adapter, wizard |
| `patch` | a whole number, or [height, width] | `patch: 256` | DDC stores pictures of six sizes (a 512 x 512 square and five of other proportions) and measures the ground truth that comes back: PASS if all six have this size | adapter, wizard |
| `short_side` | a whole number | `short_side: 256` | the same six sizes: PASS if the shorter side of every delivered ground truth is this | adapter, wizard |
| `scale` | a whole number ≥ 1 | `scale: 4` | the height of the delivered ground truth divided by the height of the delivered input | adapter, wizard |
| `input` | stored \| made | `input: stored` | DDC stores a checkerboard as the degraded input and a flat grey as the ground truth, and asks for 8 items: 'stored' if the checkerboard arrives in all 8 (the input is read from disk), 'made' if in none (the input is made from the ground truth) | adapter, wizard |
| `rotation` | none \| present \| allowed | `rotation: none` | DDC stores pictures of bars, asks for items and looks at whether the bars arrive at an angle: 'none' requires that no item arrives turned, 'present' that at least one does, 'allowed' accepts either | adapter, wizard |
| `content` | crop \| rescale \| reshape | `content: crop` | DDC stores bars of known width in pictures of five proportions, asks for items and measures the width of the bars in what comes back, across and down: unchanged both ways is 'crop' (a piece is cut out), changed equally is 'rescale' (resized, shape kept), changed unequally is 'reshape' (stretched) | adapter, wizard |
| `value_range` | [low, high] | `value_range: [0, 1]` | DDC stores an image with pure black (0) and pure white (255) pixels, asks the loader for one item and reads the smallest and the largest number in what it delivers (input and ground truth): PASS if both lie between low and high | adapter, wizard |
| `channels` | a whole number ≥ 1 | `channels: 3` | the number of channels of the delivered ground truth (of the input, when there is no ground truth): 3 for colour, 1 for grey | adapter, wizard |
| `operator_order` | fixed \| random | `operator_order: random` | DDC asks for 12 items and notes, for each one, the order in which the operations (blur, noise, compression, ...) ran: 'fixed' if the order was the same in all 12, 'random' if it changed. DDC sees the operations only if they are recorded: through the wizard always, through an adapter only those it wraps with a CallRecorder | adapter with a CallRecorder, wizard |
| `operations` | {function: times per delivered frame} | `operations: {sharpen: 1}` | in the same 12 items, how many times each named operation ran, divided by the frames delivered: PASS if it matches the number written ({sharpen: 1} is one sharpening per frame) | adapter with a CallRecorder, wizard |

## Each requirement, explained

DDC never looks at your data. It writes pictures of its own, whose content it
knows, calls your loader on them as training does, and compares what comes back
with what it wrote. Each requirement below says what it means, what DDC writes
and reads, what each outcome means, and what the loaders of the article's
studies delivered (their pages are in [`studies/loaders/`](../studies/loaders/README.md)).

### `frames`: how many frames each item holds

Video models train on short clips: RTN, RRTN and MambaOFR on 7 frames, BasicSR
on 5, ProPainter on 16; image models on 1. DDC writes a clip in which every
pixel of frame *i* has the value *i*, asks for items and counts their frames.

| The loader delivers | `frames: 7` |
|---|---|
| 7 frames per item | `PASS` |
| 5 frames per item | `FAIL` |

### `window`: does each item start at a different frame?

A loader that cuts clips out of longer videos should start at a different
frame each time; otherwise the model sees the same few frames of every video,
over and over. Since frame *i* is painted with the number *i*, DDC reads which
frames each item holds. It asks for 8 items.

| The 8 items hold | Reading | `window: moves` |
|---|---|---|
| frames 3–9, 40–46, 12–18, ... | `moves` | `PASS` |
| frames 0–6, every time | `fixed` | `FAIL` |

In the studies, RRTN delivers 7 different windows in 8 items; RTN and MambaOFR
deliver the same 7 frames in all 8, although their code draws a random start.
For loaders of single images the requirement does not apply (`N/A`).

### `input`: is the degraded input read from disk, or made from the ground truth?

Some projects read pairs of pictures from disk, the degraded one and the clean
one (MPRNet, Uformer, Restormer: a noisy photo and the same photo clean).
Others degrade the clean picture while training (RTN, GFPGAN, KAIR BlindSR).
DDC stores a checkerboard as the degraded input and a flat grey as the ground
truth, and asks for 8 items.

| What comes back as the input | Reading | Meaning |
|---|---|---|
| the checkerboard, in all 8 items | `stored` | the input is read from disk |
| no checkerboard, in any item | `made` | the input is made from the ground truth (a degraded grey) |
| the checkerboard in some items only | not settled | reported as such, with the 8 readings |

### `patch` and `short_side`: the size of what is delivered

Most loaders cut a square of fixed size out of each picture (MPRNet 128,
BasicSR 256, GFPGAN 512). DDC stores pictures of six sizes, a 512 × 512 square
and five of other proportions (480 × 854, 480 × 640, ...), and measures the
ground truth that comes back.

| The six pictures arrive as | `patch: 256` |
|---|---|
| 256 × 256, all six | `PASS` |
| one of them at its stored size | `FAIL`: the loader did not cut it |

`short_side` is for loaders that resize the shorter side to a value and keep
the proportion: `short_side: 256` requires that the shorter side of all six is 256.

### `scale`: how much bigger the ground truth is than the input

For super-resolution. DDC divides the height of the delivered ground truth by
that of the delivered input: VRT delivers 256 and 64, so 4; KAIR BlindSR 288
and 72, also 4. For restoration at the same size, `scale: 1`.

### `content`: is the picture cut, resized or stretched?

DDC draws bars of known width (for example 12 pixels across and 20 down) in
pictures of five proportions, and measures their width in what comes back.

| Bars across | Bars down | Reading | What the loader did |
|---|---|---|---|
| 12 → 12 | 20 → 20 | `crop` | cut out a piece; the picture keeps its scale |
| 12 → 6 | 20 → 10 | `rescale` | resized, keeping its proportion |
| 12 → 6 | 20 → 14 | `reshape` | stretched: a circle arrives as an ellipse |

In the studies most loaders crop; DiffuEraser rescales; E2FGVI, ProPainter,
DDColor, pix2pix and Zero-DCE reshape, since they resize every picture to one
fixed size whatever its proportion.

### `rotation`: do pictures arrive turned?

Augmentation can turn pictures. DDC looks at whether its bars arrive at an
angle. `none` requires that no item arrives turned, `present` that at least one
does, `allowed` accepts both. RTN's configuration turns pictures
(`use_rot: true`) and DDC saw 4 of 5 pictures turned: `rotation: allowed`
passes, `rotation: none` fails.

### `value_range`: which numbers the model receives

The same picture can reach the model as numbers from 0 to 255, from 0 to 1 or
from −1 to 1, depending on whether and how the loader divides. The picture
looks the same, but a model made for one of these conventions misreads the
others. DDC stores an image that holds pure black (0) and pure white (255),
asks the loader for one item, and reads the smallest and the largest number in
what comes back, in the input and in the ground truth. With
`value_range: [0, 1]`:

| The loader | Delivers | Verdict |
|---|---|---|
| divides by 255 | from 0 to 1 | `PASS` |
| does not divide | from 0 to 255 | `FAIL` |
| maps to −1…1 | from −1 to 1 | `FAIL` |
| divides by 255 twice | from 0 to 0.004 | `PASS`, see below |

In the studies: MPRNet and Uformer deliver from 0 to 1; ProPainter and E2FGVI
from −1 to 1; MMagic and Restormer from 0 to 255; DDColor gives its ground
truth in Lab colour, from −100.6 to 90.6.

The requirement asks that the numbers stay **inside** the range, not that they
reach its two ends, so a loader that divides twice still passes. The numbers it
delivered are in the report; from Python, `check_value_range` with
`require_range_extrema=True` also requires the black and the white to arrive
exactly at the two ends (table at the end of this page).

### `channels`

3 for colour, 1 for grey, 2 for the colour channels (ab) of a colourisation in
Lab. RRTN delivers 1 channel (grey film); DDColor and pix2pix deliver a ground
truth of 2 channels and an input of 1.

### `operator_order`: do the degradations run in a different order each time?

Projects that degrade the clean picture while training (blur, noise, JPEG,
downscaling) often shuffle the order of the degradations, so that the model
sees varied damage. DDC asks for 12 items and notes, in each one, the order in
which these functions ran.

| Orders seen in the 12 items | Reading |
|---|---|
| blur → noise → jpeg, jpeg → blur → noise, ... | `random` |
| blur → downsample → noise → jpeg, in all 12 | `fixed` |

RTN declares a random order, and its code draws one: `np.random.permutation`
in `VP_code/data/Data_Degradation/util.py`, line 786 (commit `54df594`). But
the function that applies the degradations, `degradation_v3` (line 572), takes
`distortion_types[i]`, the position in the loop, instead of
`distortion_types[distortion_index]`, the drawn one: the permutation is drawn
and never used. DDC saw blur → downsample → noise → jpeg in all 12 items, so
`operator_order: random` fails. The orders seen are in the certificate
(`orders_observed`) and, item by item, in the step-by-step record
(`.trace.md`).

DDC needs to see these functions: see [Which functions DDC watches](#which-functions-ddc-watches).

### `operations`: how many times an operation runs per frame

For example, sharpening the ground truth should happen once per frame:
`operations: {sharpen: 1}`. DDC counts the calls in the same 12 items and
divides by the frames delivered. In RTN each of the six watched operations
(sharpen, blur, downsample, noise, jpeg, color_jitter) ran once per frame.

## Which functions DDC watches

The contract says **what must happen** (the order changes; sharpening runs once
per frame). It does not say **where to look**: which functions are the
degradations is part of connecting the loader, so it goes where the loader is
connected.

**Through the wizard, nothing has to be named.** The wizard records every call
of the project's own code, and every call that code makes to other libraries
(OpenCV, NumPy, PIL). In RTN it recorded 91 functions, 39 of them RTN's own. Their names are the file
and the function, `VP_code/data/Data_Degradation/util.py:jpeg_artifact_v2`, or
the library function, `PIL.Image.resize`; a contract read through the wizard
names them that way (`operations: {"VP_code/data/Data_Degradation/util.py:add_sharpening": 1}`).
To also watch a function of an installed package, add it to the answers file:
`"observe": ["package.module:function"]`.

**Through an adapter, the adapter names them**, with a `CallRecorder`, in
`build`, once the project's module is imported:

```python
from treatment_identity.adapter import CallRecorder

self.recorder = CallRecorder()
#                   the module,  its function,     the name the contract uses
self.recorder.wrap(util,        "add_blur_fixed", "blur")
self.recorder.wrap(util,        "jpeg_artifact_v2", "jpeg")
```

Each call still runs unchanged; DDC only notes its name. The contract then uses
those names: `operations: {blur: 1}`. The adapter of Study 4
([`studies/old_film/vp_code.py`](../studies/old_film/vp_code.py)) watches seven
functions of the old-film systems this way.

**If nothing is recorded**, `operator_order` and `operations` are `SKIP`:
required, but not observable through this connection.

## The file

A contract is YAML (or JSON). At its top level:

| Key | Meaning |
|---|---|
| `requirements` | the requirements, by name (SPEC) |
| `from_config` | true (default) or false: also judge what the project's configuration states (wizard) |
| `ignore` | names of requirements the configuration states that should not be judged (wizard) |
| `vary` | {setting: [value, value, ...]}: run again with each value and report what changes (wizard) |

`from_config`, `ignore` and `vary` concern the wizard, which also reads
requirements from the project's configuration. Through an adapter, only
`requirements` is used.

## Where requirements come from

Every verdict names the source of its requirement, so a reader can check it.

1. **Your contract.** The source is the contract file.
2. **The project's configuration** (wizard only). The wizard reads these keys
   of the training configuration and judges them, naming the file and key
   (`options.yml: datasets.train.gt_size`). A contract can replace one (declare
   it again) or set it aside (`ignore: [patch]`).

| Requirement | Configuration keys read (regular expression) |
|---|---|
| `frames` | `num_frames?\|nframes` |
| `patch` | `gt_size\|gt_patch_size\|patch_size\|crop_size\|train_ps\|image_size\|img_size\|out_size\|h_size` |
| `short_side` | `resolution` |
| `scale` | `scale\|sf` |
| `rotation` | `use_rot` |
| `input` | `dataroot_lq\|dataroot_l\|lq_root\|input_dir\|lq_path` |

## Examples

**Image restoration with stored pairs** (MPRNet, Uformer, Restormer):

```yaml
requirements:
  input: stored          # the degraded images are read from disk
  patch: 128             # TRAIN_PS of the training configuration
  content: crop
  value_range: [0, 1]
  channels: 3
```

**Video restoration that degrades the ground truth on the fly** (the old-film
systems of the article: `studies/loaders/rtn/contract.yml`):

```yaml
# What no configuration states: the code draws a random start and a random
# permutation of the degradations.
requirements:
  window: moves
  operator_order: random
```

**Super-resolution that makes its input from the ground truth** (like KAIR BlindSR):

```yaml
requirements:
  patch: 320             # H_size of options/train_bsrgan_x4_psnr.json
  scale: 4
  input: made            # the low-resolution input is made from the ground truth
```

**Colourisation** (the input is the L channel, the ground truth the ab channels):

```yaml
requirements:
  channels: 2
  content: crop
```

**Through the wizard: add what the configuration does not state, set one
aside, and run again with a setting changed:**

```yaml
from_config: true
ignore: [rotation]
requirements:
  window: moves
vary:
  datasets.train.use_hflip: [true, false]
```

## Writing good requirements

* **Write down where each requirement comes from**, as a comment: the
  publication, the configuration, or the line of code that implies it. A
  requirement taken from the code checks the code against itself only where
  the code says one thing and does another (it draws a random start, then
  ignores it).
* **Require only what the experiment needs.** A requirement that is not
  declared is not a fault: its observation is in the profile, with no verdict.
* **One contract per condition.** If two conditions of an experiment must
  deliver different data, write a contract for each, or compare them with the
  separability check (below).

## Beyond the contract file: checks with their own options (Python)

Through an adapter, each check can also be called from Python with its own
arguments. These are the options behind the contract, and a few more:

| Check | Requirement passed as | What it adds |
|---|---|---|
| `check_temporal_window(adapter, work, num_frames=5)` | frames requested | the frame numbers of every draw in the evidence |
| `check_precomputed_input(adapter, work, declared=True)` | `declared`: the stored input must be read | replaces the generator by one that raises, when the adapter offers `disable_generator` |
| `check_target_transforms(adapter, work, recorder, "sharpen", expected=1, declared=True)` | times per frame; `declared=False` gives `UNDECL` | operations on the ground truth only |
| `check_operator_trace(adapter, work, recorder, {"blur", "jpeg"}, declared_policy="random_permutation")` | `fixed` or `random_permutation` | the orders of every draw |
| `check_value_range(adapter, work, ContentContract(...))` | `StreamContract(value_range=(0, 1), require_range_extrema=True)` | the 0/255 anchors must arrive at the bounds |
| `check_channel_content(adapter, work, ContentContract(...))` | `StreamContract(channels=3, require_distinct_channels=True)` | channels copied from a grey image fail |
| `check_content_scale(probes, declared="crop")` | `crop`, `rescale` or `reshape` | item by item: `check_content_scale_by_item` |
| `check_separability(build_a, build_b, declared="distinct")` | `distinct` or `same` | two conditions on the same fixtures and seeds |
| `check_geometry(delivered_shape, declared_shape=(180, 320))` | the shape used for scoring | evaluation, not training |

`StreamContract` takes `value_range`, `require_range_extrema`, `require_finite`,
`channels`, `require_distinct_channels` and the tolerances `range_atol` and
`channel_atol`; `ContentContract(lq=..., gt=...)` holds one for the input and
one for the ground truth. `python -m treatment_identity check --strict` runs the
first three of these from a contract file. [examples/02_check.py](../examples/02_check.py)
uses them; their docstrings give every argument.

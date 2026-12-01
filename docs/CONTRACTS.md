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

| Requirement | Values | Example | How DDC judges it | Judged through |
|---|---|---|---|---|
| `frames` | a whole number ≥ 1 | `frames: 5` | frames in each delivered item, read on the frame-window fixture | adapter, wizard |
| `window` | moves \| fixed | `window: moves` | frame window fixture, 8 draws, every delivered frame read back to its number: 'moves' if more than one distinct window appears; not applicable (N/A) to single images | adapter, wizard |
| `patch` | a whole number, or [height, width] | `patch: 256` | the size of the delivered ground truth, for the 512 x 512 stream fixture and the five content fixtures of different proportions: all must have this size | adapter, wizard |
| `short_side` | a whole number | `short_side: 256` | the shorter side of the delivered ground truth, for the same six stored sizes | adapter, wizard |
| `scale` | a whole number ≥ 1 | `scale: 4` | height of the delivered ground truth / height of the delivered input | adapter, wizard |
| `input` | stored \| made | `input: stored` | a checkerboard stored as the input, a flat grey as the ground truth, 8 draws: 'stored' if the checkerboard comes back in all 8, 'made' if in none | adapter, wizard |
| `rotation` | none \| present \| allowed | `rotation: none` | content fixtures that arrive turned: 'none' requires none, 'present' at least one, 'allowed' accepts either | adapter, wizard |
| `content` | crop \| rescale \| reshape | `content: crop` | measured period / drawn period on each axis of the content fixtures at five proportions: both 1 is a crop, equal a rescale, different a reshape | adapter, wizard |
| `value_range` | [low, high] | `value_range: [0, 1]` | smallest and largest delivered value of every stream, on the stream fixture | adapter, wizard |
| `channels` | a whole number ≥ 1 | `channels: 3` | channels of the delivered ground truth (or of the input, when there is no ground truth) | adapter, wizard |
| `operator_order` | fixed \| random | `operator_order: random` | 12 draws while the operations are recorded: 'fixed' if they ran in the same order in every draw. Needs recorded operations: an adapter with a CallRecorder, or the wizard | adapter with a CallRecorder, wizard |
| `operations` | {function: times per delivered frame} | `operations: {sharpen: 1}` | how many times each named recorded function ran per delivered frame | adapter with a CallRecorder, wizard |

Notes:

* `window` is not applicable (`N/A`) to a loader that delivers single images.
* `operator_order` and `operations` need the operations to be recorded: through
  the wizard always; through an adapter, only for the functions it wraps with a
  `CallRecorder` (see [HOW_IT_WORKS.md](HOW_IT_WORKS.md)). Otherwise the
  status is `SKIP`: required, but not observable.
* `patch` and `short_side` are compared on six stored sizes (one square, five
  proportions): a loader that delivers the stored size, rather than cropping
  or resizing to the configured one, fails.
* `value_range` is read on the raw delivered values: a loader that returns
  [0, 255] where [0, 1] is required fails, even though the pictures look the same.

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

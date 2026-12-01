# Putting DDC into your project

DDC checks what a training data loader actually delivers to the model. It runs
the loader on small synthetic inputs (*fixtures*) whose content tells what was
done to them, writes a **profile** of the delivery, and, when you declare
requirements, a **certificate** with a verdict for each one. It trains nothing,
needs no GPU and does not change your code.

This guide takes you from installation to the first report on your own
project. If you have not done so, run the [examples](../examples/README.md)
first: they show every step on a small project in about two minutes.

## 1. What you need

* Your project **installed and working** in a Python environment: DDC executes
  your loader as it is, so whatever your training script needs to start, DDC
  needs too (its packages, its configuration files; not your data).
* Python ≥ 3.8. DDC adds NumPy, OpenCV and jsonschema; the wizard needs
  PyTorch, which your project already has.
* A CPU. A run takes seconds through an adapter, tens of seconds through the
  wizard.

## 2. Install

In the environment where your project runs:

```bash
pip install "git+https://github.com/uselessai/treatment-identity.git@v1.17.0"
treatment-identity-selftest          # must end with "SELF-TEST PASSED"
```

The self-test checks, in your environment, that each check of DDC fails on a
loader with the defect it targets and passes on one without it (see
[VALIDATING_DDC.md](VALIDATING_DDC.md)).

## 3. Choose how to connect

|  | **Wizard** | **Adapter** |
|---|---|---|
| What you write | nothing; you give the training command and answer what the wizard cannot read | a Python class with two methods (40 to 166 lines in the article's 16 loaders, most of it preparing files) |
| Requirements | read from your configuration, plus a contract file if you want | a contract file, or arguments of each check |
| Extra | checks that the delivery follows each configured value, and which true/false settings change it | every check, including comparing two conditions and the evaluation geometry |
| Time per run | 10 to 47 s in the article (it runs everything your script does before the loader) | 5 to 31 s for the profile, under 7 s for all checks |
| Start with it when | your project trains from a command and a configuration file | the wizard cannot reach your loader, or you want the full set of checks |

In the article (Study 5) the wizard connected to 26 of 27 loaders with at most
four answers each; 14 needed no answer about the loader.

## 4a. The wizard: no code

```bash
python -m treatment_identity.wizard --cwd /path/to/your/project \
    --answers ddc_answers.json \
    --profile out/profile.json --certificate out/certificate.json \
    --follow-config \
    -- python train.py -opt options/train.yml       # your training command, as you run it
```

What happens:

1. The wizard runs your command in this process. When your script creates the
   PyTorch `DataLoader` of the training set, the wizard keeps the dataset your
   code built from your configuration and **stops the run before any training
   step**.
2. From then on, every image, video or ZIP of frames that the dataset opens
   under its data folders is served from a DDC fixture. Your paths, file lists
   and options need no change, and none of your images is read.
3. It writes the profile, judges the requirements your configuration states
   (patch size, frames per item, scale, rotations, stored input; each verdict
   names the file and key), and with `--follow-config` changes each configured
   value (in memory; no file is modified) and checks that the delivery follows.

**Questions.** What the wizard cannot read, it asks once, in the terminal, with
a proposal (Enter accepts it); answers are saved in `ddc_answers.json`, so the
next run asks nothing. Without a terminal it stops with exit status 2 and
prints the question; add the answer to the file (`"detected"` accepts the
proposal) and run again. The usual ones:

| Answer | When it is asked |
|---|---|
| `data_roots` | the configuration names no data folder, or several: `{"/abs/path/gt_folder": "gt", "/abs/path/lq_folder": "lq"}` |
| `target_key`, `input_key` | the item is a tuple or its entries have no recognisable names (`0`, `1`; for inpainting `{"masked_by": "mask"}`) |
| `layout:<folder>` | the data folder does not exist on this machine: `{"images": 16, "ext": ".png"}` or `{"clips": 4, "frames": 100}` |
| `min_frame_size` | only the code sets the patch the loader crops |
| `setup` | Python lines to run first, for what the environment lacks |

**A contract** adds what no configuration states, for example that the frame
window must move (every requirement and its values: [CONTRACTS.md](CONTRACTS.md),
or `python -m treatment_identity requirements`):

```yaml
# contract.yml, passed with --contract contract.yml
requirements:
  window: moves            # 'moves' or 'fixed'
  content: crop            # 'crop', 'rescale' or 'reshape'
  input: stored            # 'stored' or 'made'
  value_range: [0, 1]
  channels: 3
  operator_order: random   # judged on every call the wizard recorded
```

**What the wizard cannot reach**: data kept in HDF5 or LMDB (point the
configuration to folders of images instead), and datasets that read all their
data when they are built (their items never open a file, so the fixtures
cannot reach them; the wizard says so). Then use an adapter.

The wizard never deletes anything. Files it had to create (stand-ins for
absent data folders, configuration copies, whatever your script writes before
its loader) are listed in `ddc_answers.created.txt`.

## 4b. The adapter: two methods

Copy [`examples/TEMPLATE_adapter.py`](../examples/TEMPLATE_adapter.py) next to
your project and fill in the four TODOs. The whole contract between DDC and
your code is:

```python
from treatment_identity.adapter import Sample

class MyAdapter:
    name = "my_project.TrainDataset"

    def __init__(self):
        from my_project.data import TrainDataset       # your ORIGINAL class, imported
        self._cls = TrainDataset

    def build(self, spec):
        # DDC has written a fixture: clips of numbered PNG frames in
        #   spec.gt_root/clip_000/00000000.png ...   (ground truth)
        #   spec.lq_root/clip_000/00000000.png ...   (stored degraded input, same names)
        # Build your loader as your training script does, on these folders.
        return self._cls({"dataroot_gt": str(spec.gt_root),
                          "dataroot_lq": str(spec.lq_root),
                          "num_frame": spec.num_frames, "gt_size": 128})

    def sample(self, loader, index):
        item = loader[index % len(loader)]             # your __getitem__, unchanged
        return Sample(lq=item["lq"], gt=item["gt"])    # which entry is the input, which the GT
```

`build` and `sample` are all DDC calls. The fixtures, the repeated draws, the
seeds, the checks, the profile, the certificate and the report are DDC's.
[HOW_IT_WORKS.md](HOW_IT_WORKS.md) explains, line by line, which code is
yours, which is DDC's and which is your project's, on the article's MPRNet
adapter.

What usually takes the lines of an adapter (from the article's 16 loaders):

| Your loader expects… | In `build` |
|---|---|
| folders with other names (`input/` and `target/`) | link the fixture's PNG files there (`Path.symlink_to`) |
| a list of files or clips (`meta_info.txt`, `train.json`) | write that file from the fixture's folders |
| one ZIP per clip, or JPEG files | write them from the fixture |
| options from a YAML file or the command line | build the options dict or namespace with your configuration's values |
| a patch larger than a small fixture | ask for the largest patch the fixture holds (see `fitted` in `examples/toy_adapter.py`) |
| an item that is a tuple | in `sample`, unpack it in the order your loader returns it |

Then, from the terminal ([COMMAND_LINE.md](COMMAND_LINE.md) has every option):

```bash
python -m treatment_identity profile --adapter my_adapter.py:MyAdapter --out out
python -m treatment_identity check --adapter my_adapter.py:MyAdapter --contract contract.yml --out out
```

or in Python:

```python
from treatment_identity.profile import describe_loader
from treatment_identity.report import write_profile
write_profile(describe_loader(MyAdapter()), "out/profile.json")   # also writes out/profile.md
```

and, with requirements (as in [`examples/02_check.py`](../examples/02_check.py)):

```python
from treatment_identity import Certificate
from treatment_identity.requirements import combine, judge, load_contract

adapter = MyAdapter()
profile = describe_loader(adapter)
cert = Certificate(adapter.name, "the requirements of contract.yml")
for result in judge(profile, combine({}, load_contract("contract.yml"), "contract.yml")):
    cert.add(result)
cert.profile = profile
cert.write("out/certificate.json")      # also writes certificate.md and certificate.checks.csv
```

**Operations and their order** are not visible in the delivered images. To
have them counted, wrap the functions your loader calls (they still run
unchanged; each call is noted):

```python
from treatment_identity.adapter import CallRecorder
from my_project import degradations                    # your module

class MyAdapter:
    def __init__(self):
        ...
        self.recorder = CallRecorder()                 # DDC looks for this attribute
        self.recorder.wrap(degradations, "add_blur", "blur")
        self.recorder.wrap(degradations, "add_jpeg", "jpeg")
```

## 5. Read the results

Open the `.md` next to each JSON, and `.trace.md` to follow what DDC did with
your loader, step by step. [READING_THE_RESULTS.md](READING_THE_RESULTS.md)
explains every part, and [VALIDATING_DDC.md](VALIDATING_DDC.md) how to check
that the checks themselves are right, including on your own loader.

## Problems seen in the article's 27 projects

| Symptom | Cause | What to do |
|---|---|---|
| `ImportError` of a package the training loader does not use | the package imports it at the top | stub it in `setup` (wizard) or before the import (adapter) |
| the wrong project's module is imported | two projects ship a package with the same name (`basicsr`, `core`, `utils`) | remove it from `sys.modules` and put your project first on `sys.path` before importing |
| `AttributeError: module 'numpy' has no attribute 'int'` | code written for an older NumPy or Matplotlib | restore the removed name in memory (`np.int = int`) and note it |
| the loader fails on the window or stream fixture | the fixture (64 to 512 px) is smaller than the patch | ask for a smaller patch in `build`; the wizard pads the fixture by itself |
| "the dataset read no data file" | the dataset loads all data when it is built | use an option that reads on demand, or an adapter |
| the run needs a GPU | the script moves the model to CUDA before the loader | the wizard neutralises `.cuda()` on a CPU; with an adapter the model is never built |

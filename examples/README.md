# Examples: DDC on a small project, from the first run to the validation of its checks

This folder lets you try DDC end to end in a few minutes, on a CPU, without
installing any third-party project. `toy_project/` plays the part of *your*
project: a small video-restoration training loader (`data.py`), its training
script (`train.py`) and its configuration (`options.yml`), written the way the
loaders DDC was evaluated on are written. Nothing in it knows about DDC.

Every step writes JSON (the record), a Markdown report next to it (what a
person reads) and, for verdicts, a CSV with one row per check. **A copy of the
outputs of one run is in [`sample_output/`](sample_output/)**, so you can read
them on GitHub before running anything.

## Run it

From a clone of the repository, in an environment with Python ≥ 3.8, NumPy,
OpenCV, PyTorch and PyYAML:

```bash
pip install -e .                 # DDC itself (or skip it: the examples find the package in the clone)
bash examples/run_all.sh         # the six steps below, about three minutes on one CPU core
```

or one step at a time:

| Step | Command | What it shows | Read |
|---|---|---|---|
| 1 | `python examples/01_profile.py` | **The profile**: what the loader delivers, with no requirement and no verdict | `out/profile.md` |
| 2 | `python examples/02_check.py` | **Requirements and verdicts**: the delivery against `contract.yml` | `out/certificate.md`, `out/certificate.checks.csv` |
| 3 | `python examples/03_mutants.py` | **Validating the checks**: six copies of `data.py` with one line broken each; each must fail its own check and no other | `out/mutants.md` |
| 4 | `python examples/04_inspect.py [--mutant frozen_window]` | **Looking for yourself**: the images the loader delivered on each fixture, next to the value DDC reads from them | `out/inspect/inspect.md` |
| 5 | `bash examples/05_wizard.sh` | **No adapter**: DDC runs the project's own `python train.py -opt options.yml`, reads requirements from `options.yml`, and checks that the code follows each configured value | `out/wizard_certificate.md` |
| 6 | `bash examples/06_command_line.sh` | **The command line**: the same with `python -m treatment_identity profile / check / report / selftest`, including a contract the loader does not meet (exit status 1) | `out/cli/` |

## The files

| File | What it is |
|---|---|
| `toy_project/` | The project being checked. `python toy_project/make_data.py && cd toy_project && python train.py -opt options.yml` trains it for a few steps, so you can see it works on its own. |
| `toy_adapter.py` | **What you write** to connect DDC to a loader (about 25 lines of code): `build` makes the project's loader on DDC's fixture, `sample` returns one item. |
| `TEMPLATE_adapter.py` | The same, as a template with four TODOs, to copy next to your own project. |
| `contract.yml` | The requirements of the experiment, for step 2 and 3. |
| `contract_wizard.yml` | The requirements the configuration does not state, for step 5. |
| `contract_wrong.yml` | Requirements the toy loader does not meet, to see a FAIL (step 6). |
| `01_profile.py` … `06_command_line.sh` | The steps above; each has `--help`. |
| `sample_output/` | The outputs of one run (absolute paths of the machine replaced by `<treatment-identity>`). |

## What to look at

* `sample_output/certificate.trace.md`: **what DDC did, step by step**: every
  fixture, every call to the loader with what it returned and a thumbnail,
  what DDC read from it, and where each verdict was reached.
* `sample_output/certificate.md`: the result first, then **"Can these checks be
  trusted?"** (the self-test of DDC run when the report was written, and how DDC
  was validated), then every verdict, which opens to show the requirement, its
  source, what DDC ran, what it observed, the rule and the raw evidence.
* `sample_output/mutants.md`: the validation of the checks on this loader.
  Every broken copy fails exactly its own check; the original passes all.
* `sample_output/inspect_frozen_window/inspect.md`: what a loader with a frozen
  window delivers (the same five frames in every draw), as images.
* `sample_output/wizard_certificate.md`: every requirement names the file and
  key it comes from (`options.yml: datasets.train.num_frame`, or the contract),
  and `follows:*` shows that the delivery changes when a configured value does.

To do the same on your own project, see [`docs/GETTING_STARTED.md`](../docs/GETTING_STARTED.md).

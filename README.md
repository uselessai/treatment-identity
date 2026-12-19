# treatment-identity: the data-delivery checker (DDC)

**Start here.**

| I want to… | Read |
|---|---|
| try it from the terminal, with `--help` and examples for every command | [`docs/COMMAND_LINE.md`](docs/COMMAND_LINE.md) (`python -m treatment_identity --help`) |
| see DDC work end to end, in three minutes, on a small project | [`examples/`](examples/README.md) (`bash examples/run_all.sh`), and the outputs of one run in [`examples/sample_output/`](examples/sample_output/) |
| put DDC into my own project | [`docs/GETTING_STARTED.md`](docs/GETTING_STARTED.md) |
| write a contract: every requirement I can declare, and how DDC judges it | [`docs/CONTRACTS.md`](docs/CONTRACTS.md) (`python -m treatment_identity requirements`) |
| understand what the outputs say, and follow what DDC did step by step | [`docs/READING_THE_RESULTS.md`](docs/READING_THE_RESULTS.md) |
| know whether the checks themselves can be trusted | [`docs/VALIDATING_DDC.md`](docs/VALIDATING_DDC.md) |
| understand the fixtures, the adapter and how the output is collected | [`docs/HOW_IT_WORKS.md`](docs/HOW_IT_WORKS.md) |
| see the command lines of every project of the article (adapter and training command) | [`studies/COMMANDS.md`](studies/COMMANDS.md) |
| see the wizard on every project of the article: the call, what had to be answered, what it printed and wrote | [`studies/wizard/README.md`](studies/wizard/README.md) |
| see each architecture of the article: its contract, its results and reports, its commands | [`studies/loaders/`](studies/loaders/README.md), and the tables of the studies in [`studies/data_1.14.0/`](studies/data_1.14.0/README.md) |

> **Release 1.17.2 (2026-12-19).** The code of DDC is unchanged. The public
> tree no longer holds paths of the study machine: the adapters find the
> inspected projects through `DDC_PROJECTS`, and the wizard's trials read the
> machine's paths from an untracked file (`studies/wizard/paths.example.env`).
> The publications of the documentary audit are no longer redistributed;
> `studies/old_film/documents/corpus/SOURCES.md` identifies each one by DOI and
> keeps the hash of the inspected copy.
>
> **Release 1.17.1 (2026-12-04).** Reports for readers who do not know the
> code: every profile and certificate report speaks of its own run only, in
> plain words, with a summary, the frames of every item, and each technical
> detail (versions, seeds, fingerprints, record fields) explained where it
> appears. The profile asks the loader for the same 8 items twice with the same
> seed and compares their fingerprints (`repeat`), so whether a loader repeats
> itself is measured, not assumed. DDC can be run by an AI coding assistant:
> [`AGENTS.md`](AGENTS.md) holds its rules and
> [`docs/USING_WITH_AI.md`](docs/USING_WITH_AI.md) the prompt. Every
> architecture of the article was run again with 1.17.1, through its adapter
> and through the wizard (in copies of the projects), in
> `studies/loaders/<loader>/results/rerun_1.17.1/`; the results of the
> article's studies are unchanged.
>
> **Release 1.17.0 (2026-12-01).** A command line: `python -m treatment_identity
> <command>` (or `treatment-identity <command>` once installed) with `profile`,
> `check`, `wizard`, `report`, `selftest` and `requirements`, each with `--help`
> and examples; `check` exits with status 1 when a requirement is contradicted,
> for CI jobs, and with status 2, saying what is wrong, when the contract has a
> problem. `--out` names one folder for everything a run writes. Every
> requirement a contract can declare is explained in
> [`docs/CONTRACTS.md`](docs/CONTRACTS.md) (`requirements --template` prints a
> contract to fill in). The article's studies have one folder per architecture
> ([`studies/loaders/`](studies/loaders/README.md)), and
> [`studies/COMMANDS.md`](studies/COMMANDS.md) gives, for every project, the
> wizard with and without a contract and the adapter with and without one.
> Guide: [`docs/COMMAND_LINE.md`](docs/COMMAND_LINE.md). The results of the
> article's studies are unchanged.
>
> **Release 1.16.0 (2026-12-01).** Next to every report DDC writes what it did,
> step by step (`<name>.trace.md`, with `.trace.jsonl` and thumbnails): every
> fixture it wrote, every call to the loader's `build` and `sample` with what
> the loader returned (shape, type, range and a thumbnail), the files the
> loader opened, the operations recorded, what DDC read from each item, every
> change it made to the execution (functions wrapped, a generator replaced,
> the training command stopped) and where each verdict was reached
> (`treatment_identity/trace.py`). The results of the article's studies are
> unchanged.
>
> **Release 1.15.0 (2026-11-30).** Every certificate is written with a
> readable Markdown report next to it (`certificate.md`) and a CSV with one row
> per check (`certificate.checks.csv`); the wizard writes one for its profile
> too, and `python -m treatment_identity.report <file.json>` writes one for any
> earlier record. Each report shows the self-test of DDC run in the environment
> where it was written, and traces every verdict to its requirement, source,
> rule and evidence. Records now name the DDC version and commit that wrote
> them, and the command. The wizard draws items from the project's folder, so
> datasets that open relative paths when an item is drawn are reached when the
> wizard is started from elsewhere. New: `examples/` (a small project, its
> adapter, checks, a mutation test of the checks, an inspector of what was
> delivered, the wizard) and `docs/`; the studies' results have readable
> reports (`studies/data_1.14.0/README.md`). The results of the article's
> studies are unchanged: they are those of release 1.14.0 (`studies/data_1.14.0`).
>
> **Release 1.14.1 (2026-11-10).** The studies add a comparison with other
> tools (Study 6 of the accompanying article): what ruff, pylint, Deepchecks,
> Evidently and hand-written tests report on five defects that DDC detects, in
> the released loaders and in copies with one line corrected
> (`studies/compare_tools.py`, `studies/compare_tools_external.py`,
> `studies/data_1.14.0/comparison/`). The package is unchanged from 1.14.0.
>
> **Release 1.14.0 (2026-11-03).** Connected through the training command, DDC
> records every call of the project's own code while the loader builds a
> sample, and every call that code makes into other code (OpenCV, NumPy, ...),
> without anything being named. The profile counts each function per delivered
> frame and tells, for each function, whether the calls it makes ever ran in a
> different order, so a fixed or a random order of operations is seen without
> an adapter. All studies of the accompanying article were rerun with this
> release.
>
> **Release 1.13.0 (2026-11-02).** DDC connects to a loader through the
> project's own training command, without an adapter
> (`python -m treatment_identity.wizard`): it asks only what it cannot read from
> the configuration or the samples, judges the requirements the configuration
> states, and with `--follow-config` checks that the delivery follows each
> configured value and reports which true/false settings change it. A contract
> file adds, replaces or sets aside requirements. DDC runs on Python 3.8 and
> later. All studies of the accompanying article were rerun with this release,
> with a fifth study on connecting through the training command.
>
> **Release 1.12.0 (2026-10-29).** The profile, written on every run, also
> gives how many times each recorded operation runs per delivered frame and
> whether a stream's channels are identical. All studies of the accompanying
> article were rerun with this release; their scripts, adapters and results
> are in [`studies/`](studies/README.md).
>
> **Release 1.11.0 (2026-10-28).** Every run now describes what the loader
> delivered (`treatment_identity.profile`), and the certificate carries that
> profile next to the verdicts (schema 1.3; schema-1.2 certificates still
> validate). `content_scale` probes five source shapes (16:9, 4:3, 1:1, 3:4,
> 9:16) and tells the two axes apart by waveform after any colour conversion.

## What it is

Verify that the treatment an experiment declares is the treatment its data
path delivers.

DDC runs a training loader on small synthetic fixtures through a short
adapter, without changing the loader. It always describes what the loader
delivered: sample shapes, values and channels, whether the input was read or
built, the frame window, the order of operations and the scale of the content.
When a contract declares what the experiment requires, it also compares the
delivery with each requirement and issues a verdict. Results and their
evidence are written to a treatment certificate.

## Install

DDC needs Python 3.8 or later, and installs NumPy, OpenCV and jsonschema. It
runs on a CPU and trains nothing. Install it in the environment where the
project you want to check already runs, since DDC builds that project's loader:

```bash
pip install "git+https://github.com/uselessai/treatment-identity.git@v1.17.2"
treatment-identity-selftest        # should end with "SELF-TEST PASSED"
```

To work on DDC, or to rerun the studies of the article, install it from a
clone:

```bash
git clone https://github.com/uselessai/treatment-identity.git
cd treatment-identity
pip install -e .
python -m unittest discover -s tests
```

## Quick start

Write an adapter: two methods that build the project's loader on the fixtures
DDC supplies and return one sample from it.

```python
from pathlib import Path
from treatment_identity import Certificate, Sample, check_temporal_window
from my_project.data import TrainDataset          # the loader being checked

class MyAdapter:
    name = "my_project.TrainDataset"

    def build(self, spec):                         # spec.gt_root, spec.lq_root: fixture folders
        return TrainDataset(gt_root=spec.gt_root, lq_root=spec.lq_root,
                            num_frames=spec.num_frames)

    def sample(self, loader, index):
        item = loader[index]
        return Sample(lq=item["lq"], gt=item["gt"])

adapter = MyAdapter()
cert = Certificate("my_project", "windows of 5 frames sampled over the clip")
cert.add(check_temporal_window(adapter, Path("ddc_work")))   # a check against a requirement
cert.describe(adapter)                             # the profile: what the loader delivered
cert.write("certificate.json")                    # also writes certificate.md and certificate.checks.csv
print(cert.summary())
```

The profile alone, with no requirement, is
`treatment_identity.profile.describe_loader(adapter)`;
`treatment_identity.report.write_profile(profile, "profile.json")` writes it
with its report. The adapters of the
article's sixteen loaders, in `studies/adapters/`, are worked examples.

## Using DDC with an AI coding assistant

An assistant that can read files and run commands (Claude Code, Codex CLI,
Cursor's agent, Gemini CLI...) can connect DDC to your project and produce the
report. Clone this repository, open the assistant where it can see both your
project and the clone, and paste the prompt in
[docs/USING_WITH_AI.md](docs/USING_WITH_AI.md) with your project's path,
environment, training command and declared requirements.
The assistant follows [AGENTS.md](AGENTS.md): it does not modify your project,
takes the requirements from what you declare and not from what DDC observes,
and reports failures instead of making them pass. Read the adapter and the
contract it writes before trusting the verdicts.

## Ways to use DDC

| | What you write | What you get | Machine time per run |
|---|---|---|---|
| Adapter | a Python class with `build` and `sample` (40 to 195 lines for the article's loaders) | the profile; verdicts for the requirements you pass to each check | seconds: only the loader is built |
| Wizard | nothing but the training command; answers to the questions it cannot settle (0 to 4 for the article's loaders) | the profile; verdicts for the requirements the configuration states | tens of seconds to minutes: everything the command does before its loader runs |
| + contract | a YAML file of requirements (`--contract`) | verdicts for your requirements as well, replacing or setting aside configured ones | the same |
| + `--follow-config` | the flag | for every configured value: whether the delivery follows a changed value; for every true/false setting of the loader: whether switching it changes the delivery | one more run per setting |

The adapter is the fastest and the most complete: every check, including
separability and the evaluation geometry, takes requirements through it. The
wizard needs no code, and is slower because it runs the project's command up
to the loader, building the model, the trainer and whatever else comes first.

### The wizard

```bash
python -m treatment_identity wizard --cwd /path/to/project --answers ddc.json --out ddc_out \
    -- python train.py -opt options/train.yml
```

It runs the command in-process until the training `DataLoader` is about to be
created. At that moment it keeps the dataset the project built from its own
configuration and stops the run, so training never starts; loaders of
validation sets are built as usual and the run continues to the training one.
Every image, video or ZIP archive the dataset then reads under its data
folders is served from the DDC fixture at read time, so no path, option name
or framework has to be translated, and none of the project's own pixels are
read. A dataset that loads all its data when it is built reads nothing later,
and the wizard reports that the fixtures cannot reach it.

Data folders, their layout, the input scale, the patch size and which entries
of an item are the input and the target are read from the configuration and
the item itself. What cannot be read there is asked in the terminal, with any
value the wizard proposes (Enter accepts it); answers are kept in the answers
file and the run continues. The next run asks nothing. Without a terminal the
run stops with exit status 2 at the first question, which is printed with its
proposal, until the answer is added to the file (`"detected"` accepts the
proposal).

| Answer | Meaning |
|---|---|
| `data_roots` | `{folder: "gt" or "lq"}`: the training data folders and the stream each holds |
| `layout:<folder>` | stand-in layout for a folder absent on this machine: `{"images": n}`, `{"clips": n, "frames": n}`, `{"zips": [...]}` or `{"videos": [...]}` |
| `lq_scale`, `min_frame_size` | how much smaller a stored input is; the patch the loader crops |
| `target_key`, `input_key` | entries of an item; for inpainting the input can be `{"masked_by": <mask entry>}` |
| `set` | values of the configuration named on the command line to change, in a copy |
| `set_in` | `{"<file>:<key>": value}`: a value of any configuration file, supplied when the run reads it |
| `files` | small files, such as a clip index, the run should read |
| `setup` | Python lines run before the command, for what the environment lacks |
| `observe` | `"module:function"` names outside the project's code whose calls the profile counts; the project's own code is recorded without naming |

While the loader builds a sample, the wizard records every call of a function
defined in the project's folder, or in a folder the project or its `setup`
lines put on the module search path, and every call such a function makes into
other code, but nothing inside that other code. The profile gives how many
times each function ran per delivered frame and in how many draws, and, for
each function, whether the calls it makes ran in the same order in every draw:
a pair of them that ran in one order in one call and in the other order in
another changes order. A fixed sequence with optional steps therefore reads as
fixed, and a sequence drawn at random as changing.

The wizard never deletes anything. Stand-in files for absent data folders,
configuration copies and whatever the training command creates as it starts
are listed in `<answers>.created.txt`, to be removed by hand.

### Requirements: the configuration and a contract

A training configuration states part of what the loader must deliver. The
wizard reads these values and judges each against the profile, naming the file
and key it comes from:

| Requirement | Read from keys such as | Compared with |
|---|---|---|
| `patch` | `gt_size`, `patch_size`, `crop_size`, `train_ps`, `out_size`, `H_size` | every delivered size, for six stored sizes |
| `short_side` | `resolution` | the shorter delivered side |
| `frames` | `num_frame`, `nframes` | frames per item |
| `scale` | `scale` | target size over input size |
| `rotation` | `use_rot` | rotated probes |
| `input` | `dataroot_lq` and similar | whether the stored input is read |

A contract adds what no configuration states, replaces a configured value, or
sets it aside:

```yaml
# contract.yml, passed with --contract contract.yml
from_config: true          # false: only the requirements below
ignore: [patch]            # configured requirements not to judge
requirements:
  frames: 5                # replaces the configured value
  window: moves            # 'moves' or 'fixed'
  input: stored            # 'stored' or 'made'
  content: crop            # 'crop', 'rescale' or 'reshape'
  value_range: [0, 1]
  channels: 3
  rotation: none           # 'none', 'present' or 'allowed'
  operator_order: random   # judged on the recorded calls
  operations: {sharpen: 1} # times per delivered frame
vary:                      # run again with each value, and compare
  --crop_size: [256, 128]  # an option of the command
  datasets.train.use_hflip: [true, false]
```

The same requirements can be judged on a profile from an adapter:
`treatment_identity.requirements.judge(profile, requirements)`.

### Does the code follow the configuration?

With `--follow-config` the wizard changes every configured value (halving the
patch and the number of frames, changing the scale, switching rotations), runs
again and checks that the delivery follows the new value. It also switches
every true/false setting of the loader's part of the configuration and reports
whether the delivery changes. A first run with nothing changed tells whether
the loader delivers the same values twice under the fixed seed; only then is
"changes nothing in the delivery" reported, and otherwise "changes nothing the
profile measures". Changed configurations are supplied to the project when it
reads them; no file on disk is modified.

## What it checks

| Gate | Executable assertion |
|---|---|
| `precomputed_input` | A configured pre-rendered input reaches loader output; an online generator sentinel fails if reached. |
| `temporal_window` | Delivered frame identities, window length and repeated sampling agree with the declared temporal contract. |
| `separability` | Exact unexpected equality fails; otherwise 16 matched seeds and a paired energy randomisation test evaluate the declared distributional threshold. |
| `target_transforms` | Observed target-side operations agree with the declared count and target applicability. |
| `operator_trace` | Realised operator order agrees with the fixed or random-permutation policy. |
| `value_range` | Values are finite, lie inside declared bounds and preserve required fixture anchors. |
| `channel_content` | Channel count and required per-channel signatures survive delivery. |
| `content_scale` | The content is cropped, rescaled evenly or reshaped, read from known spatial periods at five source shapes; rotations are reported. |
| `geometry` | Prediction/reference geometry satisfies the evaluation contract. |

These are bounded, contract-relative observations. Passing does not prove that
real data have correct labels, that normalisation statistics came from the
right population, or that optimisation is correct.

## Observation boundaries

Loader-driven gates observe `LoaderAdapter.sample()` and record
`boundary=loader_output`. Content assertions can also be installed immediately
after collation and before model invocation:

```python
from treatment_identity import (
    ContentContract,
    StreamContract,
    guard_training_step,
)

rgb01 = ContentContract(
    lq=StreamContract(
        value_range=(0.0, 1.0),
        channels=3,
        require_distinct_channels=True,
    )
)

@guard_training_step(contract=rgb01)
def model_step(batch):
    return model(batch.lq)
```

The guard checks the actual batch before delegating. A loader observation is
never relabelled as a pre-model observation. For non-standard batches, pass an
`extractor` that returns `Sample`.

## Content contracts

`StreamContract` supports:

- `value_range=(lo, hi)` and `require_finite=True`;
- `require_range_extrema=True` for purpose-built anchor fixtures;
- `channels=n`;
- `require_distinct_channels=True` for declared colour content;
- explicit numerical tolerances.

The tiled content fixture includes crop-stable all-zero/all-maximum pixels and
different patterns in all three channels. A silent `/255` conversion fails the
range anchors. Luminance replication fails pairwise channel separation.
Intended greyscale remains valid when one channel, or replicated luminance, is
what the contract actually declares.

## Source-clip escalation

The contract keeps three quantities separate:

- `num_frames`: frames one delivered sample must contain;
- `clip_length`: the source-clip length the subject declares it requires;
- `fixture_clip_length`: the length manufactured for one probe.

With no declared source requirement, a short-fixture abort triggers the ladder
`16, 32, 64, 100, 200`. If a longer fixture works, the gate reports `UNDECL`
with the shortest observed requirement. Escalation never writes the discovered
value back as a subject declaration. Campaign P enables this robust behaviour
by default; `--no-clip-escalation` is only a sensitivity mode.

## Separability design

The exact-equality discriminator is primary: arms declared distinct that agree
within tolerance in every matched draw fail without a p-value. When draws
differ, `distributional=True` computes a full-tensor energy statistic and a
paired randomisation p-value. A pass requires both the declared alpha and
minimum effect. A non-significant result means that the fixed design did not
establish separability; it is not proof of equal populations.

## Adapter surface

An adapter must build a subject loader and return one `Sample`:

```python
class MyAdapter:
    name = "project.Dataset"

    def build(self, spec):
        return Dataset(...)

    def sample(self, loader, index):
        item = loader[index]
        return Sample(lq=item["lq"], gt=item.get("gt"))
```

Optional methods expose the post-collate boundary or install a sentinel over
the online generator:

- `sample_training_step(loader, index)`;
- `disable_generator()`;
- `__len__()`.

## Studies of the article

The studies of the article, with their scripts, results and the command that
reruns all of them, are listed in [`studies/README.md`](studies/README.md).

## Environment reconstruction

`environment/` contains the exact Linux/x86-64 Conda artifact lock, exact pip
state, human-readable export, `usercustomize.py`, clean-build script and
logical-outcome verifier. The pip lock is an observed historical state and is
installed without dependency solving because the retained metadata is not
solver-consistent.

```bash
environment/create_and_validate.sh \
  /absolute/path/to/new/environment \
  /absolute/path/to/results
```

## Certificate status

- `PASS`: the applicable declaration matched delivery.
- `FAIL`: delivery contradicted a declaration.
- `UNDECL`: executable behaviour has no declaration to compare against.
- `N/A`: the contract explicitly makes the property inapplicable.
- `SKIP`: the adapter cannot expose the observation.

The profile is recorded whatever the statuses are: it says what was
delivered, and the statuses say whether that met the contract.

`ERROR` is intentionally not a gate status; it means no observation was
obtained. Certificates keep failed and undeclared gates separate.

## Citation

Use [CITATION.cff](CITATION.cff). The concept DOI
[10.5281/zenodo.21633585](https://doi.org/10.5281/zenodo.21633585) resolves to
the latest archived release; release 1.17.2 is archived at
[10.5281/zenodo.25421208](https://doi.org/10.5281/zenodo.25421208), release 1.17.1 at
[10.5281/zenodo.24844625](https://doi.org/10.5281/zenodo.24844625), release 1.17.0
at [10.5281/zenodo.24723125](https://doi.org/10.5281/zenodo.24723125), release 1.16.0
at [10.5281/zenodo.24702372](https://doi.org/10.5281/zenodo.24702372), release 1.15.0
at [10.5281/zenodo.24699711](https://doi.org/10.5281/zenodo.24699711), and release
1.14.1, whose results the accompanying article reports, at
[10.5281/zenodo.24121848](https://doi.org/10.5281/zenodo.24121848).

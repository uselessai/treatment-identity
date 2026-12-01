# mgfrofr: MgfrOFR

Old-film restoration · Study 4 · [wscffaa/MgfrOFR](https://github.com/wscffaa/MgfrOFR) at commit `0302b90142d6`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

**Its contract**, [contract.yml](contract.yml), written for the study (how to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md)):

```yaml
# What no configuration states: the frame window must change between draws,
# as the training code draws its starting frame at random, and the degradation
# operations must run in a random order, as it draws a random permutation.
requirements:
  window: moves
  operator_order: random
```


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/old_film/vp_code.py](../../../studies/old_film/vp_code.py) (class `VPCodeAdapter`).

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3, "dataset_module": "basicofr.data.rtn_dataset", "degradation_module": "basicofr.data.degradations.core", "degradation_path": "basicofr/data/degradations/core.py", "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/mgfrofr
```

With its contract ([contract.yml](contract.yml)):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3, "dataset_module": "basicofr.data.rtn_dataset", "degradation_module": "basicofr.data.degradations.core", "degradation_path": "basicofr/data/degradations/core.py", "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/mgfrofr/contract.yml --out ddc_out/mgfrofr
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/MgfrOFR
python -m treatment_identity wizard --cwd . --answers ddc_mgfrofr.json \
    --contract /path/to/treatment-identity/studies/loaders/mgfrofr/contract.yml \
    --follow-config --profile ddc_out/mgfrofr/profile.json \
    --certificate ddc_out/mgfrofr/certificate.json -- python train.py \
    -opt options/train/mgfrofr_a3_full.yml
```

The answers of the study: [answers.wizard.json](answers.wizard.json).
 Its training command does not run at the audited commit (its README names scripts/train.py, which is absent, and train.py imports basicofr.archs, which the repository does not contain), so it was not connected through the wizard.



### The wizard on this project, step by step

#### What had to be answered

The wizard asked 0 question(s): 0 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | not asked: found by the wizard and written to the answers file |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MgfrOFR/datasets/OldFilmRestoration/train/REDS/train_sharp) | `layout` | its proposal | not asked: found by the wizard and written to the answers file |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MgfrOFR/datasets/OldFilmRestoration/val/miniREDS/GT/val_sharp) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: found by the wizard and written to the answers file |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MgfrOFR/datasets/OldFilmRestoration/val/miniREDS/LQ/val_sharp_degraded) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: found by the wizard and written to the answers file |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: found by the wizard and written to the answers file |


**The run stopped with an error**:

```
  File "train.py", line 144, in <module>
    import basicofr.archs  # noqa: F401,E402
ModuleNotFoundError: No module named 'basicofr.archs'
```


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/mgfrofr/results/created.wizard.txt):
  /path/to/MgfrOFR/datasets/OldFilmRestoration/train/REDS/train_sharp (stand-in files added)
  /path/to/MgfrOFR/datasets/OldFilmRestoration/val/miniREDS/GT/val_sharp (stand-in files added)
  /path/to/MgfrOFR/datasets/OldFilmRestoration/val/miniREDS/LQ/val_sharp_degraded (stand-in files added)
Traceback (most recent call last):
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 196, in _run_module_as_main
    return _run_code(code, main_globals, None,
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 86, in _run_code
    exec(code, run_globals)
  File "treatment_identity/wizard.py", line 1423, in <module>
    raise SystemExit(_main())
  File "treatment_identity/wizard.py", line 1199, in main
    adapter = connect(cwd, command, answers)
  File "treatment_identity/wizard.py", line 1118, in connect
    dataset = capture_dataset(cwd, command, data, answers.data.get("setup"), others)
  File "treatment_identity/wizard.py", line 400, in capture_dataset
    runpy.run_path(command[0], run_name="__main__")
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 289, in run_path
    return _run_module_code(code, init_globals, run_name,
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 96, in _run_module_code
    _run_code(code, mod_globals, init_globals,
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 86, in _run_code
    exec(code, run_globals)
  File "train.py", line 144, in <module>
    import basicofr.archs  # noqa: F401,E402
ModuleNotFoundError: No module named 'basicofr.archs'
```


#### What it wrote

| File | What it holds |
|---|---|
| [questions.wizard.json](results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## 3. Results

| Result | What it holds | Readable report |
|---|---|---|
| [certificate.adapter.json](results/certificate.adapter.json) | certificate through the adapter, with the requirements of Study 4 | [certificate.adapter.md](results/certificate.adapter.md) · [certificate.adapter.checks.csv](results/certificate.adapter.checks.csv) |
| [questions.wizard.json](results/questions.wizard.json) | every question the wizard asked, and how it was answered |  |
| [console.wizard.txt](results/console.wizard.txt) | everything the wizard printed |  |
| [created.wizard.txt](results/created.wizard.txt) | what the wizard created in the project (nothing was deleted) |  |


**Study 4, through its adapter: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ⚠️ UNDECL | `precomputed_input` |  |  | no explicit applicability contract supplied |
| ❌ FAIL | `temporal_window` | consecutive frames, in a window that moves betwee… | [[0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, … | written in studies/old_film/audit_old_film.py |
| ⚠️ UNDECL | `target_transforms` | 0 |  | written in studies/old_film/audit_old_film.py |
| ❌ FAIL | `operator_trace` | random_permutation | ["blur->downsample->noise->jpeg"] | written in studies/old_film/audit_old_film.py |
| ✅ PASS | `value_range` | {"lq": {"range": [-1.0, 1.0], "extrema required":… | {"lq": [-0.7411764860153198, 0.9843137264251709], "gt": [-1… | written in studies/old_film/audit_old_film.py |
| ✅ PASS | `channel_content` | {"lq": {"channels": 3, "distinct": false}, "gt": … | {"lq": {"channels": [3], "smallest difference between chann… | written in studies/old_film/audit_old_film.py |
| ⚠️ UNDECL | `separability[MgfrOFR_vs_RTN]` |  |  | no cross-project distinction requirement supplied |
| ⚠️ UNDECL | `separability[MgfrOFR_vs_RRTN]` |  |  | no cross-project distinction requirement supplied |
| ⚠️ UNDECL | `separability[MgfrOFR_vs_MambaOFR]` |  |  | no cross-project distinction requirement supplied |
| ❌ FAIL | `geometry` | [180, 320] |  | written in studies/old_film/audit_old_film.py |


## 4. Its rows in the tables of the studies


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | not written | 0 | 0 |  | 0 | 0 |  | 0 | 0 |  | 0 |  |


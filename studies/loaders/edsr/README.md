# edsr: EDSR

Image super-resolution · Study 5 (held out) · [sanghyun-son/EDSR-PyTorch](https://github.com/sanghyun-son/EDSR-PyTorch) at commit `8dba5581a750`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 2 | `command line: scale` |
| `patch` | 96 | `command line: patch_size` |


## 2. How DDC was connected, and the commands to run it again

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/EDSR-PyTorch/src \
    --answers ddc_answers/edsr.json --out ddc_out/edsr/wizard \
    -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 \
        --reset --dir_data ../dataset
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/EDSR-PyTorch/src \
    --answers ddc_answers/edsr.json --out ddc_out/edsr/wizard --contract my_contract.yml \
    -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 \
        --reset --dir_data ../dataset
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 5 question(s): 5 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR": "gt", "/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV…` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 3 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic) | `layout` | `{"names": ["X2"], "frames": 16, "template": "{:08d}x2", "ext": ".png"}` | **typed by the person** |
| 4 | Which entry of a dataset item is the target? | `target_key` | `1` | **typed by the person** |
| 5 | Which entry of a dataset item is the model input? | `input_key` | `0` | **typed by the person** |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `2` | not asked: found by the wizard and written to the answers file |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `96` | not asked: found by the wizard and written to the answers file |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/edsr/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR (stand-in files added)
  /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic (stand-in files added)
command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000002x4.png'
command line: patch_size changed to 48: the delivery does not follow (observed None)
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic, /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR)
N/A   scale: declared 2 (command line: scale); no stored input and target pair is delivered
SKIP  patch: declared 96 (command line: patch_size); no delivered size was read
SKIP  command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000002x4.png'
FAIL  command line: patch_size changed to 48: the delivery does not follow (observed None)
```


#### What it wrote

Certificate: ❌ FAIL (1 FAIL, 1 N/A, 2 SKIP); 4.6 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## 3. Results

| Result | What it holds | Readable report |
|---|---|---|
| [profile.wizard.json](results/profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](results/profile.wizard.md) |
| [certificate.wizard.json](results/certificate.wizard.json) | requirements of the configuration and of the contract, values followed, switches (Study 5) | [certificate.wizard.md](results/certificate.wizard.md) · [certificate.wizard.checks.csv](results/certificate.wizard.checks.csv) |
| [questions.wizard.json](results/questions.wizard.json) | every question the wizard asked, and how it was answered |  |
| [console.wizard.txt](results/console.wizard.txt) | everything the wizard printed |  |
| [created.wizard.txt](results/created.wizard.txt) | what the wizard created in the project (nothing was deleted) |  |


**Run again with DDC 1.17.1, step by step.** The commands of section 2 were run again with DDC 1.17.1, which writes what it did, step by step, next to every report (`.trace.md`; thumbnails left out); the wizard ran in a copy of the project, with the answers of the study (`studies/wizard/rerun_in_copies.py`; the copy's paths are written `/path/to/`). The results of the study above were written by release 1.14.0, before step-by-step records existed.

|  | Report | Step by step | Record |
|---|---|---|---|
| wizard: what the loader delivers (profile) | [profile.md](results/rerun_1.17.1/wizard/profile.md) | [profile.trace.md](results/rerun_1.17.1/wizard/profile.trace.md) | [profile.json](results/rerun_1.17.1/wizard/profile.json) |
| wizard: the verdicts: configuration, contract, values changed | [certificate.md](results/rerun_1.17.1/wizard/certificate.md) | [certificate.trace.md](results/rerun_1.17.1/wizard/certificate.trace.md) | [certificate.json](results/rerun_1.17.1/wizard/certificate.json) |


**What it delivers** (profile through the wizard):

|  |  |
|---|---|
| frame window | not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, s… |
| input | not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, s… |
| content | not measurable: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not re… |
| operations | not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, s… |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ➖ N/A | `requirement:scale` | 2 |  | command line: scale |
| ⏭️ SKIP | `requirement:patch` | 96 |  | command line: patch_size |
| ⏭️ SKIP | `follows:scale` |  |  |  |
| ❌ FAIL | `follows:patch` |  |  |  |


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| Options | written | 3 | 2 | 4.6 | 0 |  | 0 | patch |


# mimounet: MIMO-UNet

Deblurring · Study 5 (held out) · [chosj95/MIMO-UNet](https://github.com/chosj95/MIMO-UNet) at commit `5c580135ed1c`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).


## 2. How DDC was connected, and the commands to run it again

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/MIMO-UNet \
    --answers ddc_answers/mimounet.json --out ddc_out/mimounet/wizard \
    -- python main.py --model_name MIMO-UNet --mode train --data_dir dataset/GOPRO
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/MIMO-UNet \
    --answers ddc_answers/mimounet.json --out ddc_out/mimounet/wizard \
    --contract my_contract.yml \
    -- python main.py --model_name MIMO-UNet --mode train --data_dir dataset/GOPRO
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 6 question(s): 6 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/sharp": "gt", "/path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/blur":…` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/sharp) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 3 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/blur) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 4 | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | **typed by the person** |
| 5 | Which entry of a dataset item is the target? | `target_key` | `1` | **typed by the person** |
| 6 | Which entry of a dataset item is the model input? | `input_key` | `0` | **typed by the person** |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `1` | not asked: found by the wizard and written to the answers file |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/mimounet/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/blur (stand-in files added)
  /path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/sharp (stand-in files added)
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/sharp, /path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/blur)
```


#### What it wrote

Certificate: ➖ INCONCLUSIVE (); 15.7 s per run of the wizard.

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
| frame window | 1 frame(s) per item; single image: there is no window to move |
| input | the stored checkerboard was delivered in all 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole |
| operations | each of 1 functions made its calls in the same order in every draw |


**Study 5, through its training command: ➖ INCONCLUSIVE**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| Options | written | 4 | 2 | 15.7 | 0 |  | 0 |  |


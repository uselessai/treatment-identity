# realesrgan: Real-ESRGAN

Blind super-resolution · Study 5 (held out) · [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) at commit `a4abfb2979a7`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 4 | `options/train_realesrnet_x4plus.yml: scale` |
| `patch` | 256 | `options/train_realesrnet_x4plus.yml: gt_size` |
| `rotation` | none | `options/train_realesrnet_x4plus.yml: datasets.train.use_rot` |


## 2. How DDC was connected, and the commands to run it again

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/Real-ESRGAN \
    --answers ddc_answers/realesrgan.json --out ddc_out/realesrgan/wizard \
    -- python realesrgan/train.py -opt options/train_realesrnet_x4plus.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/Real-ESRGAN \
    --answers ddc_answers/realesrgan.json --out ddc_out/realesrgan/wizard \
    --contract my_contract.yml \
    -- python realesrgan/train.py -opt options/train_realesrnet_x4plus.yml
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 3 question(s): 1 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types; v = types.ModuleType('realesrgan.version'); v.__version__ = v.__gitsha__ = 'unknown'; sys.modules['realesrgan.version'…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | Which entry of a dataset item is the target? | `target_key` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 3 | Which entry of a dataset item is the model input? | `input_key` | `"gt"` | **typed by the person** |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: found by the wizard and written to the answers file |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/realesrgan/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub (stand-in files added)
  /path/to/ddc_wizard_heldout/Real-ESRGAN/experiments/train_RealESRNetx4plus_1000k_B12G4_archived_20261103_153912
  /path/to/ddc_wizard_heldout/Real-ESRGAN/tb_logger/train_RealESRNetx4plus_1000k_B12G4_archived_20261103_153912
options/train_realesrnet_x4plus.yml: scale changed to 2: the delivery does not follow (observed 1.0)
options/train_realesrnet_x4plus.yml: gt_size changed to 128: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [400, 400]}, {'stored': [480, 854], 'delivered': [400, 400]}, {'stored': [480, 640], 'delivered': [400, 400]}, {'stored': [480, 480], 'delivered': [400, 400]}, {'stored': [640, 480], 'delivered': [400, 400]}, {'stored': [854, 480], 'delivered': [400, 400]}])
options/train_realesrnet_x4plus.yml: datasets.train.use_rot changed to True: the delivery follows
3 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub, /path/to/ddc_wizard_heldout/Real-ESRGAN/datasets/DF2K/meta_info/meta_info_DF2Kmultiscale+OST_sub.txt)
options/train_realesrnet_x4plus.yml: datasets.train.use_hflip switched to False: changes the delivery
FAIL  scale: declared 4 (options/train_realesrnet_x4plus.yml: scale); target [400, 400], input [400, 400]
FAIL  patch: declared 256 (options/train_realesrnet_x4plus.yml: gt_size); stored stream fixture delivered [400, 400]; stored [480, 854] delivered [400, 400]; stored [480, 640] delivered [400, 400]; stored [480, 480] delivered [400, 400]; stored [640, 480] delivered [400, 400]; stored [854, 480] delivered [400, 400]
PASS  rotation: declared 'none' (options/train_realesrnet_x4plus.yml: datasets.train.use_rot); 0 of 5 probes rotated
FAIL  options/train_realesrnet_x4plus.yml: scale changed to 2: the delivery does not follow (observed 1.0)
FAIL  options/train_realesrnet_x4plus.yml: gt_size changed to 128: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [400, 400]}, {'stored': [480, 854], 'delivered': [400, 400]}, {'stored': [480, 640], 'delivered': [400, 400]}, {'stored': [480, 480], 'delivered': [400, 400]}, {'stored': [640, 480], 'delivered': [400, 400]}, {'stored': [854, 480], 'delivered': [400, 400]}])
PASS  options/train_realesrnet_x4plus.yml: datasets.train.use_rot changed to True: the delivery follows
```


#### What it wrote

Certificate: ❌ FAIL (4 FAIL, 2 PASS); 15.8 s per run of the wizard.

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
| input | the stored checkerboard was delivered in none of 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole |
| operations | each of 1 functions made its calls in the same order in every draw |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ❌ FAIL | `requirement:scale` | 4 | 1.0 | options/train_realesrnet_x4plus.yml: scale |
| ❌ FAIL | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [400, 400]}, {"s… | options/train_realesrnet_x4plus.yml: gt_size |
| ✅ PASS | `requirement:rotation` | none | 0 of 5 probes rotated | options/train_realesrnet_x4plus.yml: datasets.train.use_rot |
| ❌ FAIL | `follows:scale` |  | 1.0 |  |
| ❌ FAIL | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [400, 400]}, {"s… |  |
| ✅ PASS | `follows:rotation` |  | 3 of 5 probes rotated |  |


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| File | written | 1 | 0 | 15.8 | 1 | scale patch | 1 | scale patch |


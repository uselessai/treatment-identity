# hat: HAT

Image super-resolution · Study 5 (held out) · [XPixelGroup/HAT](https://github.com/XPixelGroup/HAT) at commit `1638a9a82258`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 2 | `options/train/train_HAT_SRx2_from_scratch.yml: scale` |
| `input` | stored | `options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.dataroot_lq` |
| `rotation` | allowed | `options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot` |


## 2. How DDC was connected, and the commands to run it again

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/HAT --answers ddc_answers/hat.json \
    --out ddc_out/hat/wizard \
    -- python hat/train.py -opt options/train/train_HAT_SRx2_from_scratch.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/HAT --answers ddc_answers/hat.json \
    --out ddc_out/hat/wizard --contract my_contract.yml \
    -- python hat/train.py -opt options/train/train_HAT_SRx2_from_scratch.yml
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import basicsr.utils.matlab_functions as m, basicsr.utils.color_util as c; m.rgb2ycbcr = c.rgb2ycbcr  # moved there after basicsr 1.3.4.9…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_HR_sub) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_bicx2_sub) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/Set5/GTmod2) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/Set5/LRbicx2) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/Set14/GTmod2) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/Set14/LRbicx2) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `2` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `128` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_HR_sub": "gt", "/path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_bicx2_sub": "lq"}` | not asked: found by the wizard and written to the answers file |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/hat/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_HR_sub (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_bicx2_sub (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/datasets/Set14/GTmod2 (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/datasets/Set14/LRbicx2 (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/datasets/Set5/GTmod2 (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/datasets/Set5/LRbicx2 (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/experiments/train_HAT_SRx2_from_scratch_archived_20261103_154312
  /path/to/ddc_wizard_heldout/HAT/tb_logger/train_HAT_SRx2_from_scratch_archived_20261103_154312
used without asking (see the answers file): layout:/path/to/ddc_wizard_heldout/HAT/datasets/Set5/GTmod2, layout:/path/to/ddc_wizard_heldout/HAT/datasets/Set5/LRbicx2, layout:/path/to/ddc_wizard_heldout/HAT/datasets/Set14/GTmod2, layout:/path/to/ddc_wizard_heldout/HAT/datasets/Set14/LRbicx2, lq_scale, min_frame_size, target_key, input_key
options/train/train_HAT_SRx2_from_scratch.yml: scale changed to 4: the delivery follows
options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot changed to False: the delivery follows
3 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_bicx2_sub, /path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_HR_sub, /path/to/ddc_wizard_heldout/HAT/datasets/Set14/LRbicx2, /path/to/ddc_wizard_heldout/HAT/datasets/Set5/LRbicx2, /path/to/ddc_wizard_heldout/HAT/datasets/Set14/GTmod2, /path/to/ddc_wizard_heldout/HAT/datasets/Set5/GTmod2)
options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_hflip switched to False: changes the delivery
PASS  scale: declared 2 (options/train/train_HAT_SRx2_from_scratch.yml: scale); target [128, 128], input [64, 64]
PASS  input: declared 'stored' (options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
PASS  rotation: declared 'allowed' (options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot); 3 of 5 probes rotated
PASS  options/train/train_HAT_SRx2_from_scratch.yml: scale changed to 4: the delivery follows
PASS  options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot changed to False: the delivery follows
not required: the configuration states patch more than once, differently: [{'declared': 128, 'source': 'options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.gt_size'}, {'declared': 64, 'source': 'options/train/train_HAT_SRx2_from_scratch.yml: network_g.img_size'}]
```


#### What it wrote

Certificate: ✅ PASS (5 PASS); 11.5 s per run of the wizard.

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
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees) |
| operations | no operator calls were seen |


**Study 5, through its training command: ✅ PASS**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 2 | 2.0 | options/train/train_HAT_SRx2_from_scratch.yml: scale |
| ✅ PASS | `requirement:input` | stored | stored | options/train/train_HAT_SRx2_from_scratch.yml: datasets.tra… |
| ✅ PASS | `requirement:rotation` | allowed | 3 of 5 probes rotated | options/train/train_HAT_SRx2_from_scratch.yml: datasets.tra… |
| ✅ PASS | `follows:scale` |  | 4.0 |  |
| ✅ PASS | `follows:rotation` |  | 0 of 5 probes rotated |  |


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| File | written | 0 | 0 | 11.5 | 3 |  | 2 |  |


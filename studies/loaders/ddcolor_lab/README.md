# ddcolor_lab: DDColor

Colourisation · Study 3, 4 · [piddnad/DDColor](https://github.com/piddnad/DDColor) at commit `2adb63f2656a`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 1 | `options/train/train_ddcolor.yml: scale` |
| `patch` | 256 | `options/train/train_ddcolor.yml: datasets.train.gt_size` |
| `rotation` | none | `options/train/train_ddcolor.yml: datasets.train.use_rot` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_ddcolor_lab.py](../../../studies/adapters/adapters_ddcolor_lab.py) (class `DDColorLabAdapter`).

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/DDColor \
    --answers ddc_answers/ddcolor_lab.json --out ddc_out/ddcolor_lab/wizard \
    -- python basicsr/train.py -opt options/train/train_ddcolor.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/DDColor \
    --answers ddc_answers/ddcolor_lab.json --out ddc_out/ddcolor_lab/wizard \
    --contract my_contract.yml \
    -- python basicsr/train.py -opt options/train/train_ddcolor.yml
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_ddcolor_lab.py](../../adapters/adapters_ddcolor_lab.py) (class `DDColorLabAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_ddcolor_lab.py:DDColorLabAdapter \
    --adapter-args '{"root": "/path/to/DDColor"}' --out ddc_out/ddcolor_lab/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_ddcolor_lab.py:DDColorLabAdapter \
    --adapter-args '{"root": "/path/to/DDColor"}' --contract my_contract.yml \
    --out ddc_out/ddcolor_lab/adapter
```


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 1 question(s): 0 answered by the person typing, 1 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import numpy as np; np.int = int", "import sys, types; v = types.ModuleType('basicsr.version'); v.__version__ = v.__gitsha__ = 'unknown';…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/DDColor/.ddc_wizard_imagenet) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/ddcolor_lab/results/created.wizard.txt):
  /path/to/DDColor/.ddc_wizard_imagenet (stand-in files added)
  /path/to/DDColor/experiments/train_ddcolor_l_archived_20261103_144153
  /path/to/DDColor/tb_logger/train_ddcolor_l_archived_20261103_144153
used without asking (see the answers file): min_frame_size, target_key, input_key
options/train/train_ddcolor.yml: datasets.train.gt_size changed to 128: the delivery follows
options/train/train_ddcolor.yml: datasets.train.use_rot changed to True: the delivery does not follow (observed '0 of 5 probes rotated')
5 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/DDColor/.ddc_wizard_imagenet, /path/to/DDColor/data_list/imagenet.txt)
options/train/train_ddcolor.yml: datasets.train.use_hflip switched to False: changes nothing in the delivery
options/train/train_ddcolor.yml: datasets.train.do_cutmix switched to True: changes the delivery
options/train/train_ddcolor.yml: datasets.train.do_fmix switched to True: changes the delivery
PASS  scale: declared 1 (options/train/train_ddcolor.yml: scale); target [256, 256], input [256, 256]
PASS  patch: declared 256 (options/train/train_ddcolor.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
PASS  rotation: declared 'none' (options/train/train_ddcolor.yml: datasets.train.use_rot); 0 of 5 probes rotated
PASS  options/train/train_ddcolor.yml: datasets.train.gt_size changed to 128: the delivery follows
FAIL  options/train/train_ddcolor.yml: datasets.train.use_rot changed to True: the delivery does not follow (observed '0 of 5 probes rotated')
```


#### What it wrote

Certificate: ❌ FAIL (1 FAIL, 4 PASS); 17.8 s per run of the wizard.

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
| [profile.adapter.json](results/profile.adapter.json) | profile through the adapter (Studies 3 and 4) | [profile.adapter.md](results/profile.adapter.md) |
| [profile.wizard.json](results/profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](results/profile.wizard.md) |
| [certificate.wizard.json](results/certificate.wizard.json) | requirements of the configuration and of the contract, values followed, switches (Study 5) | [certificate.wizard.md](results/certificate.wizard.md) · [certificate.wizard.checks.csv](results/certificate.wizard.checks.csv) |
| [questions.wizard.json](results/questions.wizard.json) | every question the wizard asked, and how it was answered |  |
| [console.wizard.txt](results/console.wizard.txt) | everything the wizard printed |  |
| [created.wizard.txt](results/created.wizard.txt) | what the wizard created in the project (nothing was deleted) |  |


**Run again with DDC 1.17.1, step by step.** The commands of section 2 were run again with DDC 1.17.1, which writes what it did, step by step, next to every report (`.trace.md`; thumbnails left out); the wizard ran in a copy of the project, with the answers of the study (`studies/wizard/rerun_in_copies.py`; the copy's paths are written `/path/to/`). The results of the study above were written by release 1.14.0, before step-by-step records existed.

|  | Report | Step by step | Record |
|---|---|---|---|
| adapter: what the loader delivers (profile) | [profile.md](results/rerun_1.17.1/profile.md) | [profile.trace.md](results/rerun_1.17.1/profile.trace.md) | [profile.json](results/rerun_1.17.1/profile.json) |
| wizard: what the loader delivers (profile) | [profile.md](results/rerun_1.17.1/wizard/profile.md) | [profile.trace.md](results/rerun_1.17.1/wizard/profile.trace.md) | [profile.json](results/rerun_1.17.1/wizard/profile.json) |
| wizard: the verdicts: configuration, contract, values changed | [certificate.md](results/rerun_1.17.1/wizard/certificate.md) | [certificate.trace.md](results/rerun_1.17.1/wizard/certificate.trace.md) | [certificate.json](results/rerun_1.17.1/wizard/certificate.json) |


**What it delivers** (profile through the adapter):

|  |  |
|---|---|
| frame window | 1 frame(s) per item; single image: there is no window to move |
| input | the stored checkerboard was delivered in none of 8 draws |
| content | reshape: the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same what… |
| operations | the adapter exposes no operator instrumentation |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 1 | 1.0 | options/train/train_ddcolor.yml: scale |
| ✅ PASS | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [256, 256]}, {"s… | options/train/train_ddcolor.yml: datasets.train.gt_size |
| ✅ PASS | `requirement:rotation` | none | 0 of 5 probes rotated | options/train/train_ddcolor.yml: datasets.train.use_rot |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"s… |  |
| ❌ FAIL | `follows:rotation` |  | 0 of 5 probes rotated |  |


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 166 | 0.0756 | 1.3574 | 7 | 0 | 1 | 2adb63f2656a |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | N/A | this pipeline declares no pre-computed-input branch; the delivered tensor is not the checkerboard (bimodality 0.000, expected >=0.80). Not a divergence: nothin… |
| temporal_window | N/A | the arm declares a window of 1 frame(s): there is no temporal sampling for this gate to assert over |
| target_transforms | PASS | sharpen applied 0x per frame, as declared |
| operator_trace | SKIP | no operator calls observed |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same whatever the … |
| sample_shape | PASS | delivered 256x256, as declared |


**Study 3: one setting switched**, from [P_settings_sweep.csv](../../data_1.14.0/P_settings_sweep.csv):

| setting | value_a | value_b | compared | delivered_differs | branch_reached | unchanged_when_reached | changed_without_reach |
|---|---|---|---|---|---|---|---|
| do_cutmix | False | True | 16 | 4 | 9 | 5 | 0 |
| do_fmix | False | True | 14 | 6 | 7 | 1 | 0 |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 0 | 0 | 17.8 | 3 | 3 |  | 2 | 1 | rotation | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [256, 256, 2] | [256, 256, 2] | True |
| input shape | [256, 256, 1] | [256, 256, 1] | True |
| target range | [-100.564, 90.579] | [-100.564, 90.579] | True |
| input range | [36.631, 78.198] | [36.631, 78.198] | True |
| channels | 2 | 2 | True |
| identical channels | false | false | True |
| content | "reshape" | "reshape" | True |
| frames | 1 | 1 | True |
| distinct windows | null | null | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | false | true | False |


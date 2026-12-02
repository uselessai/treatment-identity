# basicsr_reds: BasicSR

Video super-resolution · Study 3 · [XPixelGroup/BasicSR](https://github.com/XPixelGroup/BasicSR) at commit `8d56e3a045f9`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 4 | `options/train/BasicVSR/train_BasicVSR_REDS.yml: scale` |
| `input` | stored | `options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.dataroot_lq` |
| `frames` | 15 | `options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.num_frame` |
| `patch` | 256 | `options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.gt_size` |
| `rotation` | allowed | `options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_rot` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_basicsr_reds.py](../../../studies/adapters/adapters_basicsr_reds.py) (class `BasicSRRedsAdapter`).

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/BasicSR \
    --answers ddc_answers/basicsr_reds.json --out ddc_out/basicsr_reds/wizard \
    -- python basicsr/train.py -opt options/train/BasicVSR/train_BasicVSR_REDS.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/BasicSR \
    --answers ddc_answers/basicsr_reds.json --out ddc_out/basicsr_reds/wizard \
    --contract my_contract.yml \
    -- python basicsr/train.py -opt options/train/BasicVSR/train_BasicVSR_REDS.yml
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_basicsr_reds.py](../../adapters/adapters_basicsr_reds.py) (class `BasicSRRedsAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_basicsr_reds.py:BasicSRRedsAdapter \
    --adapter-args '{"basicsr_root": "/path/to/BasicSR"}' \
    --out ddc_out/basicsr_reds/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_basicsr_reds.py:BasicSRRedsAdapter \
    --adapter-args '{"basicsr_root": "/path/to/BasicSR"}' --contract my_contract.yml \
    --out ddc_out/basicsr_reds/adapter
```


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/BasicSR/datasets/REDS/train_sharp) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/BasicSR/datasets/REDS/train_sharp_bicubic/X4) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/BasicSR/datasets/REDS4/GT) | `layout` | `{"names": ["000", "001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012", "013", "014", "015", "016", "017", "0…` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/BasicSR/datasets/REDS4/sharp_bicubic) | `layout` | `{"names": ["000", "001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012", "013", "014", "015", "016", "017", "0…` | not asked: the wizard was sure and used what it detected |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `4` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/BasicSR/datasets/REDS/train_sharp": "gt", "/path/to/BasicSR/datasets/REDS/train_sharp_bicubic/X4": "lq"}` | not asked: found by the wizard and written to the answers file |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/basicsr_reds/results/created.wizard.txt):
  /path/to/BasicSR/datasets/REDS/train_sharp (stand-in files added)
  /path/to/BasicSR/datasets/REDS/train_sharp_bicubic/X4 (stand-in files added)
  /path/to/BasicSR/datasets/REDS4/GT (stand-in files added)
  /path/to/BasicSR/datasets/REDS4/sharp_bicubic (stand-in files added)
  /path/to/BasicSR/experiments/BasicVSR_REDS_archived_20261103_143553
  /path/to/BasicSR/tb_logger/BasicVSR_REDS_archived_20261103_143553
used without asking (see the answers file): layout:/path/to/BasicSR/datasets/REDS4/GT, layout:/path/to/BasicSR/datasets/REDS4/sharp_bicubic, lq_scale, min_frame_size, target_key, input_key
options/train/BasicVSR/train_BasicVSR_REDS.yml: scale changed to 2: the delivery follows
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.num_frame changed to 7: the delivery follows
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.gt_size changed to 128: the delivery follows
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_rot changed to False: the delivery follows
4 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/BasicSR/datasets/REDS/train_sharp_bicubic/X4, /path/to/BasicSR/datasets/REDS4/sharp_bicubic, /path/to/BasicSR/datasets/REDS/train_sharp, /path/to/BasicSR/datasets/REDS4/GT)
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.test_mode switched to True: changes the delivery
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.random_reverse switched to True: changes the delivery
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_hflip switched to False: changes the delivery
PASS  scale: declared 4 (options/train/BasicVSR/train_BasicVSR_REDS.yml: scale); target [256, 256], input [64, 64]
PASS  input: declared 'stored' (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
PASS  frames: declared 15 (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.num_frame); 15 frame(s) per item
PASS  patch: declared 256 (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
PASS  rotation: declared 'allowed' (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_rot); 3 of 5 probes rotated
PASS  options/train/BasicVSR/train_BasicVSR_REDS.yml: scale changed to 2: the delivery follows
PASS  options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.num_frame changed to 7: the delivery follows
PASS  options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.gt_size changed to 128: the delivery follows
PASS  options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_rot changed to False: the delivery follows
```


#### What it wrote

Certificate: ✅ PASS (9 PASS); 22.9 s per run of the wizard.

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
| frame window | 5 frame(s) per item; 8 distinct windows over 8 draws |
| input | the stored checkerboard was delivered in all 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole |
| operations | the adapter exposes no operator instrumentation |


**Study 5, through its training command: ✅ PASS**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 4 | 4.0 | options/train/BasicVSR/train_BasicVSR_REDS.yml: scale |
| ✅ PASS | `requirement:input` | stored | stored | options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.tr… |
| ✅ PASS | `requirement:frames` | 15 | 15 | options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.tr… |
| ✅ PASS | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [256, 256]}, {"s… | options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.tr… |
| ✅ PASS | `requirement:rotation` | allowed | 3 of 5 probes rotated | options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.tr… |
| ✅ PASS | `follows:scale` |  | 2.0 |  |
| ✅ PASS | `follows:frames` |  | 7 |  |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"s… |  |
| ✅ PASS | `follows:rotation` |  | 0 of 5 probes rotated |  |


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 93 | 0.8271 | 6.3516 | 7 | 0 | 1 | 8d56e3a045f9 |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | PASS | loader returns the pre-computed input at the loader-output boundary |
| temporal_window | PASS | 8 distinct windows; 8/100 frames (8.0% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set |
| target_transforms | PASS | sharpen applied 0x per frame, as declared |
| operator_trace | SKIP | no operator calls observed |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the content arrives at its original scale: the loader crops it or passes it through whole; no declaration of this was found |
| sample_shape | PASS | delivered 256x256, as declared |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 0 | 0 | 22.9 | 5 | 5 |  | 4 | 4 |  | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [256, 256, 3] | [256, 256, 3] | True |
| input shape | [256, 256, 3] | [64, 64, 3] | False |
| target range | [0.0, 255.0] | [0.0, 1.0] | False |
| input range | [0.0, 255.0] | [0.592, 1.0] | False |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "crop" | "crop" | True |
| frames | 5 | 15 | False |
| distinct windows | 8 | 8 | True |
| input source | "reads a pre-rendered input" | "reads a pre-rendered input" | True |
| operations observed | false | true | False |


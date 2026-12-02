# restormer: Restormer

Image restoration · Study 3 · [swz30/Restormer](https://github.com/swz30/Restormer) at commit `68dc6ac472db`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 1 | `Deraining/Options/Deraining_Restormer.yml: scale` |
| `input` | stored | `Deraining/Options/Deraining_Restormer.yml: datasets.train.dataroot_lq` |
| `patch` | 384 | `Deraining/Options/Deraining_Restormer.yml: datasets.train.gt_size` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_restormer.py](../../../studies/adapters/adapters_restormer.py) (class `RestormerAdapter`).

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/Restormer \
    --answers ddc_answers/restormer.json --out ddc_out/restormer/wizard \
    -- python basicsr/train.py -opt Deraining/Options/Deraining_Restormer.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/Restormer \
    --answers ddc_answers/restormer.json --out ddc_out/restormer/wizard \
    --contract my_contract.yml \
    -- python basicsr/train.py -opt Deraining/Options/Deraining_Restormer.yml
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_restormer.py](../../adapters/adapters_restormer.py) (class `RestormerAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_restormer.py:RestormerAdapter \
    --adapter-args '{"root": "/path/to/Restormer"}' --out ddc_out/restormer/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_restormer.py:RestormerAdapter \
    --adapter-args '{"root": "/path/to/Restormer"}' --contract my_contract.yml \
    --out ddc_out/restormer/adapter
```


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 2 question(s): 2 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types, os; m = types.ModuleType('basicsr'); m.__path__ = [os.path.abspath('basicsr')]; sys.modules['basicsr'] = m", "import s…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Restormer/Deraining/Datasets/train/Rain13K/target) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Restormer/Deraining/Datasets/train/Rain13K/input) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Restormer/Deraining/Datasets/test/Rain100L/target) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Restormer/Deraining/Datasets/test/Rain100L/input) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: the wizard was sure and used what it detected |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `1` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `384` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/Restormer/Deraining/Datasets/train/Rain13K/target": "gt", "/path/to/Restormer/Deraining/Datasets/train/Rain13K/input": "lq"}` | not asked: found by the wizard and written to the answers file |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/restormer/results/created.wizard.txt):
  /path/to/Restormer/Deraining/Datasets/test/Rain100L/input (stand-in files added)
  /path/to/Restormer/Deraining/Datasets/test/Rain100L/target (stand-in files added)
  /path/to/Restormer/Deraining/Datasets/train/Rain13K/input (stand-in files added)
  /path/to/Restormer/Deraining/Datasets/train/Rain13K/target (stand-in files added)
  /path/to/Restormer/experiments/Deraining_Restormer_archived_20261103_143945
  /path/to/Restormer/tb_logger/Deraining_Restormer_archived_20261103_143945
used without asking (see the answers file): layout:/path/to/Restormer/Deraining/Datasets/test/Rain100L/target, layout:/path/to/Restormer/Deraining/Datasets/test/Rain100L/input, lq_scale, min_frame_size, target_key, input_key
Deraining/Options/Deraining_Restormer.yml: datasets.train.gt_size changed to 192: the delivery follows
2 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/Restormer/Deraining/Datasets/test/Rain100L/target, /path/to/Restormer/Deraining/Datasets/train/Rain13K/target, /path/to/Restormer/Deraining/Datasets/test/Rain100L/input, /path/to/Restormer/Deraining/Datasets/train/Rain13K/input)
Deraining/Options/Deraining_Restormer.yml: datasets.train.geometric_augs switched to False: changes the delivery
PASS  scale: declared 1 (Deraining/Options/Deraining_Restormer.yml: scale); target [384, 384], input [384, 384]
PASS  input: declared 'stored' (Deraining/Options/Deraining_Restormer.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
PASS  patch: declared 384 (Deraining/Options/Deraining_Restormer.yml: datasets.train.gt_size); all 6 stored sizes delivered as [384, 384]
PASS  Deraining/Options/Deraining_Restormer.yml: datasets.train.gt_size changed to 192: the delivery follows
```


#### What it wrote

Certificate: ✅ PASS (4 PASS); 11.0 s per run of the wizard.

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
| input | the stored checkerboard was delivered in all 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole |
| operations | the adapter exposes no operator instrumentation |


**Study 5, through its training command: ✅ PASS**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 1 | 1.0 | Deraining/Options/Deraining_Restormer.yml: scale |
| ✅ PASS | `requirement:input` | stored | stored | Deraining/Options/Deraining_Restormer.yml: datasets.train.d… |
| ✅ PASS | `requirement:patch` | 384 | [{"stored": "stream fixture", "delivered": [384, 384]}, {"s… | Deraining/Options/Deraining_Restormer.yml: datasets.train.g… |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [192, 192]}, {"s… |  |


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 83 | 0.0531 | 0.4375 | 7 | 0 | 1 | 68dc6ac472db |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | PASS | loader returns the pre-computed input at the loader-output boundary |
| temporal_window | N/A | the arm declares a window of 1 frame(s): there is no temporal sampling for this gate to assert over |
| target_transforms | PASS | sharpen applied 0x per frame, as declared |
| operator_trace | SKIP | no operator calls observed |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the content arrives at its original scale: the loader crops it or passes it through whole; no declaration of this was found |
| sample_shape | PASS | delivered 384x384, as declared |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 0 | 2 | 11.0 | 3 | 3 |  | 1 | 1 |  | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [384, 384, 3] | [384, 384, 3] | True |
| input shape | [384, 384, 3] | [384, 384, 3] | True |
| target range | [0.0, 255.0] | [0.0, 1.0] | False |
| input range | [0.0, 255.0] | [0.0, 1.0] | False |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "crop" | "crop" | True |
| frames | 1 | 1 | True |
| distinct windows | null | null | True |
| input source | "reads a pre-rendered input" | "reads a pre-rendered input" | True |
| operations observed | false | true | False |


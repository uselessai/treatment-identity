# e2fgvi: E2FGVI

Video inpainting · Study 3 · [MCG-NKU/E2FGVI](https://github.com/MCG-NKU/E2FGVI) at commit `709cbe319edc`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_e2fgvi.py](../../../studies/adapters/adapters_e2fgvi.py) (class `E2fgviAdapter`).

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `open-mmlab`, with packages that environment lacked put ahead of it (`EXTRA_PATH` in `studies/wizard/run_trials.sh`).

```bash
python -m treatment_identity wizard --cwd /path/to/E2FGVI \
    --answers ddc_answers/e2fgvi.json --out ddc_out/e2fgvi/wizard \
    -- python train.py -c configs/train_e2fgvi.json
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/E2FGVI \
    --answers ddc_answers/e2fgvi.json --out ddc_out/e2fgvi/wizard \
    --contract my_contract.yml \
    -- python train.py -c configs/train_e2fgvi.json
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_e2fgvi.py](../../adapters/adapters_e2fgvi.py) (class `E2fgviAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_e2fgvi.py:E2fgviAdapter \
    --adapter-args '{"root": "/path/to/E2FGVI"}' --out ddc_out/e2fgvi/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_e2fgvi.py:E2fgviAdapter \
    --adapter-args '{"root": "/path/to/E2FGVI"}' --contract my_contract.yml \
    --out ddc_out/e2fgvi/adapter
```


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 4 question(s): 4 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Files to write in the project before the run | `files` | `{"datasets/youtube-vos/train.json": {"vid0": 40, "vid1": 40}}` | written by the person before the run |
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import torch; torch.cuda.device_count = lambda: 1  # the run divides its batch by the GPU count"]` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/E2FGVI/datasets/youtube-vos/JPEGImages": "gt"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/E2FGVI/datasets/youtube-vos/JPEGImages) | `layout` | `{"zips": ["vid0", "vid1"]}` | **typed by the person** |
| 3 | Which entry of a dataset item is the target? | `target_key` | `0` | **typed by the person** |
| 4 | Which entry of a dataset item is the model input? | `input_key` | `{"masked_by": 1}` | **typed by the person** |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `240` | not asked: found by the wizard and written to the answers file |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/e2fgvi/results/created.wizard.txt):
  /path/to/E2FGVI/datasets/youtube-vos/JPEGImages (stand-in files added)
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/E2FGVI/datasets/youtube-vos/JPEGImages)
```


#### What it wrote

Certificate: ➖ INCONCLUSIVE (); 23.9 s per run of the wizard.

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
| frame window | 8 frame(s) per item; 8 distinct windows over 8 draws |
| input | the stored checkerboard was delivered in none of 8 draws |
| content | reshape: the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same what… |
| operations | every draw realised the same order |


**Study 5, through its training command: ➖ INCONCLUSIVE**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 109 | 0.0598 | 2.1946 | 8 | 0 | 1 | 709cbe319edc |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | N/A | this pipeline declares no pre-computed-input branch; the sentinel generator was reached, so the loader re-generates. Not a divergence: nothing claimed it. |
| temporal_window | PASS | 8 distinct windows; 28/32 frames (87.5% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set |
| target_transforms | UNDECL | observed sharpen 0x per target frame; no expected count was declared in the inspected contract |
| operator_trace | PASS | fixed order, as declared |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | PASS | the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same whatever the … |
| sample_shape | PASS | delivered 240x432, as declared |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 3 | 1 | 23.9 | 0 | 0 |  | 0 | 0 |  | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [240, 432, 3] | [240, 432, 3] | True |
| input shape | [240, 432, 3] | [240, 432, 3] | True |
| target range | [-1.0, 1.0] | [-1.0, 1.0] | True |
| input range | [-1.0, 1.0] | [-1.0, 1.0] | True |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "reshape" | "reshape" | True |
| frames | 8 | 8 | True |
| distinct windows | 8 | 8 | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | true | true | True |


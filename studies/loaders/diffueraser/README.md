# diffueraser: DiffuEraser

Video inpainting · Study 3 · [lixiaowen-xw/DiffuEraser](https://github.com/lixiaowen-xw/DiffuEraser) at commit `8e6f279ac753`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `short_side` | 512 | `command line: resolution` |
| `frames` | 10 | `command line: nframes` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_diffueraser.py](../../../studies/adapters/adapters_diffueraser.py) (class `DiffuEraserAdapter`).

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `diffueraser`, with packages that environment lacked put ahead of it (`EXTRA_PATH` in `studies/wizard/run_trials.sh`).

```bash
python -m treatment_identity wizard --cwd /path/to/DiffuEraser \
    --answers ddc_answers/diffueraser.json --out ddc_out/diffueraser/wizard \
    -- python train_DiffuEraser_stage1.py \
        --base_model_name_or_path=../weights/stable-diffusion-v1-5 \
        --brushnet_model_name_or_path=../weights/diffuEraser/brushnet \
        --vae_path=../weights/sd-vae-ft-mse --train_data_dir=data/train \
        "--csv_file=['data/train/dataset1/metadata.csv']" --resolution=512 \
        --nframes=10 --mixed_precision=no --train_batch_size=1 \
        --dataloader_num_workers=2 --learning_rate=1e-05 \
        --resume_from_checkpoint=latest --validation_steps=2000 \
        --output_dir=diffuEraser-model-stage1 --logging_dir=logs-stage1
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/DiffuEraser \
    --answers ddc_answers/diffueraser.json --out ddc_out/diffueraser/wizard \
    --contract my_contract.yml \
    -- python train_DiffuEraser_stage1.py \
        --base_model_name_or_path=../weights/stable-diffusion-v1-5 \
        --brushnet_model_name_or_path=../weights/diffuEraser/brushnet \
        --vae_path=../weights/sd-vae-ft-mse --train_data_dir=data/train \
        "--csv_file=['data/train/dataset1/metadata.csv']" --resolution=512 \
        --nframes=10 --mixed_precision=no --train_batch_size=1 \
        --dataloader_num_workers=2 --learning_rate=1e-05 \
        --resume_from_checkpoint=latest --validation_steps=2000 \
        --output_dir=diffuEraser-model-stage1 --logging_dir=logs-stage1
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_diffueraser.py](../../adapters/adapters_diffueraser.py) (class `DiffuEraserAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_diffueraser.py:DiffuEraserAdapter \
    --adapter-args '{"root": "/path/to/DiffuEraser"}' --out ddc_out/diffueraser/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_diffueraser.py:DiffuEraserAdapter \
    --adapter-args '{"root": "/path/to/DiffuEraser"}' --contract my_contract.yml \
    --out ddc_out/diffueraser/adapter
```


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/DiffuEraser/data/train) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `512` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"pixel_values"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"conditioning_pixel_values"` | not asked: the wizard was sure and used what it detected |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/diffueraser/results/created.wizard.txt):
  /path/to/DiffuEraser/data/train (stand-in files added)
used without asking (see the answers file): min_frame_size, target_key, input_key
command line: resolution changed to 256: the delivery follows
command line: nframes changed to 5: the delivery follows
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/DiffuEraser/data/train)
PASS  short_side: declared 512 (command line: resolution); all 6 stored sizes delivered with shorter side 512
PASS  frames: declared 10 (command line: nframes); 10 frame(s) per item
PASS  command line: resolution changed to 256: the delivery follows
PASS  command line: nframes changed to 5: the delivery follows
```


#### What it wrote

Certificate: ✅ PASS (4 PASS); 28.1 s per run of the wizard.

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
| input | the stored checkerboard was delivered in none of 8 draws |
| content | rescale: the content is rescaled by 1.066 and keeps its proportions |
| operations | the adapter exposes no operator instrumentation |


**Study 5, through its training command: ✅ PASS**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:short_side` | 512 | [{"stored": "stream fixture", "delivered": [512, 512]}, {"s… | command line: resolution |
| ✅ PASS | `requirement:frames` | 10 | 10 | command line: nframes |
| ✅ PASS | `follows:short_side` |  | [{"stored": "stream fixture", "delivered": [256, 256]}, {"s… |  |
| ✅ PASS | `follows:frames` |  | 5 |  |


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 103 | 4.7713 | 5.8518 | 7 | 0 | 3 | 8e6f279ac753 |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | N/A | this pipeline declares no pre-computed-input branch; the delivered tensor is not the checkerboard (bimodality 0.000, expected >=0.80). Not a divergence: nothin… |
| temporal_window | PASS | 5 distinct windows; 17/32 frames (53.1% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set |
| target_transforms | UNDECL | observed sharpen 0x per target frame; no expected count was declared in the inspected contract |
| operator_trace | SKIP | no operator calls observed |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the loader requires source clips of at least 16 frames and nothing declared it: it failed on a 8-frame clip with IndexError and ran on a 16-frame one. At that … |
| sample_shape | UNDECL | the loader requires source clips of at least 16 frames and nothing declared it: it failed on a 8-frame clip with IndexError and ran on a 16-frame one. At that … |


**Study 3: one setting switched**, from [P_settings_sweep.csv](../../data_1.14.0/P_settings_sweep.csv):

| setting | value_a | value_b | compared | delivered_differs | branch_reached | unchanged_when_reached | changed_without_reach |
|---|---|---|---|---|---|---|---|
| proportion_empty_prompts | 0.0 | 1.0 | 16 | 16 | 16 | 0 | 0 |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Command-line options only, defaults in the code | written | 0 | 0 | 28.1 | 2 | 2 |  | 2 | 2 |  | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [512, 512, 3] | [512, 512, 3] | True |
| input shape | [512, 512, 3] | [512, 512, 3] | True |
| target range | [-1.0, 1.0] | [-1.0, 1.0] | True |
| input range | [-1.0, 1.0] | [-1.0, 1.0] | True |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "rescale" | "rescale" | True |
| frames | 5 | 10 | False |
| distinct windows | 8 | 8 | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | false | true | False |


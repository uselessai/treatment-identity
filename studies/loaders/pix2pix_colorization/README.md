# pix2pix_colorization: pix2pix

Colourisation · Study 3 · [junyanz/pytorch-CycleGAN-and-pix2pix](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix) at commit `2a7afba2895d`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_pix2pix_colorization.py](../../../studies/adapters/adapters_pix2pix_colorization.py) (class `Pix2pixColorizationAdapter`).

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/pytorch-CycleGAN-and-pix2pix \
    --answers ddc_answers/pix2pix_colorization.json \
    --out ddc_out/pix2pix_colorization/wizard \
    -- python train.py --dataroot ./datasets/colorization --name color_pix2pix \
        --model colorization
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/pytorch-CycleGAN-and-pix2pix \
    --answers ddc_answers/pix2pix_colorization.json \
    --out ddc_out/pix2pix_colorization/wizard --contract my_contract.yml \
    -- python train.py --dataroot ./datasets/colorization --name color_pix2pix \
        --model colorization
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_pix2pix_colorization.py](../../adapters/adapters_pix2pix_colorization.py) (class `Pix2pixColorizationAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_pix2pix_colorization.py:Pix2pixColorizationAdapter \
    --adapter-args '{"root": "/path/to/pytorch-CycleGAN-and-pix2pix"}' \
    --out ddc_out/pix2pix_colorization/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_pix2pix_colorization.py:Pix2pixColorizationAdapter \
    --adapter-args '{"root": "/path/to/pytorch-CycleGAN-and-pix2pix"}' \
    --contract my_contract.yml --out ddc_out/pix2pix_colorization/adapter
```


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 5 question(s): 5 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types; sys.modules['wandb'] = types.ModuleType('wandb')", "import sys, types\nfor n in ('dominate', 'dominate.tags'):\n    sy…` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/pytorch-CycleGAN-and-pix2pix/datasets/colorization": "gt"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/pytorch-CycleGAN-and-pix2pix/datasets/colorization) | `layout` | `{"clips": 1, "names": ["train"], "frames": 16, "ext": ".jpg", "template": "{:08d}"}` | **typed by the person** |
| 3 | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | **typed by the person** |
| 4 | Which entry of a dataset item is the target? | `target_key` | `"B"` | **typed by the person** |
| 5 | Which entry of a dataset item is the model input? | `input_key` | `"A"` | **typed by the person** |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/pix2pix_colorization/results/created.wizard.txt):
  /path/to/pytorch-CycleGAN-and-pix2pix/datasets/colorization (stand-in files added)
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/pytorch-CycleGAN-and-pix2pix/datasets/colorization)
```


#### What it wrote

Certificate: ➖ INCONCLUSIVE (); 16.6 s per run of the wizard.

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
| content | reshape: the loader reshapes the picture: its two axes are scaled differently, by 43.2% at source aspect 0.562, and the delivered proportions are the same what… |
| operations | the adapter exposes no operator instrumentation |


**Study 5, through its training command: ➖ INCONCLUSIVE**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 51 | 0.1051 | 0.884 | 7 | 0 | 1 | 2a7afba2895d |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | N/A | this pipeline declares no pre-computed-input branch; the delivered tensor is not the checkerboard (bimodality 0.000, expected >=0.80). Not a divergence: nothin… |
| temporal_window | N/A | the arm declares a window of 1 frame(s): there is no temporal sampling for this gate to assert over |
| target_transforms | PASS | sharpen applied 0x per frame, as declared |
| operator_trace | SKIP | no operator calls observed |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the loader reshapes the picture: its two axes are scaled differently, by 43.2% at source aspect 0.562, and the delivered proportions are the same whatever the … |
| sample_shape | PASS | delivered 256x256, as declared |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Command-line options only, defaults in the code | written | 4 | 1 | 16.6 | 0 | 0 |  | 0 | 0 |  | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [256, 256, 2] | [256, 256, 2] | True |
| input shape | [256, 256, 1] | [256, 256, 1] | True |
| target range | [-0.917, 0.832] | [-0.917, 0.832] | True |
| input range | [-0.615, 0.818] | [-0.615, 0.818] | True |
| channels | 2 | 2 | True |
| identical channels | false | false | True |
| content | "reshape" | "reshape" | True |
| frames | 1 | 1 | True |
| distinct windows | null | null | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | false | true | False |


# gfpgan: GFPGAN

Face restoration · Study 3, 4 · [TencentARC/GFPGAN](https://github.com/TencentARC/GFPGAN) at commit `7552a7791caa`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

**Its contract**, [contract.yml](contract.yml), written for the study (how to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md)):

```yaml
# Study 4: the sample size GFPGAN's configuration sets.
# Source: options/train_gfpgan_v1.yml, datasets.train.out_size: 512
requirements:
  patch: 512
```

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `patch` | 512 | `options/train_gfpgan_v1.yml: datasets.train.out_size` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_gfpgan.py](../../../studies/adapters/adapters_gfpgan.py) (class `GfpganAdapter`).

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/GFPGAN \
    --answers ddc_answers/gfpgan.json --out ddc_out/gfpgan/wizard \
    -- python gfpgan/train.py -opt options/train_gfpgan_v1.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](contract.yml), the one of the study.

```bash
python -m treatment_identity wizard --cwd /path/to/GFPGAN \
    --answers ddc_answers/gfpgan.json --out ddc_out/gfpgan/wizard \
    --contract studies/loaders/gfpgan/contract.yml \
    -- python gfpgan/train.py -opt options/train_gfpgan_v1.yml
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_gfpgan.py](../../adapters/adapters_gfpgan.py) (class `GfpganAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter \
    --adapter-args '{"root": "/path/to/GFPGAN"}' --out ddc_out/gfpgan/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](contract.yml), the one of the study.

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter \
    --adapter-args '{"root": "/path/to/GFPGAN"}' \
    --contract studies/loaders/gfpgan/contract.yml --out ddc_out/gfpgan/adapter
```


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 1 question(s): 1 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Configuration values to set before the run (key path: value), such as the data folders | `set` | `{"datasets.train.crop_components": false}` | written by the person before the run |
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types\nfor name in ('facexlib', 'facexlib.utils', 'facexlib.utils.face_restoration_helper', 'facexlib.detection', 'facexlib.p…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/GFPGAN/datasets/ffhq/ffhq_512) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/GFPGAN/datasets/faces/validation/input) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/GFPGAN/datasets/faces/validation/reference) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `512` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/GFPGAN/datasets/ffhq/ffhq_512": "gt"}` | not asked: found by the wizard and written to the answers file |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/gfpgan/results/created.wizard.txt):
  /path/to/GFPGAN/datasets/faces/validation/input (stand-in files added)
  /path/to/GFPGAN/datasets/faces/validation/reference (stand-in files added)
  /path/to/GFPGAN/datasets/ffhq/ffhq_512 (stand-in files added)
  /path/to/GFPGAN/experiments/train_GFPGANv1_512_archived_20261103_144043
  /path/to/GFPGAN/options/.ddc_wizard_train_gfpgan_v1.yml
  /path/to/GFPGAN/tb_logger/train_GFPGANv1_512_archived_20261103_144043
used without asking (see the answers file): layout:/path/to/GFPGAN/datasets/faces/validation/input, layout:/path/to/GFPGAN/datasets/faces/validation/reference, min_frame_size, target_key, input_key
options/train_gfpgan_v1.yml: datasets.train.out_size changed to 256: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [512, 512]}, {'stored': [480, 854], 'delivered': [480, 854]}, {'stored': [480, 640], 'delivered': [480, 640]}, {'stored': [480, 480], 'delivered': [480, 480]}, {'stored': [640, 480], 'delivered': [640, 480]}, {'stored': [854, 480], 'delivered': [854, 480]}])
3 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/GFPGAN/datasets/faces/validation/reference, /path/to/GFPGAN/datasets/faces/validation/input, /path/to/GFPGAN/datasets/ffhq/ffhq_512)
options/train_gfpgan_v1.yml: datasets.train.use_hflip switched to False: changes the delivery
FAIL  patch: declared 512 (options/train_gfpgan_v1.yml: datasets.train.out_size); stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [854, 480] delivered [854, 480]
FAIL  options/train_gfpgan_v1.yml: datasets.train.out_size changed to 256: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [512, 512]}, {'stored': [480, 854], 'delivered': [480, 854]}, {'stored': [480, 640], 'delivered': [480, 640]}, {'stored': [480, 480], 'delivered': [480, 480]}, {'stored': [640, 480], 'delivered': [640, 480]}, {'stored': [854, 480], 'delivered': [854, 480]}])
```


#### What it wrote

Certificate: ❌ FAIL (2 FAIL); 13.3 s per run of the wizard.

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
| adapter: the verdicts against the contract of the study | [certificate.md](results/rerun_1.17.1/certificate.md) | [certificate.trace.md](results/rerun_1.17.1/certificate.trace.md) | [certificate.json](results/rerun_1.17.1/certificate.json) |
| wizard: what the loader delivers (profile) | [profile.md](results/rerun_1.17.1/wizard/profile.md) | [profile.trace.md](results/rerun_1.17.1/wizard/profile.trace.md) | [profile.json](results/rerun_1.17.1/wizard/profile.json) |
| wizard: the verdicts: configuration, contract, values changed | [certificate.md](results/rerun_1.17.1/wizard/certificate.md) | [certificate.trace.md](results/rerun_1.17.1/wizard/certificate.trace.md) | [certificate.json](results/rerun_1.17.1/wizard/certificate.json) |


**What it delivers** (profile through the adapter):

|  |  |
|---|---|
| frame window | 1 frame(s) per item; single image: there is no window to move |
| input | the stored checkerboard was delivered in none of 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole |
| operations | 6 distinct orders over 12 draws |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ❌ FAIL | `requirement:patch` | 512 | [{"stored": "stream fixture", "delivered": [512, 512]}, {"s… | options/train_gfpgan_v1.yml: datasets.train.out_size |
| ❌ FAIL | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [512, 512]}, {"s… |  |


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 143 | 0.8476 | 0.7599 | 8 | 1 | 2 | 7552a7791caa |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | N/A | this pipeline declares no pre-computed-input branch; the delivered tensor is not the checkerboard (bimodality 0.000, expected >=0.80). Not a divergence: nothin… |
| temporal_window | N/A | the arm declares a window of 1 frame(s): there is no temporal sampling for this gate to assert over |
| target_transforms | UNDECL | observed sharpen 0x per target frame; no expected count was declared in the inspected contract |
| operator_trace | PASS | fixed order, as declared |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the content arrives at its original scale: the loader crops it or passes it through whole; no declaration of this was found |
| sample_shape | FAIL | delivered 768x768 differs from the requested sample shape 512x512 |


**Study 3: one setting switched**, from [P_settings_sweep.csv](../../data_1.14.0/P_settings_sweep.csv):

| setting | value_a | value_b | compared | delivered_differs | branch_reached | unchanged_when_reached | changed_without_reach |
|---|---|---|---|---|---|---|---|
| use_hflip | False | True | 16 | 12 | 10 | 0 | 2 |
| color_jitter_prob | None | 0.3 | 16 | 12 | 4 | 0 | 8 |
| color_jitter_pt_prob | None | 0.3 | 16 | 6 | 6 | 0 | 0 |
| gray_prob | None | 0.01 | 16 | 9 | 1 | 0 | 8 |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 0 | 1 | 13.3 | 1 | 0 | patch | 1 | 0 | patch | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [512, 512, 3] | [512, 512, 3] | True |
| input shape | [512, 512, 3] | [512, 512, 3] | True |
| target range | [-1.0, 1.0] | [-1.0, 1.0] | True |
| input range | [-0.671, 0.702] | [-0.671, 0.702] | True |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "crop" | "crop" | True |
| frames | 1 | 1 | True |
| distinct windows | null | null | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | true | true | True |


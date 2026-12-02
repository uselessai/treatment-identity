# rtn: RTN

Old-film restoration · Study 4 · [raywzy/Bringing-Old-Films-Back-to-Life](https://github.com/raywzy/Bringing-Old-Films-Back-to-Life) at commit `54df59417c9c`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

**Its contract**, [contract.yml](contract.yml), written for the study (how to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md)):

```yaml
# What no configuration states: the frame window must change between draws,
# as the training code draws its starting frame at random, and the degradation
# operations must run in a random order, as it draws a random permutation.
requirements:
  window: moves
  operator_order: random
```

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `frames` | 7 | `configs/RNN_Swin_4.yaml: datasets.train.num_frame` |
| `scale` | 1 | `configs/RNN_Swin_4.yaml: datasets.train.scale` |
| `rotation` | allowed | `configs/RNN_Swin_4.yaml: datasets.train.use_rot` |
| `patch` | [256, 256] | `configs/RNN_Swin_4.yaml: datasets.train.gt_size` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/old_film/vp_code.py](../../../studies/old_film/vp_code.py) (class `VPCodeAdapter`).

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/Bringing-Old-Films-Back-to-Life \
    --answers ddc_answers/rtn.json --out ddc_out/rtn/wizard \
    -- python VP_code/main_gan.py --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 \
        --nodes 1 --gpus 1 --discriminator_name discriminator_v2 --which_gan hinge
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](contract.yml), the one of the study.

```bash
python -m treatment_identity wizard --cwd /path/to/Bringing-Old-Films-Back-to-Life \
    --answers ddc_answers/rtn.json --out ddc_out/rtn/wizard \
    --contract studies/loaders/rtn/contract.yml \
    -- python VP_code/main_gan.py --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 \
        --nodes 1 --gpus 1 --discriminator_name discriminator_v2 --which_gan hinge
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/old_film/vp_code.py](../../old_film/vp_code.py) (class `VPCodeAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RTN", "repo": "/path/to/Bringing-Old-Films-Back-to-Life", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/rtn/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](contract.yml), the one of the study.

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RTN", "repo": "/path/to/Bringing-Old-Films-Back-to-Life", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/rtn/contract.yml --out ddc_out/rtn/adapter
```


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Configuration values to set before the run (key path: value), such as the data folders | `set` | `{"datasets.train.dataroot_gt": "datasets/REDS/train_sharp", "datasets.train.dataroot_lq": "datasets/REDS/train_sharp", "datasets.val.dataro…` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Bringing-Old-Films-Back-to-Life/datasets/REDS/train_sharp) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Bringing-Old-Films-Back-to-Life/datasets/old_film_val) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `640` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | The same, in a named configuration file | `set_in` | `{"/path/to/Bringing-Old-Films-Back-to-Life/configs/RNN_Swin_4.yaml:datasets.train.dataroot_gt": "datasets/REDS/train_sharp", "/path/to/Brin…` | not asked: found by the wizard and written to the answers file |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/rtn/results/created.wizard.txt):
  /path/to/Bringing-Old-Films-Back-to-Life/OUTPUT/RNN_Swin_4_archived_20261103_151243
  /path/to/Bringing-Old-Films-Back-to-Life/datasets/REDS/train_sharp (stand-in files added)
  /path/to/Bringing-Old-Films-Back-to-Life/datasets/old_film_val (stand-in files added)
used without asking (see the answers file): layout:/path/to/Bringing-Old-Films-Back-to-Life/datasets/old_film_val, min_frame_size, target_key, input_key
configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows
configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows
configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows
6 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/Bringing-Old-Films-Back-to-Life/datasets/REDS/train_sharp, /path/to/Bringing-Old-Films-Back-to-Life/datasets/old_film_val)
configs/RNN_Swin_4.yaml: datasets.train.is_train switched to False: changes the delivery
configs/RNN_Swin_4.yaml: datasets.train.random_reverse switched to True: changes the delivery
configs/RNN_Swin_4.yaml: datasets.train.use_flip switched to False: changes the delivery
configs/RNN_Swin_4.yaml: datasets.train.normalizing switched to False: changes nothing the profile measures
PASS  frames: declared 7 (configs/RNN_Swin_4.yaml: datasets.train.num_frame); 7 frame(s) per item
PASS  scale: declared 1 (configs/RNN_Swin_4.yaml: datasets.train.scale); target [256, 256], input [256, 256]
PASS  rotation: declared 'allowed' (configs/RNN_Swin_4.yaml: datasets.train.use_rot); 4 of 5 probes rotated
PASS  patch: declared [256, 256] (configs/RNN_Swin_4.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
FAIL  window: declared 'moves' (studies/loaders/rtn/contract.yml); 7 frame(s) per item; the same window in all 8 draws
FAIL  operator_order: declared 'random' (studies/loaders/rtn/contract.yml); each of 28 functions made its calls in the same order in every draw
PASS  configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows
PASS  configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows
PASS  configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows
```


#### What it wrote

Certificate: ❌ FAIL (2 FAIL, 7 PASS); 47.4 s per run of the wizard.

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
| [certificate.adapter.json](results/certificate.adapter.json) | certificate through the adapter, with the requirements of Study 4 | [certificate.adapter.md](results/certificate.adapter.md) · [certificate.adapter.checks.csv](results/certificate.adapter.checks.csv) |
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


**What it delivers** (profile through the wizard):

|  |  |
|---|---|
| frame window | 7 frame(s) per item; the same window in all 8 draws |
| input | the stored checkerboard was delivered in none of 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole; 4 of 5 probes arrive rotated (by 90, 90, 90, 90 degrees) |
| operations | each of 28 functions made its calls in the same order in every draw |


**Study 4, through its adapter: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ⚠️ UNDECL | `precomputed_input` |  |  | no explicit applicability contract supplied |
| ❌ FAIL | `temporal_window` | consecutive frames, in a window that moves betwee… | [[0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, … | written in studies/old_film/audit_old_film.py |
| ⚠️ UNDECL | `target_transforms` | 0 |  | written in studies/old_film/audit_old_film.py |
| ❌ FAIL | `operator_trace` | random_permutation | ["blur->downsample->noise->jpeg"] | written in studies/old_film/audit_old_film.py |
| ✅ PASS | `value_range` | {"lq": {"range": [-1.0, 1.0], "extrema required":… | {"lq": [-0.8666666746139526, 0.6627451181411743], "gt": [-1… | written in studies/old_film/audit_old_film.py |
| ✅ PASS | `channel_content` | {"lq": {"channels": 3, "distinct": false}, "gt": … | {"lq": {"channels": [3], "smallest difference between chann… | written in studies/old_film/audit_old_film.py |
| ⚠️ UNDECL | `separability[RTN_vs_RRTN]` |  |  | no cross-project distinction requirement supplied |
| ⚠️ UNDECL | `separability[RTN_vs_MambaOFR]` |  |  | no cross-project distinction requirement supplied |
| ⚠️ UNDECL | `separability[RTN_vs_MgfrOFR]` |  |  | no cross-project distinction requirement supplied |
| ❌ FAIL | `geometry` | [180, 320] |  | written in studies/old_film/audit_old_film.py |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:frames` | 7 | 7 | configs/RNN_Swin_4.yaml: datasets.train.num_frame |
| ✅ PASS | `requirement:scale` | 1 | 1.0 | configs/RNN_Swin_4.yaml: datasets.train.scale |
| ✅ PASS | `requirement:rotation` | allowed | 4 of 5 probes rotated | configs/RNN_Swin_4.yaml: datasets.train.use_rot |
| ✅ PASS | `requirement:patch` | [256, 256] | [{"stored": "stream fixture", "delivered": [256, 256]}, {"s… | configs/RNN_Swin_4.yaml: datasets.train.gt_size |
| ❌ FAIL | `requirement:window` | moves | fixed | contract.yml (then at studies/wizard/contracts/) |
| ❌ FAIL | `requirement:operator_order` | random | fixed | contract.yml (then at studies/wizard/contracts/) |
| ✅ PASS | `follows:frames` |  | 3 |  |
| ✅ PASS | `follows:rotation` |  | 0 of 5 probes rotated |  |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"s… |  |


## 4. Its rows in the tables of the studies


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named by the value of a command-line option | written | 0 | 0 | 47.4 | 4 | 4 |  | 3 | 3 |  | 0 | window operator_order |


# dart: dart

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

**Not part of the article**: checked while DDC was developed.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `patch` | 256 | `configs/train.yaml: data.crop_size` |
| `frames` | 7 | `configs/train.yaml: data.num_frames` |


## 2. How DDC was connected, and the commands to run it again

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `DART's own`, with packages that environment lacked put ahead of it (`EXTRA_PATH` in `studies/wizard/run_trials.sh`).

```bash
python -m treatment_identity wizard --cwd /path/to/zDART/repo \
    --answers ddc_answers/dart.json --out ddc_out/dart/wizard \
    -- python scripts/train.py +trainer.num_sanity_val_steps=0 '~logger'
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/zDART/repo \
    --answers ddc_answers/dart.json --out ddc_out/dart/wizard --contract my_contract.yml \
    -- python scripts/train.py +trainer.num_sanity_val_steps=0 '~logger'
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


### The wizard on this project, step by step

#### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys; sys.path.insert(0, '/path/to/zDART/AbsoluteDegradation')"]` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/zDART/repo/data/REDS/train_sharp) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/zDART/repo/data/synthetic_eval/degraded) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/zDART/repo/data/synthetic_eval/gt) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"clean"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"degraded"` | not asked: the wizard was sure and used what it detected |


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/dart/results/created.wizard.txt):
  /path/to/zDART/repo/data/REDS/train_sharp (stand-in files added)
  /path/to/zDART/repo/data/synthetic_eval/degraded (stand-in files added)
  /path/to/zDART/repo/data/synthetic_eval/gt (stand-in files added)
used without asking (see the answers file): layout:/path/to/zDART/repo/data/synthetic_eval/degraded, layout:/path/to/zDART/repo/data/synthetic_eval/gt, min_frame_size, target_key, input_key
configs/train.yaml: data.crop_size changed to 128: the delivery follows
configs/train.yaml: data.num_frames changed to 3: the delivery follows
1 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/zDART/repo/data/synthetic_eval/degraded, /path/to/zDART/repo/data/synthetic_eval/gt, /path/to/zDART/repo/data/REDS/train_sharp)
configs/train.yaml: data.preload switched to True: not observable: with this value the dataset loaded its data when it was built
PASS  patch: declared 256 (configs/train.yaml: data.crop_size); all 6 stored sizes delivered as [256, 256]
PASS  frames: declared 7 (configs/train.yaml: data.num_frames); 7 frame(s) per item
PASS  configs/train.yaml: data.crop_size changed to 128: the delivery follows
PASS  configs/train.yaml: data.num_frames changed to 3: the delivery follows
```


#### What it wrote

Certificate: ✅ PASS (4 PASS); 55.0 s per run of the wizard.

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
| [certificate.adapter.json](results/certificate.adapter.json) | certificate through the adapter, with the requirements of Study 4 | [certificate.adapter.md](results/certificate.adapter.md) · [certificate.adapter.checks.csv](results/certificate.adapter.checks.csv) |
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


**What it delivers** (profile through the adapter):

|  |  |
|---|---|
| frame window | 5 frame(s) per item; 8 distinct windows over 8 draws |
| input | the stored checkerboard was delivered in none of 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole |
| operations | 12 distinct orders over 12 draws |


**Study 4, through its adapter: ⚠️ UNDECLARED**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `temporal_window` | consecutive frames, in a window that moves betwee… | [[0, 0, 1, 2, 3], [0, 1, 2, 3, 4], [1, 2, 3, 4, 5], [2, 3, … | written in studies/old_film/audit_old_film.py |
| ⚠️ UNDECL | `target_transforms` | 0 |  | written in studies/old_film/audit_old_film.py |
| ✅ PASS | `value_range` | {"lq": {"range": [-1.0, 1.0], "extrema required":… | {"lq": [-1.0, 1.0], "gt": [-1.0, 1.0]} | written in studies/old_film/audit_old_film.py |
| ✅ PASS | `channel_content` | {"lq": {"channels": 3, "distinct": false}, "gt": … | {"lq": {"channels": [3], "smallest difference between chann… | written in studies/old_film/audit_old_film.py |


**Study 5, through its training command: ✅ PASS**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [256, 256]}, {"s… | configs/train.yaml: data.crop_size |
| ✅ PASS | `requirement:frames` | 7 | 7 | configs/train.yaml: data.num_frames |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"s… |  |
| ✅ PASS | `follows:frames` |  | 3 |  |


## 4. Its rows in the tables of the studies


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Files composed by Hydra, with command-line overrides | written | 0 | 0 | 55.0 | 2 | 2 |  | 2 | 2 |  | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [256, 256, 3] | [256, 256, 3] | True |
| input shape | [256, 256, 3] | [256, 256, 3] | True |
| target range | [-1.0, 1.0] | [-1.0, 1.0] | True |
| input range | [-0.365, 1.0] | [-0.365, 0.906] | False |
| channels | 3 | 3 | True |
| identical channels | true | true | True |
| content | "crop" | "crop" | True |
| frames | 5 | 7 | False |
| distinct windows | 8 | 8 | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | true | true | True |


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

**Through its training command (wizard).** In the folder the project trains from, environment: `DART's own`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/zDART/repo
python -m treatment_identity wizard --cwd . --answers ddc_dart.json --follow-config \
    --profile ddc_out/dart/profile.json --certificate ddc_out/dart/certificate.json \
    -- python scripts/train.py +trainer.num_sanity_val_steps=0 '~logger'
```

The answers of the study: [answers.wizard.json](answers.wizard.json).



## 3. Results

| Result | What it holds | Readable report |
|---|---|---|
| [profile.adapter.json](results/profile.adapter.json) | profile through the adapter (Studies 3 and 4) | [profile.adapter.md](results/profile.adapter.md) |
| [certificate.adapter.json](results/certificate.adapter.json) | certificate through the adapter, with the requirements of Study 4 | [certificate.adapter.md](results/certificate.adapter.md) · [certificate.adapter.checks.csv](results/certificate.adapter.checks.csv) |
| [profile.wizard.json](results/profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](results/profile.wizard.md) |
| [certificate.wizard.json](results/certificate.wizard.json) | requirements of the configuration and of the contract, values followed, switches (Study 5) | [certificate.wizard.md](results/certificate.wizard.md) · [certificate.wizard.checks.csv](results/certificate.wizard.checks.csv) |
| [questions.wizard.json](results/questions.wizard.json) | every question the wizard asked, and how it was answered |  |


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


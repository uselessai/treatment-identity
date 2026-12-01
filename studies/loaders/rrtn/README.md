# rrtn: RRTN

Old-film restoration · Study 4 · [mountln/RRTN-old-film-restoration](https://github.com/mountln/RRTN-old-film-restoration) at commit `832495f24555`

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
| `frames` | 7 | `configs/rrtn.yaml: datasets.train.num_frame` |
| `scale` | 1 | `configs/rrtn.yaml: datasets.train.scale` |
| `rotation` | allowed | `configs/rrtn.yaml: datasets.train.use_rot` |
| `patch` | [128, 128] | `configs/rrtn.yaml: datasets.train.gt_size` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/old_film/vp_code.py](../../../studies/old_film/vp_code.py) (class `VPCodeAdapter`).

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RRTN", "repo": "/path/to/RRTN-old-film-restoration", "channels": 1, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/rrtn
```

With its contract ([contract.yml](contract.yml)):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RRTN", "repo": "/path/to/RRTN-old-film-restoration", "channels": 1, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/rrtn/contract.yml --out ddc_out/rrtn
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/RRTN-old-film-restoration
python -m treatment_identity wizard --cwd . --answers ddc_rrtn.json \
    --contract /path/to/treatment-identity/studies/loaders/rrtn/contract.yml \
    --follow-config --profile ddc_out/rrtn/profile.json \
    --certificate ddc_out/rrtn/certificate.json -- python VP_code/main_gan.py \
    --name rrtn --num_recursion 1 --epoch 30 --gpus 1
```

The answers of the study: [answers.wizard.json](answers.wizard.json).



## 3. Results

| Result | What it holds | Readable report |
|---|---|---|
| [certificate.adapter.json](results/certificate.adapter.json) | certificate through the adapter, with the requirements of Study 4 | [certificate.adapter.md](results/certificate.adapter.md) · [certificate.adapter.checks.csv](results/certificate.adapter.checks.csv) |
| [profile.wizard.json](results/profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](results/profile.wizard.md) |
| [certificate.wizard.json](results/certificate.wizard.json) | requirements of the configuration and of the contract, values followed, switches (Study 5) | [certificate.wizard.md](results/certificate.wizard.md) · [certificate.wizard.checks.csv](results/certificate.wizard.checks.csv) |
| [questions.wizard.json](results/questions.wizard.json) | every question the wizard asked, and how it was answered |  |


**What it delivers** (profile through the wizard):

|  |  |
|---|---|
| frame window | 7 frame(s) per item; 7 distinct windows over 8 draws |
| input | the stored checkerboard was delivered in none of 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole; 2 of 5 probes arrive rotated (by 90, 90 degrees) |
| operations | each of 28 functions made its calls in the same order in every draw |


**Study 4, through its adapter: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ⚠️ UNDECL | `precomputed_input` |  |  | no explicit applicability contract supplied |
| ✅ PASS | `temporal_window` | consecutive frames, in a window that moves betwee… | [[24, 25, 26, 27, 28], [7, 8, 9, 10, 11], [0, 1, 2, 3, 4], … | written in studies/old_film/audit_old_film.py |
| ⚠️ UNDECL | `target_transforms` | 0 |  | written in studies/old_film/audit_old_film.py |
| ❌ FAIL | `operator_trace` | random_permutation | ["blur->downsample->noise->jpeg"] | written in studies/old_film/audit_old_film.py |
| ✅ PASS | `value_range` | {"lq": {"range": [-1.0, 1.0], "extrema required":… | {"lq": [-0.9529411792755127, 0.6627451181411743], "gt": [-1… | written in studies/old_film/audit_old_film.py |
| ✅ PASS | `channel_content` | {"lq": {"channels": 1, "distinct": false}, "gt": … | {"lq": {"channels": [1], "smallest difference between chann… | written in studies/old_film/audit_old_film.py |
| ⚠️ UNDECL | `separability[RRTN_vs_RTN]` |  |  | no cross-project distinction requirement supplied |
| ⚠️ UNDECL | `separability[RRTN_vs_MambaOFR]` |  |  | no cross-project distinction requirement supplied |
| ⚠️ UNDECL | `separability[RRTN_vs_MgfrOFR]` |  |  | no cross-project distinction requirement supplied |
| ❌ FAIL | `geometry` | [180, 320] |  | written in studies/old_film/audit_old_film.py |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:frames` | 7 | 7 | configs/rrtn.yaml: datasets.train.num_frame |
| ✅ PASS | `requirement:scale` | 1 | 1.0 | configs/rrtn.yaml: datasets.train.scale |
| ✅ PASS | `requirement:rotation` | allowed | 2 of 5 probes rotated | configs/rrtn.yaml: datasets.train.use_rot |
| ✅ PASS | `requirement:patch` | [128, 128] | [{"stored": "stream fixture", "delivered": [128, 128]}, {"s… | configs/rrtn.yaml: datasets.train.gt_size |
| ✅ PASS | `requirement:window` | moves | moves | contract.yml (then at studies/wizard/contracts/) |
| ❌ FAIL | `requirement:operator_order` | random | fixed | contract.yml (then at studies/wizard/contracts/) |
| ✅ PASS | `follows:frames` |  | 3 |  |
| ✅ PASS | `follows:rotation` |  | 0 of 5 probes rotated |  |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [64, 64]}, {"sto… |  |


## 4. Its rows in the tables of the studies


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named by the value of a command-line option | written | 0 | 0 | 26.8 | 4 | 4 |  | 3 | 3 |  | 1 | operator_order |


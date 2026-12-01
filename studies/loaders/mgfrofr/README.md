# mgfrofr: MgfrOFR

Old-film restoration · Study 4 · [wscffaa/MgfrOFR](https://github.com/wscffaa/MgfrOFR) at commit `0302b90142d6`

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


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/old_film/vp_code.py](../../../studies/old_film/vp_code.py) (class `VPCodeAdapter`).

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3, "dataset_module": "basicofr.data.rtn_dataset", "degradation_module": "basicofr.data.degradations.core", "degradation_path": "basicofr/data/degradations/core.py", "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/mgfrofr
```

With its contract ([contract.yml](contract.yml)):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3, "dataset_module": "basicofr.data.rtn_dataset", "degradation_module": "basicofr.data.degradations.core", "degradation_path": "basicofr/data/degradations/core.py", "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/mgfrofr/contract.yml --out ddc_out/mgfrofr
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/MgfrOFR
python -m treatment_identity wizard --cwd . --answers ddc_mgfrofr.json \
    --contract /path/to/treatment-identity/studies/loaders/mgfrofr/contract.yml \
    --follow-config --profile ddc_out/mgfrofr/profile.json \
    --certificate ddc_out/mgfrofr/certificate.json -- python train.py \
    -opt options/train/mgfrofr_a3_full.yml
```

The answers of the study: [answers.wizard.json](answers.wizard.json).
 Its training command does not run at the audited commit (its README names scripts/train.py, which is absent, and train.py imports basicofr.archs, which the repository does not contain), so it was not connected through the wizard.



## 3. Results

| Result | What it holds | Readable report |
|---|---|---|
| [certificate.adapter.json](results/certificate.adapter.json) | certificate through the adapter, with the requirements of Study 4 | [certificate.adapter.md](results/certificate.adapter.md) · [certificate.adapter.checks.csv](results/certificate.adapter.checks.csv) |
| [questions.wizard.json](results/questions.wizard.json) | every question the wizard asked, and how it was answered |  |


**Study 4, through its adapter: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ⚠️ UNDECL | `precomputed_input` |  |  | no explicit applicability contract supplied |
| ❌ FAIL | `temporal_window` | consecutive frames, in a window that moves betwee… | [[0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, … | written in studies/old_film/audit_old_film.py |
| ⚠️ UNDECL | `target_transforms` | 0 |  | written in studies/old_film/audit_old_film.py |
| ❌ FAIL | `operator_trace` | random_permutation | ["blur->downsample->noise->jpeg"] | written in studies/old_film/audit_old_film.py |
| ✅ PASS | `value_range` | {"lq": {"range": [-1.0, 1.0], "extrema required":… | {"lq": [-0.7411764860153198, 0.9843137264251709], "gt": [-1… | written in studies/old_film/audit_old_film.py |
| ✅ PASS | `channel_content` | {"lq": {"channels": 3, "distinct": false}, "gt": … | {"lq": {"channels": [3], "smallest difference between chann… | written in studies/old_film/audit_old_film.py |
| ⚠️ UNDECL | `separability[MgfrOFR_vs_RTN]` |  |  | no cross-project distinction requirement supplied |
| ⚠️ UNDECL | `separability[MgfrOFR_vs_RRTN]` |  |  | no cross-project distinction requirement supplied |
| ⚠️ UNDECL | `separability[MgfrOFR_vs_MambaOFR]` |  |  | no cross-project distinction requirement supplied |
| ❌ FAIL | `geometry` | [180, 320] |  | written in studies/old_film/audit_old_film.py |


## 4. Its rows in the tables of the studies


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | not written | 0 | 0 |  | 0 | 0 |  | 0 | 0 |  | 0 |  |


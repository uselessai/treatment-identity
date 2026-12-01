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

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter \
    --adapter-args '{"root": "/path/to/GFPGAN"}' --out ddc_out/gfpgan
```

With its contract ([contract.yml](contract.yml)):

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter \
    --adapter-args '{"root": "/path/to/GFPGAN"}' \
    --contract studies/loaders/gfpgan/contract.yml --out ddc_out/gfpgan
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/GFPGAN
python -m treatment_identity wizard --cwd . --answers ddc_gfpgan.json \
    --contract /path/to/treatment-identity/studies/loaders/gfpgan/contract.yml \
    --follow-config --profile ddc_out/gfpgan/profile.json \
    --certificate ddc_out/gfpgan/certificate.json -- python gfpgan/train.py \
    -opt options/train_gfpgan_v1.yml
```

The answers of the study: [answers.wizard.json](answers.wizard.json).



## 3. Results

| Result | What it holds | Readable report |
|---|---|---|
| [profile.adapter.json](results/profile.adapter.json) | profile through the adapter (Studies 3 and 4) | [profile.adapter.md](results/profile.adapter.md) |
| [profile.wizard.json](results/profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](results/profile.wizard.md) |
| [certificate.wizard.json](results/certificate.wizard.json) | requirements of the configuration and of the contract, values followed, switches (Study 5) | [certificate.wizard.md](results/certificate.wizard.md) · [certificate.wizard.checks.csv](results/certificate.wizard.checks.csv) |
| [questions.wizard.json](results/questions.wizard.json) | every question the wizard asked, and how it was answered |  |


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


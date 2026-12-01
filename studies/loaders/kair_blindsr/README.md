# kair_blindsr: KAIR

Blind image super-resolution · Study 3, 4 · [cszn/KAIR](https://github.com/cszn/KAIR) at commit `fc1732f4a451`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

**Its contract**, [contract.yml](contract.yml), written for the study (how to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md)):

```yaml
# Study 4: the sample size KAIR BlindSR's configuration sets.
# Source: options/train_bsrgan_x4_psnr.json, datasets.train.H_size: 320
requirements:
  patch: 320
```

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 4 | `options/train_bsrgan_x4_psnr.json: scale` |
| `patch` | 320 | `options/train_bsrgan_x4_psnr.json: datasets.train.H_size` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_kair_blindsr.py](../../../studies/adapters/adapters_kair_blindsr.py) (class `KairBlindSRAdapter`).

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_kair_blindsr.py:KairBlindSRAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/kair_blindsr
```

With its contract ([contract.yml](contract.yml)):

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_kair_blindsr.py:KairBlindSRAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' \
    --contract studies/loaders/kair_blindsr/contract.yml --out ddc_out/kair_blindsr
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_kair_blindsr.json \
    --contract /path/to/treatment-identity/studies/loaders/kair_blindsr/contract.yml \
    --follow-config --profile ddc_out/kair_blindsr/profile.json \
    --certificate ddc_out/kair_blindsr/certificate.json -- python main_train_psnr.py \
    --opt options/train_bsrgan_x4_psnr.json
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
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees) |
| operations | 9 distinct orders over 12 draws |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 4 | 4.0 | options/train_bsrgan_x4_psnr.json: scale |
| ❌ FAIL | `requirement:patch` | 320 | [{"stored": "stream fixture", "delivered": [288, 288]}, {"s… | options/train_bsrgan_x4_psnr.json: datasets.train.H_size |
| ✅ PASS | `follows:scale` |  | 2.0 |  |
| ⏭️ SKIP | `follows:patch` |  |  |  |


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 108 | 3.111 | 0.9111 | 8 | 1 | 1 | fc1732f4a451 |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | N/A | this pipeline declares no pre-computed-input branch; the delivered tensor is not the checkerboard (bimodality 0.000, expected >=0.80). Not a divergence: nothin… |
| temporal_window | N/A | the arm declares a window of 1 frame(s): there is no temporal sampling for this gate to assert over |
| target_transforms | PASS | sharpen applied 0x per frame, as declared |
| operator_trace | PASS | 5 distinct orders over 12 draws |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees); no declaration… |
| sample_shape | FAIL | delivered 288x288 differs from the requested sample shape 320x320 |


**Study 3: one setting switched**, from [P_settings_sweep.csv](../../data_1.14.0/P_settings_sweep.csv):

| setting | value_a | value_b | compared | delivered_differs | branch_reached | unchanged_when_reached | changed_without_reach |
|---|---|---|---|---|---|---|---|
| degradation_type | bsrgan | bsrgan_plus | 16 | 16 | 16 | 0 | 0 |
| use_sharp | False | True | 16 | 16 | 16 | 0 | 0 |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 1 | 1 | 13.1 | 2 | 1 | patch | 2 | 1 |  | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [288, 288, 3] | [288, 288, 3] | True |
| input shape | [72, 72, 3] | [72, 72, 3] | True |
| target range | [0.0, 255.0] | [0.0, 1.0] | False |
| input range | [35.0, 222.0] | [0.137, 0.871] | False |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "crop" | "crop" | True |
| frames | 1 | null | False |
| distinct windows | null | null | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | true | true | True |


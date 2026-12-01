# uformer: Uformer

Image restoration · Study 3 · [ZhendongWang6/Uformer](https://github.com/ZhendongWang6/Uformer) at commit `65fc970a8ffc`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `patch` | 128 | `command line: train_ps` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_uformer.py](../../../studies/adapters/adapters_uformer.py) (class `UformerAdapter`).

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_uformer.py:UformerAdapter \
    --adapter-args '{"root": "/path/to/Uformer"}' --out ddc_out/uformer
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Uformer
python -m treatment_identity wizard --cwd . --answers ddc_uformer.json --follow-config \
    --profile ddc_out/uformer/profile.json \
    --certificate ddc_out/uformer/certificate.json -- python train/train_denoise.py \
    --arch Uformer_B --batch_size 32 --train_ps 128 \
    --train_dir ../datasets/denoising/sidd/train \
    --val_dir ../datasets/denoising/sidd/val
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
| input | the stored checkerboard was delivered in all 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole; 1 of 5 probes arrive rotated (by 90 degrees) |
| operations | the adapter exposes no operator instrumentation |


**Study 5, through its training command: ✅ PASS**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:patch` | 128 | [{"stored": "stream fixture", "delivered": [128, 128]}, {"s… | command line: train_ps |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [64, 64]}, {"sto… |  |


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 61 | 0.0994 | 0.3764 | 7 | 0 | 1 | 65fc970a8ffc |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | PASS | loader returns the pre-computed input at the loader-output boundary |
| temporal_window | N/A | the arm declares a window of 1 frame(s): there is no temporal sampling for this gate to assert over |
| target_transforms | PASS | sharpen applied 0x per frame, as declared |
| operator_trace | SKIP | no operator calls observed |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees); no declaration… |
| sample_shape | PASS | delivered 128x128, as declared |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Command-line options only, defaults in the code | written | 2 | 2 | 11.1 | 1 | 1 |  | 1 | 1 |  | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [128, 128, 3] | [128, 128, 3] | True |
| input shape | [128, 128, 3] | [128, 128, 3] | True |
| target range | [0.0, 1.0] | [0.0, 1.0] | True |
| input range | [0.0, 1.0] | [0.0, 1.0] | True |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "crop" | "crop" | True |
| frames | 1 | 1 | True |
| distinct windows | null | null | True |
| input source | "reads a pre-rendered input" | "reads a pre-rendered input" | True |
| operations observed | false | true | False |


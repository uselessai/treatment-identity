# ddcolor_lab: DDColor

Colourisation · Study 3, 4 · [piddnad/DDColor](https://github.com/piddnad/DDColor) at commit `2adb63f2656a`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 1 | `options/train/train_ddcolor.yml: scale` |
| `patch` | 256 | `options/train/train_ddcolor.yml: datasets.train.gt_size` |
| `rotation` | none | `options/train/train_ddcolor.yml: datasets.train.use_rot` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_ddcolor_lab.py](../../../studies/adapters/adapters_ddcolor_lab.py) (class `DDColorLabAdapter`).

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_ddcolor_lab.py:DDColorLabAdapter \
    --adapter-args '{"root": "/path/to/DDColor"}' --out ddc_out/ddcolor_lab
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/DDColor
python -m treatment_identity wizard --cwd . --answers ddc_ddcolor_lab.json \
    --follow-config --profile ddc_out/ddcolor_lab/profile.json \
    --certificate ddc_out/ddcolor_lab/certificate.json -- python basicsr/train.py \
    -opt options/train/train_ddcolor.yml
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
| content | reshape: the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same what… |
| operations | the adapter exposes no operator instrumentation |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 1 | 1.0 | options/train/train_ddcolor.yml: scale |
| ✅ PASS | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [256, 256]}, {"s… | options/train/train_ddcolor.yml: datasets.train.gt_size |
| ✅ PASS | `requirement:rotation` | none | 0 of 5 probes rotated | options/train/train_ddcolor.yml: datasets.train.use_rot |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"s… |  |
| ❌ FAIL | `follows:rotation` |  | 0 of 5 probes rotated |  |


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 166 | 0.0756 | 1.3574 | 7 | 0 | 1 | 2adb63f2656a |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | N/A | this pipeline declares no pre-computed-input branch; the delivered tensor is not the checkerboard (bimodality 0.000, expected >=0.80). Not a divergence: nothin… |
| temporal_window | N/A | the arm declares a window of 1 frame(s): there is no temporal sampling for this gate to assert over |
| target_transforms | PASS | sharpen applied 0x per frame, as declared |
| operator_trace | SKIP | no operator calls observed |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same whatever the … |
| sample_shape | PASS | delivered 256x256, as declared |


**Study 3: one setting switched**, from [P_settings_sweep.csv](../../data_1.14.0/P_settings_sweep.csv):

| setting | value_a | value_b | compared | delivered_differs | branch_reached | unchanged_when_reached | changed_without_reach |
|---|---|---|---|---|---|---|---|
| do_cutmix | False | True | 16 | 4 | 9 | 5 | 0 |
| do_fmix | False | True | 14 | 6 | 7 | 1 | 0 |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 0 | 0 | 17.8 | 3 | 3 |  | 2 | 1 | rotation | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [256, 256, 2] | [256, 256, 2] | True |
| input shape | [256, 256, 1] | [256, 256, 1] | True |
| target range | [-100.564, 90.579] | [-100.564, 90.579] | True |
| input range | [36.631, 78.198] | [36.631, 78.198] | True |
| channels | 2 | 2 | True |
| identical channels | false | false | True |
| content | "reshape" | "reshape" | True |
| frames | 1 | 1 | True |
| distinct windows | null | null | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | false | true | False |


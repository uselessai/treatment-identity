# e2fgvi: E2FGVI

Video inpainting · Study 3 · [MCG-NKU/E2FGVI](https://github.com/MCG-NKU/E2FGVI) at commit `709cbe319edc`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_e2fgvi.py](../../../studies/adapters/adapters_e2fgvi.py) (class `E2fgviAdapter`).

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_e2fgvi.py:E2fgviAdapter \
    --adapter-args '{"root": "/path/to/E2FGVI"}' --out ddc_out/e2fgvi
```

**Through its training command (wizard).** In the folder the project trains from, environment: `open-mmlab`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/E2FGVI
python -m treatment_identity wizard --cwd . --answers ddc_e2fgvi.json --follow-config \
    --profile ddc_out/e2fgvi/profile.json --certificate ddc_out/e2fgvi/certificate.json \
    -- python train.py -c configs/train_e2fgvi.json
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
| frame window | 8 frame(s) per item; 8 distinct windows over 8 draws |
| input | the stored checkerboard was delivered in none of 8 draws |
| content | reshape: the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same what… |
| operations | every draw realised the same order |


**Study 5, through its training command: ➖ INCONCLUSIVE**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 109 | 0.0598 | 2.1946 | 8 | 0 | 1 | 709cbe319edc |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | N/A | this pipeline declares no pre-computed-input branch; the sentinel generator was reached, so the loader re-generates. Not a divergence: nothing claimed it. |
| temporal_window | PASS | 8 distinct windows; 28/32 frames (87.5% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set |
| target_transforms | UNDECL | observed sharpen 0x per target frame; no expected count was declared in the inspected contract |
| operator_trace | PASS | fixed order, as declared |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | PASS | the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same whatever the … |
| sample_shape | PASS | delivered 240x432, as declared |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 3 | 1 | 23.9 | 0 | 0 |  | 0 | 0 |  | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [240, 432, 3] | [240, 432, 3] | True |
| input shape | [240, 432, 3] | [240, 432, 3] | True |
| target range | [-1.0, 1.0] | [-1.0, 1.0] | True |
| input range | [-1.0, 1.0] | [-1.0, 1.0] | True |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "reshape" | "reshape" | True |
| frames | 8 | 8 | True |
| distinct windows | 8 | 8 | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | true | true | True |


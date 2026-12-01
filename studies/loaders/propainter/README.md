# propainter: ProPainter

Video inpainting · Study 3 · [sczhou/ProPainter](https://github.com/sczhou/ProPainter) at commit `e870e79321c3`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_propainter.py](../../../studies/adapters/adapters_propainter.py) (class `ProPainterAdapter`).

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_propainter.py:ProPainterAdapter \
    --adapter-args '{"root": "/path/to/ProPainter"}' --out ddc_out/propainter
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/ProPainter
python -m treatment_identity wizard --cwd . --answers ddc_propainter.json \
    --follow-config --profile ddc_out/propainter/profile.json \
    --certificate ddc_out/propainter/certificate.json -- python train.py \
    -c configs/train_propainter.json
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
| frame window | 16 frame(s) per item; 8 distinct windows over 8 draws |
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
| 79 | 0.0484 | 4.6795 | 8 | 0 | 7 | e870e79321c3 |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | UNDECL | the loader requires source clips of at least 32 frames and nothing declared it: it failed on a 16-frame clip with IndexError and ran on a 32-frame one. At that… |
| temporal_window | PASS | 8 distinct windows; 32/32 frames (100.0% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set |
| target_transforms | UNDECL | the loader requires source clips of at least 32 frames and nothing declared it: it failed on a 8-frame clip with IndexError and ran on a 32-frame one. At that … |
| operator_trace | UNDECL | the loader requires source clips of at least 32 frames and nothing declared it: it failed on a 8-frame clip with IndexError and ran on a 32-frame one. At that … |
| value_range | UNDECL | the loader requires source clips of at least 32 frames and nothing declared it: it failed on a 16-frame clip with IndexError and ran on a 32-frame one. At that… |
| channel_content | UNDECL | the loader requires source clips of at least 32 frames and nothing declared it: it failed on a 16-frame clip with IndexError and ran on a 32-frame one. At that… |
| content_scale | UNDECL | the loader requires source clips of at least 32 frames and nothing declared it: it failed on a 8-frame clip with IndexError and ran on a 32-frame one. At that … |
| sample_shape | UNDECL | the loader requires source clips of at least 32 frames and nothing declared it: it failed on a 8-frame clip with IndexError and ran on a 32-frame one. At that … |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 3 | 0 | 24.6 | 0 | 0 |  | 0 | 0 |  | 0 |  |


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
| frames | 16 | 16 | True |
| distinct windows | 8 | 8 | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | true | true | True |


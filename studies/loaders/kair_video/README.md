# kair_video: KAIR

Video super-resolution · Study 3 · [cszn/KAIR](https://github.com/cszn/KAIR) at commit `fc1732f4a451`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 4 | `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale` |
| `input` | stored | `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.datar…` |
| `frames` | 30 | `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_f…` |
| `patch` | 256 | `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_si…` |
| `rotation` | allowed | `options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_r…` |


## 2. How DDC was connected, and the commands to run it again

Its adapter: [studies/adapters/adapters_kair_video.py](../../../studies/adapters/adapters_kair_video.py) (class `KairVideoTrainAdapter`).

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_kair_video.py:KairVideoTrainAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/kair_video
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_kair_video.json \
    --follow-config --profile ddc_out/kair_video/profile.json \
    --certificate ddc_out/kair_video/certificate.json -- python main_train_vrt.py \
    --opt options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json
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
| frame window | 5 frame(s) per item; 8 distinct windows over 8 draws |
| input | the stored checkerboard was delivered in all 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole |
| operations | the adapter exposes no operator instrumentation |


**Study 5, through its training command: ✅ PASS**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 4 | 4.0 | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: … |
| ✅ PASS | `requirement:input` | stored | stored | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: … |
| ✅ PASS | `requirement:frames` | 30 | 30 | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: … |
| ✅ PASS | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [256, 256]}, {"s… | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: … |
| ✅ PASS | `requirement:rotation` | allowed | 3 of 5 probes rotated | options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: … |
| ✅ PASS | `follows:scale` |  | 2.0 |  |
| ✅ PASS | `follows:frames` |  | 15 |  |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"s… |  |
| ✅ PASS | `follows:rotation` |  | 0 of 5 probes rotated |  |


## 4. Its rows in the tables of the studies


**Study 3: cost of the adapter**, from [P_effort.csv](../../data_1.14.0/P_effort.csv):

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 79 | 3.6284 | 0.9714 | 7 | 0 | 1 | fc1732f4a451 |


**Study 3: checks run through the adapter, without a contract**, from [P_portability_matrix.csv](../../data_1.14.0/P_portability_matrix.csv):

| gate | status | message |
|---|---|---|
| precomputed_input | PASS | loader returns the pre-computed input at the loader-output boundary |
| temporal_window | PASS | 8 distinct windows; 12/32 frames (37.5% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set |
| target_transforms | PASS | sharpen applied 0x per frame, as declared |
| operator_trace | SKIP | no operator calls observed |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the content arrives at its original scale: the loader crops it or passes it through whole; no declaration of this was found |
| sample_shape | PASS | delivered 256x256, as declared |


**Study 5: connecting through the training command**, from [W_wizard.csv](../../data_1.14.0/W_wizard.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 0 | 0 | 29.4 | 5 | 5 |  | 4 | 4 |  | 0 |  |


**Study 5: the profile through the adapter and through the wizard, field by field**, from [comparison_adapter_wizard.csv](../../data_1.14.0/comparison_adapter_wizard.csv):

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [256, 256, 3] | [256, 256, 3] | True |
| input shape | [256, 256, 3] | [64, 64, 3] | False |
| target range | [0.0, 255.0] | [0.0, 1.0] | False |
| input range | [0.0, 255.0] | [0.592, 1.0] | False |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "crop" | "crop" | True |
| frames | 5 | 30 | False |
| distinct windows | 8 | 8 | True |
| input source | "reads a pre-rendered input" | "reads a pre-rendered input" | True |
| operations observed | false | true | False |


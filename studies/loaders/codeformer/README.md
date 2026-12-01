# codeformer: CodeFormer

Face restoration · Study 5 (held out) · [sczhou/CodeFormer](https://github.com/sczhou/CodeFormer) at commit `b33cc7d639d6`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `patch` | 512 | `options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size` |


## 2. How DDC was connected, and the commands to run it again

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/CodeFormer
python -m treatment_identity wizard --cwd . --answers ddc_codeformer.json \
    --follow-config --profile ddc_out/codeformer/profile.json \
    --certificate ddc_out/codeformer/certificate.json -- python basicsr/train.py \
    -opt options/VQGAN_512_ds32_nearest_stage1.yml
```

The answers of the study: [answers.wizard.json](answers.wizard.json).



## 3. Results

| Result | What it holds | Readable report |
|---|---|---|
| [profile.wizard.json](results/profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](results/profile.wizard.md) |
| [certificate.wizard.json](results/certificate.wizard.json) | requirements of the configuration and of the contract, values followed, switches (Study 5) | [certificate.wizard.md](results/certificate.wizard.md) · [certificate.wizard.checks.csv](results/certificate.wizard.checks.csv) |
| [questions.wizard.json](results/questions.wizard.json) | every question the wizard asked, and how it was answered |  |


**What it delivers** (profile through the wizard):

|  |  |
|---|---|
| frame window | 1 frame(s) per item; single image: there is no window to move |
| input | the stored checkerboard was delivered in none of 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole |
| operations | each of 4 functions made its calls in the same order in every draw |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ❌ FAIL | `requirement:patch` | 512 | [{"stored": "stream fixture", "delivered": [512, 512]}, {"s… | options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.g… |
| ⏭️ SKIP | `follows:patch` |  |  |  |


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| File | written | 1 | 1 | 12.5 | 0 | patch | 0 |  |


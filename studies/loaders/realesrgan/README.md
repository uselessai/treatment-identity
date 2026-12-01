# realesrgan: Real-ESRGAN

Blind super-resolution · Study 5 (held out) · [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) at commit `a4abfb2979a7`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 4 | `options/train_realesrnet_x4plus.yml: scale` |
| `patch` | 256 | `options/train_realesrnet_x4plus.yml: gt_size` |
| `rotation` | none | `options/train_realesrnet_x4plus.yml: datasets.train.use_rot` |


## 2. How DDC was connected, and the commands to run it again

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Real-ESRGAN
python -m treatment_identity wizard --cwd . --answers ddc_realesrgan.json \
    --follow-config --profile ddc_out/realesrgan/profile.json \
    --certificate ddc_out/realesrgan/certificate.json -- python realesrgan/train.py \
    -opt options/train_realesrnet_x4plus.yml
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
| operations | each of 1 functions made its calls in the same order in every draw |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ❌ FAIL | `requirement:scale` | 4 | 1.0 | options/train_realesrnet_x4plus.yml: scale |
| ❌ FAIL | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [400, 400]}, {"s… | options/train_realesrnet_x4plus.yml: gt_size |
| ✅ PASS | `requirement:rotation` | none | 0 of 5 probes rotated | options/train_realesrnet_x4plus.yml: datasets.train.use_rot |
| ❌ FAIL | `follows:scale` |  | 1.0 |  |
| ❌ FAIL | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [400, 400]}, {"s… |  |
| ✅ PASS | `follows:rotation` |  | 3 of 5 probes rotated |  |


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| File | written | 1 | 0 | 15.8 | 1 | scale patch | 1 | scale patch |


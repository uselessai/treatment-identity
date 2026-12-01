# nafnet: NAFNet

Image restoration · Study 5 (held out) · [megvii-research/NAFNet](https://github.com/megvii-research/NAFNet) at commit `2b4af71ebe09`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 1 | `options/train/REDS/NAFNet-width64.yml: scale` |
| `input` | stored | `options/train/REDS/NAFNet-width64.yml: datasets.train.dataroot_lq` |
| `patch` | 256 | `options/train/REDS/NAFNet-width64.yml: datasets.train.gt_size` |
| `rotation` | allowed | `options/train/REDS/NAFNet-width64.yml: datasets.train.use_rot` |


## 2. How DDC was connected, and the commands to run it again

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/NAFNet
python -m treatment_identity wizard --cwd . --answers ddc_nafnet.json --follow-config \
    --profile ddc_out/nafnet/profile.json --certificate ddc_out/nafnet/certificate.json \
    -- python basicsr/train.py -opt options/train/REDS/NAFNet-width64.yml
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
| input | the stored checkerboard was delivered in all 8 draws |
| content | crop: the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees) |
| operations | each of 3 functions made its calls in the same order in every draw |


**Study 5, through its training command: ✅ PASS**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 1 | 1.0 | options/train/REDS/NAFNet-width64.yml: scale |
| ✅ PASS | `requirement:input` | stored | stored | options/train/REDS/NAFNet-width64.yml: datasets.train.datar… |
| ✅ PASS | `requirement:patch` | 256 | [{"stored": "stream fixture", "delivered": [256, 256]}, {"s… | options/train/REDS/NAFNet-width64.yml: datasets.train.gt_si… |
| ✅ PASS | `requirement:rotation` | allowed | 3 of 5 probes rotated | options/train/REDS/NAFNet-width64.yml: datasets.train.use_r… |
| ✅ PASS | `follows:patch` |  | [{"stored": "stream fixture", "delivered": [128, 128]}, {"s… |  |
| ✅ PASS | `follows:rotation` |  | 0 of 5 probes rotated |  |


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| File | written | 0 | 2 | 15.2 | 4 |  | 2 |  |


# hat: HAT

Image super-resolution · Study 5 (held out) · [XPixelGroup/HAT](https://github.com/XPixelGroup/HAT) at commit `1638a9a82258`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 2 | `options/train/train_HAT_SRx2_from_scratch.yml: scale` |
| `input` | stored | `options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.dataroot_lq` |
| `rotation` | allowed | `options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot` |


## 2. How DDC was connected, and the commands to run it again

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/HAT
python -m treatment_identity wizard --cwd . --answers ddc_hat.json --follow-config \
    --profile ddc_out/hat/profile.json --certificate ddc_out/hat/certificate.json \
    -- python hat/train.py -opt options/train/train_HAT_SRx2_from_scratch.yml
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
| operations | no operator calls were seen |


**Study 5, through its training command: ✅ PASS**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ✅ PASS | `requirement:scale` | 2 | 2.0 | options/train/train_HAT_SRx2_from_scratch.yml: scale |
| ✅ PASS | `requirement:input` | stored | stored | options/train/train_HAT_SRx2_from_scratch.yml: datasets.tra… |
| ✅ PASS | `requirement:rotation` | allowed | 3 of 5 probes rotated | options/train/train_HAT_SRx2_from_scratch.yml: datasets.tra… |
| ✅ PASS | `follows:scale` |  | 4.0 |  |
| ✅ PASS | `follows:rotation` |  | 0 of 5 probes rotated |  |


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| File | written | 0 | 0 | 11.5 | 3 |  | 2 |  |


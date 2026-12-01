# edsr: EDSR

Image super-resolution · Study 5 (held out) · [sanghyun-son/EDSR-PyTorch](https://github.com/sanghyun-son/EDSR-PyTorch) at commit `8dba5581a750`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).

**Requirements its own configuration states**, read by the wizard:

| Requirement | Value | From |
|---|---|---|
| `scale` | 2 | `command line: scale` |
| `patch` | 96 | `command line: patch_size` |


## 2. How DDC was connected, and the commands to run it again

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/EDSR-PyTorch/src
python -m treatment_identity wizard --cwd . --answers ddc_edsr.json --follow-config \
    --profile ddc_out/edsr/profile.json --certificate ddc_out/edsr/certificate.json \
    -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 \
    --reset --dir_data ../dataset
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
| frame window | not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, s… |
| input | not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, s… |
| content | not measurable: not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, so the fixtures do not re… |
| operations | not readable: AdapterError: the dataset read no data file to deliver this item: it loaded its data when it was built, s… |


**Study 5, through its training command: ❌ FAIL**

| Status | Check | Declared | Observed | Source of the requirement |
|---|---|---|---|---|
| ➖ N/A | `requirement:scale` | 2 |  | command line: scale |
| ⏭️ SKIP | `requirement:patch` | 96 |  | command line: patch_size |
| ⏭️ SKIP | `follows:scale` |  |  |  |
| ❌ FAIL | `follows:patch` |  |  |  |


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| Options | written | 3 | 2 | 4.6 | 0 |  | 0 | patch |


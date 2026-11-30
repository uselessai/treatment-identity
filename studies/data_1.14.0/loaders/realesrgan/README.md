# realesrgan: results of the studies

Results of DDC on this loader, as stored in `data_1.14.0`. Each JSON has a readable report next to it; the tables below are the rows of the study CSV files that concern this loader.

## Files

| JSON | What it holds | Readable report |
|---|---|---|
| [profile.wizard.json](profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](profile.wizard.md) |
| [certificate.wizard.json](certificate.wizard.json) | requirements of the configuration and contract, values followed, switches (Study 5) | [certificate.wizard.md](certificate.wizard.md) · [certificate.wizard.checks.csv](certificate.wizard.checks.csv) |
| [answers.wizard.json](answers.wizard.json) | answers the wizard used |  |
| [questions.wizard.json](questions.wizard.json) | every question the wizard asked, and how it was answered |  |


**Requirements read from the configuration and the contract (Study 5):** ❌ FAIL — `requirement:scale` FAIL, `requirement:patch` FAIL, `requirement:rotation` PASS, `follows:scale` FAIL, `follows:patch` FAIL, `follows:rotation` PASS


## Study 5: projects held out from the wizard's development

From [W_heldout.csv](../../W_heldout.csv), 1 row(s).

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| File | written | 1 | 0 | 15.8 | 1 | scale patch | 1 | scale patch |


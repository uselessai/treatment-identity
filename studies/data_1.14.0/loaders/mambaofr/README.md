# mambaofr: results of the studies

Results of DDC on this loader, as stored in `data_1.14.0`. Each JSON has a readable report next to it; the tables below are the rows of the study CSV files that concern this loader.

## Files

| JSON | What it holds | Readable report |
|---|---|---|
| [profile.wizard.json](profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](profile.wizard.md) |
| [certificate.wizard.json](certificate.wizard.json) | requirements of the configuration and contract, values followed, switches (Study 5) | [certificate.wizard.md](certificate.wizard.md) · [certificate.wizard.checks.csv](certificate.wizard.checks.csv) |
| [answers.wizard.json](answers.wizard.json) | answers the wizard used |  |
| [questions.wizard.json](questions.wizard.json) | every question the wizard asked, and how it was answered |  |


**Requirements read from the configuration and the contract (Study 5):** ❌ FAIL — `requirement:frames` PASS, `requirement:scale` PASS, `requirement:rotation` PASS, `requirement:patch` PASS, `requirement:window` FAIL, `requirement:operator_order` FAIL, `follows:frames` PASS, `follows:rotation` PASS, `follows:patch` PASS


## Study 5: connecting through the training command

From [W_wizard.csv](../../W_wizard.csv), 1 row(s).

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named by the value of a command-line option | written | 0 | 0 | 46.8 | 4 | 4 |  | 3 | 3 |  | 0 | window operator_order |


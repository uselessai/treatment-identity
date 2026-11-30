# mmagic: results of the studies

Results of DDC on this loader, as stored in `data_1.14.0`. Each JSON has a readable report next to it; the tables below are the rows of the study CSV files that concern this loader.

## Files

| JSON | What it holds | Readable report |
|---|---|---|
| [profile.adapter.json](profile.adapter.json) | profile through the adapter (Studies 3 and 4) | [profile.adapter.md](profile.adapter.md) |
| [profile.wizard.json](profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](profile.wizard.md) |
| [certificate.wizard.json](certificate.wizard.json) | requirements of the configuration and contract, values followed, switches (Study 5) | [certificate.wizard.md](certificate.wizard.md) · [certificate.wizard.checks.csv](certificate.wizard.checks.csv) |
| [answers.wizard.json](answers.wizard.json) | answers the wizard used |  |
| [questions.wizard.json](questions.wizard.json) | every question the wizard asked, and how it was answered |  |


**Requirements read from the configuration and the contract (Study 5):** ✅ PASS — `requirement:scale` PASS, `requirement:patch` PASS, `follows:scale` PASS, `follows:patch` PASS


## Study 3: cost of the adapter

From [P_effort.csv](../../P_effort.csv), 1 row(s).

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 72 | 5.114 | 1.3224 | 6 | 0 | 1 | 0a560bba9b79 |


## Study 3: checks run through the adapter, without a contract

From [P_portability_matrix.csv](../../P_portability_matrix.csv), 8 row(s).

| gate | status | message |
|---|---|---|
| precomputed_input | PASS | loader returns the pre-computed input at the loader-output boundary |
| temporal_window | PASS | 7 distinct windows; 30/32 frames (93.8% of the clip) reached in 8 probes at seed 0 --- a reproducible lower bound on coverage, not the reachable set |
| target_transforms | PASS | sharpen applied 0x per frame, as declared |
| operator_trace | SKIP | no operator calls observed |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the content arrives at its original scale: the loader crops it or passes it through whole; no declaration of this was found |
| sample_shape | SKIP | the subject's configuration declares no output size for this gate to assert |


## Study 5: connecting through the training command

From [W_wizard.csv](../../W_wizard.csv), 1 row(s).

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A Python configuration file | written | 1 | 2 | 23.4 | 2 | 2 |  | 2 | 2 |  | 0 |  |


## Study 5: the profile through the adapter and through the wizard, field by field

From [loaders/comparison.csv](../comparison.csv), 11 row(s).

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [512, 512, 3] | [256, 256, 3] | False |
| input shape | [512, 512, 3] | [64, 64, 3] | False |
| target range | [0.0, 255.0] | [0.0, 255.0] | True |
| input range | [0.0, 255.0] | [151.0, 255.0] | False |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "crop" | "crop" | True |
| frames | 5 | 15 | False |
| distinct windows | 7 | 8 | False |
| input source | "reads a pre-rendered input" | "reads a pre-rendered input" | True |
| operations observed | false | true | False |


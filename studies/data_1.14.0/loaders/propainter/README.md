# propainter: results of the studies

Results of DDC on this loader, as stored in `data_1.14.0`. Each JSON has a readable report next to it; the tables below are the rows of the study CSV files that concern this loader.

## Files

| JSON | What it holds | Readable report |
|---|---|---|
| [profile.adapter.json](profile.adapter.json) | profile through the adapter (Studies 3 and 4) | [profile.adapter.md](profile.adapter.md) |
| [profile.wizard.json](profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](profile.wizard.md) |
| [certificate.wizard.json](certificate.wizard.json) | requirements of the configuration and contract, values followed, switches (Study 5) | [certificate.wizard.md](certificate.wizard.md) · [certificate.wizard.checks.csv](certificate.wizard.checks.csv) |
| [answers.wizard.json](answers.wizard.json) | answers the wizard used |  |
| [questions.wizard.json](questions.wizard.json) | every question the wizard asked, and how it was answered |  |


**Requirements read from the configuration and the contract (Study 5):** ➖ INCONCLUSIVE — 


## Study 3: cost of the adapter

From [P_effort.csv](../../P_effort.csv), 1 row(s).

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 79 | 0.0484 | 4.6795 | 8 | 0 | 7 | e870e79321c3 |


## Study 3: checks run through the adapter, without a contract

From [P_portability_matrix.csv](../../P_portability_matrix.csv), 8 row(s).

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


## Study 5: connecting through the training command

From [W_wizard.csv](../../W_wizard.csv), 1 row(s).

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 3 | 0 | 24.6 | 0 | 0 |  | 0 | 0 |  | 0 |  |


## Study 5: the profile through the adapter and through the wizard, field by field

From [loaders/comparison.csv](../comparison.csv), 11 row(s).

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


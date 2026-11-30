# zerodce: results of the studies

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
| 41 | 0.0285 | 1.1404 | 7 | 0 | 1 | e0f4adc54d0f |


## Study 3: checks run through the adapter, without a contract

From [P_portability_matrix.csv](../../P_portability_matrix.csv), 8 row(s).

| gate | status | message |
|---|---|---|
| precomputed_input | PASS | loader returns the pre-computed input at the loader-output boundary |
| temporal_window | N/A | the arm declares a window of 1 frame(s): there is no temporal sampling for this gate to assert over |
| target_transforms | N/A | the arm declares no learning target (zero-reference): there is no target for this gate to assert over, and a count of zero transformations of a target that doe… |
| operator_trace | SKIP | no operator calls observed |
| value_range | PASS | 1 delivered stream(s) satisfy the declared finite range |
| channel_content | PASS | 1 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the loader reshapes the picture: its two axes are scaled differently, by 44.1% at source aspect 1.779, and the delivered proportions are the same whatever the … |
| sample_shape | PASS | delivered 256x256, as declared |


## Study 5: connecting through the training command

From [W_wizard.csv](../../W_wizard.csv), 1 row(s).

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Command-line options only, defaults in the code | written | 4 | 1 | 17.0 | 0 | 0 |  | 0 | 0 |  | 0 |  |


## Study 5: the profile through the adapter and through the wizard, field by field

From [loaders/comparison.csv](../comparison.csv), 11 row(s).

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | null | null | True |
| input shape | [256, 256, 3] | [256, 256, 3] | True |
| target range | null | null | True |
| input range | [0.137, 1.0] | [0.043, 1.0] | False |
| channels | null | null | True |
| identical channels | null | null | True |
| content | "reshape" | "reshape" | True |
| frames | 1 | 1 | True |
| distinct windows | null | null | True |
| input source | "one stream; source not classified" | "one stream; source not classified" | True |
| operations observed | false | true | False |


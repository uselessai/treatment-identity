# kair_blindsr: results of the studies

Results of DDC on this loader, as stored in `data_1.14.0`. Each JSON has a readable report next to it; the tables below are the rows of the study CSV files that concern this loader.

## Files

| JSON | What it holds | Readable report |
|---|---|---|
| [profile.adapter.json](profile.adapter.json) | profile through the adapter (Studies 3 and 4) | [profile.adapter.md](profile.adapter.md) |
| [profile.wizard.json](profile.wizard.json) | profile through the training command (Study 5) | [profile.wizard.md](profile.wizard.md) |
| [certificate.wizard.json](certificate.wizard.json) | requirements of the configuration and contract, values followed, switches (Study 5) | [certificate.wizard.md](certificate.wizard.md) · [certificate.wizard.checks.csv](certificate.wizard.checks.csv) |
| [answers.wizard.json](answers.wizard.json) | answers the wizard used |  |
| [questions.wizard.json](questions.wizard.json) | every question the wizard asked, and how it was answered |  |


**Requirements read from the configuration and the contract (Study 5):** ❌ FAIL — `requirement:scale` PASS, `requirement:patch` FAIL, `follows:scale` PASS, `follows:patch` SKIP


## Study 3: cost of the adapter

From [P_effort.csv](../../P_effort.csv), 1 row(s).

| adapter_loc | adapter_seconds | gates_seconds | gates_applicable | gates_failed | gates_undecl | commit |
|---|---|---|---|---|---|---|
| 108 | 3.111 | 0.9111 | 8 | 1 | 1 | fc1732f4a451 |


## Study 3: checks run through the adapter, without a contract

From [P_portability_matrix.csv](../../P_portability_matrix.csv), 8 row(s).

| gate | status | message |
|---|---|---|
| precomputed_input | N/A | this pipeline declares no pre-computed-input branch; the delivered tensor is not the checkerboard (bimodality 0.000, expected >=0.80). Not a divergence: nothin… |
| temporal_window | N/A | the arm declares a window of 1 frame(s): there is no temporal sampling for this gate to assert over |
| target_transforms | PASS | sharpen applied 0x per frame, as declared |
| operator_trace | PASS | 5 distinct orders over 12 draws |
| value_range | PASS | 2 delivered stream(s) satisfy the declared finite range and fixture anchors |
| channel_content | PASS | 2 delivered stream(s) retain the declared channel content |
| content_scale | UNDECL | the content arrives at its original scale: the loader crops it or passes it through whole; 3 of 5 probes arrive rotated (by 90, 90, 90 degrees); no declaration… |
| sample_shape | FAIL | delivered 288x288 differs from the requested sample shape 320x320 |


## Study 3: one setting switched

From [P_settings_sweep.csv](../../P_settings_sweep.csv), 2 row(s).

| setting | value_a | value_b | compared | delivered_differs | branch_reached | unchanged_when_reached | changed_without_reach |
|---|---|---|---|---|---|---|---|
| degradation_type | bsrgan | bsrgan_plus | 16 | 16 | 16 | 0 | 0 |
| use_sharp | False | True | 16 | 16 | 16 | 0 | 0 |


## Study 5: connecting through the training command

From [W_wizard.csv](../../W_wizard.csv), 1 row(s).

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_requirements | configured_met | configured_not_met | changed_values | changed_followed | changed_not_followed | contract_met | contract_not_met |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A file named on the command line | written | 1 | 1 | 13.1 | 2 | 1 | patch | 2 | 1 |  | 0 |  |


## Study 5: the profile through the adapter and through the wizard, field by field

From [loaders/comparison.csv](../comparison.csv), 11 row(s).

| field | adapter | wizard | same |
|---|---|---|---|
| target shape | [288, 288, 3] | [288, 288, 3] | True |
| input shape | [72, 72, 3] | [72, 72, 3] | True |
| target range | [0.0, 255.0] | [0.0, 1.0] | False |
| input range | [35.0, 222.0] | [0.137, 0.871] | False |
| channels | 3 | 3 | True |
| identical channels | false | false | True |
| content | "crop" | "crop" | True |
| frames | 1 | null | False |
| distinct windows | null | null | True |
| input source | "manufactures its input" | "manufactures its input" | True |
| operations observed | true | true | True |


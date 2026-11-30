# Results of the studies (data_1.14.0)

Every result of the article's studies, with a readable report next to each JSON file and links to the CSV files the article's tables come from. Written by `studies/make_reports.py`; nothing is recomputed.

## Studies 1 and 2: does DDC detect introduced defects, without false alarms?

A reference loader written for the purpose, eleven variants with one introduced defect each, and two conforming controls. This is the controlled validation of DDC itself.

|  |  |
|---|---|
| defects introduced | 11 |
| detected by their own check | 11 |
| checks that failed without cause | 0 |
| runs of the defect-free loader | 140 |
| false alarms | 0 |
| median time of a full run (s) | 0.507 |


Each defect and the check it targets. Here a FAIL is the right answer: the check saw the defect.

| Defect | What it does | Check | Status of the check | Detected? |
|---|---|---|---|---|
| ignore_precomputed | configuration flag is set and the loader does not read it | `precomputed_input` | ❌ FAIL | ✅ yes |
| prefix_window | sampling index is computed and then discarded; a fixed prefix is opened | `temporal_window` | ❌ FAIL | ✅ yes |
| frozen_window | window is sampled once and reused for every subsequent item | `temporal_window` | ❌ FAIL | ✅ yes |
| double_sharpen | the target is transformed twice where one transformation is declared | `target_transforms` | ❌ FAIL | ✅ yes |
| no_sharpen | a declared target transformation is not applied | `target_transforms` | ❌ FAIL | ✅ yes |
| fixed_order | an operator permutation is drawn and the loop indexes the unpermuted list | `operator_trace` | ❌ FAIL | ✅ yes |
| value_range | output range silently changes from [0,255] to [0,1] | `value_range` | ❌ FAIL | ✅ yes |
| channel_collapse | colour output silently collapses to replicated luminance | `channel_content` | ❌ FAIL | ✅ yes |
| aspect_squeeze | every picture is resized to a square, whatever its shape | `content_scale` | ❌ FAIL | ✅ yes |
| inert_factor | an experimental factor that does nothing | `separability` | ❌ FAIL | ✅ yes |
| geometry_squeeze | evaluation resize distorts the declared aspect ratio | `geometry` | ❌ FAIL | ✅ yes |


Files: [M_summary.json](M_summary.json) · [M_seeded_defects_matrix.csv](M_seeded_defects_matrix.csv) · [M_collateral.csv](M_collateral.csv) · [M_false_alarms.csv](M_false_alarms.csv) · [M2_multi_defect.csv](M2_multi_defect.csv) · [M_gate_cost.csv](M_gate_cost.csv) · [M_pass_cost.csv](M_pass_cost.csv)


## Studies 3, 4 and 5: every loader

One page per loader, with its JSON files, their reports and its rows of every study CSV.

| Loader | Adapter lines | Wizard profile | Configured requirements met | Not met |
|---|---|---|---|---|
| [basicsr_reds](loaders/basicsr_reds/README.md) | 93 | written | 5 |  |
| [codeformer](loaders/codeformer/README.md) |  | written | 0 | patch |
| [ddcolor_lab](loaders/ddcolor_lab/README.md) | 166 | written | 3 |  |
| [diffueraser](loaders/diffueraser/README.md) | 103 | written | 2 |  |
| [e2fgvi](loaders/e2fgvi/README.md) | 109 | written | 0 |  |
| [edsr](loaders/edsr/README.md) |  | written | 0 |  |
| [edsr_img](loaders/edsr_img/README.md) |  | written | 2 |  |
| [gfpgan](loaders/gfpgan/README.md) | 143 | written | 0 | patch |
| [hat](loaders/hat/README.md) |  | written | 3 |  |
| [kair_blindsr](loaders/kair_blindsr/README.md) | 108 | written | 1 | patch |
| [kair_video](loaders/kair_video/README.md) | 79 | written | 5 |  |
| [lama](loaders/lama/README.md) | 129 | written | 0 | patch |
| [mambaofr](loaders/mambaofr/README.md) |  | written | 4 |  |
| [mgfrofr](loaders/mgfrofr/README.md) |  | not written | 0 |  |
| [mimounet](loaders/mimounet/README.md) |  | written | 0 |  |
| [mmagic](loaders/mmagic/README.md) | 72 | written | 2 |  |
| [mprnet](loaders/mprnet/README.md) | 40 | written | 1 |  |
| [nafnet](loaders/nafnet/README.md) |  | written | 4 |  |
| [pix2pix_colorization](loaders/pix2pix_colorization/README.md) | 51 | written | 0 |  |
| [propainter](loaders/propainter/README.md) | 79 | written | 0 |  |
| [realesrgan](loaders/realesrgan/README.md) |  | written | 1 | scale patch |
| [restormer](loaders/restormer/README.md) | 83 | written | 3 |  |
| [retinexformer](loaders/retinexformer/README.md) |  | written | 3 |  |
| [rrtn](loaders/rrtn/README.md) |  | written | 4 |  |
| [rtn](loaders/rtn/README.md) |  | written | 4 |  |
| [srcnn](loaders/srcnn/README.md) |  | not written | 0 |  |
| [uformer](loaders/uformer/README.md) | 61 | written | 1 |  |
| [vrt](loaders/vrt/README.md) | 122 | written | 5 |  |
| [zerodce](loaders/zerodce/README.md) | 41 | written | 0 |  |


Files: [P_effort.csv](P_effort.csv) · [P_portability_matrix.csv](P_portability_matrix.csv) · [P_settings_sweep.csv](P_settings_sweep.csv) · [W_wizard.csv](W_wizard.csv) · [W_heldout.csv](W_heldout.csv) · [loaders/comparison.csv](loaders/comparison.csv)


## Study 4: certificates of the old-film restoration systems

| System | Overall | Failed checks | Files |
|---|---|---|---|
| [mambaofr](../old_film/certificates/released/mambaofr.md) | ❌ FAIL | `temporal_window`, `operator_trace`, `geometry` | [JSON](../old_film/certificates/released/mambaofr.json) · [CSV](../old_film/certificates/released/mambaofr.checks.csv) |
| [mgfrofr](../old_film/certificates/released/mgfrofr.md) | ❌ FAIL | `temporal_window`, `operator_trace`, `geometry` | [JSON](../old_film/certificates/released/mgfrofr.json) · [CSV](../old_film/certificates/released/mgfrofr.checks.csv) |
| [rrtn](../old_film/certificates/released/rrtn.md) | ❌ FAIL | `operator_trace`, `geometry` | [JSON](../old_film/certificates/released/rrtn.json) · [CSV](../old_film/certificates/released/rrtn.checks.csv) |
| [rtn](../old_film/certificates/released/rtn.md) | ❌ FAIL | `temporal_window`, `operator_trace`, `geometry` | [JSON](../old_film/certificates/released/rtn.json) · [CSV](../old_film/certificates/released/rtn.checks.csv) |


## Study 6: other tools on five defects

Files: [C_tool_comparison.csv](comparison/C_tool_comparison.csv) · [C_tool_comparison.json](comparison/C_tool_comparison.json) · [C_tool_comparison_external.json](comparison/C_tool_comparison_external.json)


# Validating DDC: how do we know the checks are right?

A checker is only useful if its verdicts can be trusted: a check must fail when
the property it checks is broken, pass when it is not, and say on what
evidence it decided. This page lists the ways DDC is validated, from the one
that runs with every report to the ones you can run on your own loader, and
what each establishes.

| # | How | What it establishes | Where you see it | Time |
|---|---|---|---|---|
| 1 | Self-test, run with every report | in **this environment**, every delivery check fails on a loader with its defect and passes on one without | "Can these checks be trusted?" in every `.md` report | < 1 s |
| 2 | Unit tests | the parts of DDC behave as specified (107 tests) | `python -m unittest discover -s tests` | 10 s |
| 3 | Controlled campaign (Studies 1 and 2 of the article) | 11 introduced defects all detected by their own check, none by another; no false alarm in 140 runs; 34 pairs of defects all detected | `studies/data_1.14.0/README.md` | 2 min |
| 4 | Mutation of **your** loader | the same, on the code you actually use | `examples/03_mutants.py` → `mutants.md` | 1 min |
| 5 | Looking for yourself | what DDC reads from each delivered image is what a person sees | `examples/04_inspect.py` → `inspect.md` | 15 s |
| 6 | Trace of each verdict | every status can be followed back to its requirement, source, rule and raw values | every certificate's `.md` | — |
| 7 | Two independent ways of connecting | the adapter and the training command (wizard) describe the same loader alike | Study 5: `studies/data_1.14.0/comparison_adapter_wizard.csv` | — |
| 8 | Comparison with other tools | on five defects, what DDC reports that linters, data validators and hand-written tests do not | Study 6: `studies/data_1.14.0/comparison/` | — |

## 1. The self-test, in every report

`treatment-identity-selftest` (or `python selftest.py` in a clone) builds a
reference loader that honours its contract and six copies of it with one
defect each, plus cases for comparing two conditions and for the evaluation
geometry. It requires:

* the reference loader to pass every delivery check;
* each defective copy to fail **its own** check, and no other;
* a condition that changes nothing to fail separability, and one that changes
  the data to pass it;
* a squeezed evaluation shape to fail geometry, and a faithful one to pass.

Every Markdown report runs it once, in the environment where the report is
written, and shows the result and the full output under **"Can these checks
be trusted?"**. A report whose self-test failed should not be trusted: some
library in that environment changes what DDC reads. (Set
`DDC_REPORT_SELFTEST=0` to skip it.)

## 2. Unit tests

```bash
python -m unittest discover -s tests
```

107 tests of the fixtures and how they are decoded, each check, the
certificate and its schema, the profile, the requirements, the wizard and the
report.

## 3. The controlled campaign of the article (Studies 1 and 2)

A loader written for the purpose behaves like a video-restoration loader:
random window of five frames, stored or generated input, target sharpened
once, colour frames in [0, 255], pictures kept at their scale. Eleven copies
each change one of these behaviours; two controls are correct. Every check is
run on every copy; each defect must make exactly its own check fail.

```bash
python studies/campaign_M_seeded_defects.py --seeds 20 --out /tmp/m
python studies/campaign_M2_multi_defect.py --seeds 5 --out /tmp/m
```

| Result (release 1.14.0, rerun with 1.15.0, 1.16.0 and 1.17.0: identical) | |
|---|---|
| defects detected by their own check | 11 of 11 |
| checks that failed without cause | 0 |
| false alarms on the defect-free loader | 0 in 140 runs (7 checks × 20 fixture seeds) |
| pairs of defects, both detected | 34 pairs, 170 of 170 runs |
| extra failures in pairs | 5, all in one pair: averaging the colour channels also removes the 0/255 anchors the range check reads, a visible effect of that defect |

The table of every defect and its check is in
[`studies/data_1.14.0/README.md`](../studies/data_1.14.0/README.md); the raw
results in `M_seeded_defects_matrix.csv`, `M_false_alarms.csv` and
`M2_multi_defect.csv` next to it.

What this does **not** establish: how well DDC detects defects nobody
thought of. The defects were designed by the authors; a loader can keep every
property DDC reads and still pair an input with the wrong target.

## 4. Mutation of your own loader

The strongest check for *your* experiment: break your own loader, one line at
a time, in the ways that would matter, and see that DDC notices.

```bash
python examples/03_mutants.py
```

copies the toy project's `data.py`, changes one line in each copy and runs the
same requirements on all of them:

| Copy | The changed line | Must fail | Failed |
|---|---|---|---|
| original | — | nothing | nothing ✅ |
| `frozen_window` | `window = names[:self.num_frame]` | `requirement:window` | `requirement:window` ✅ |
| `made_input` | `lq = [cv2.GaussianBlur(f, (5, 5), 2) for f in gt]` | `requirement:input` | `requirement:input` ✅ |
| `reshape` | `cv2.resize(f, (p, p))` instead of a crop | `requirement:content` | `requirement:content` ✅ |
| `no_rescale` | no `/ 255.0` | `requirement:value_range` | `requirement:value_range` ✅ |
| `fixed_frames` | `self.num_frame = 3` | `requirement:frames` | `requirement:frames` ✅ |
| `grey` | frames averaged to grey, copied to three channels | `channel_content` | `channel_content` ✅ |

To do it on your project, copy the script, point `ORIGINAL` at your loader's
file and write the mutations as `(line, new line, check that must fail)`. The
script exits with status 1 if any copy is missed or fails a check it should
not.

## 5. Looking for yourself

```bash
python examples/04_inspect.py                       # or --mutant frozen_window
```

runs the loader on the same fixtures and seeds as the profile, saves every
delivered image, and writes next to each one the value DDC reads with its own
functions: the frame number of each delivered frame, the checkerboard score of
the delivered input, the scale factor of each axis, the value range and the
difference between channels. You can check each reading by eye, and against
the profile, which the page quotes.

## 6. The trace of each verdict

In every certificate's report, each verdict opens to show:

1. the requirement and where it comes from (`contract.yml`, or
   `options.yml: datasets.train.num_frame`);
2. what DDC ran and the rule it applied ("frame-window fixture, 8 draws,
   every delivered frame decoded back to its index: 'moves' if more than one
   distinct window appears");
3. what it observed;
4. the verdict;
5. the raw values, and where they are in the JSON.

The record names the DDC version and commit that wrote it, the command, the
seeds, the random generators no seed controls, and the package versions; the
JSON is validated against its schema when it is written.

## 7. Two ways of connecting, one description

Study 5 described the 16 loaders of Study 3 both through hand-written
adapters and through their own training commands. The two profiles agree in 4
loaders, in 4 more in everything but the operations (which the wizard records
and those adapters did not), and the other 8 differ exactly where the adapter
and the training configuration set different values (number of frames, scale,
patch). Field by field: `studies/data_1.14.0/comparison_adapter_wizard.csv`.

## 8. Other tools on the same defects

Study 6 gave five defects found by DDC (a frame window that never moves and
an operation order that never changes in RTN and MambaOFR, a reshaping in
Zero-DCE, an unenforced size in GFPGAN, an image mixing that leaves samples
unchanged in DDColor) to two static analysers, a data validator, a drift
detector and hand-written tests. DDC reported all five from the released
loader alone; the others reported at most three, and the drift detector only
against a corrected copy of the loader. Results:
`studies/data_1.14.0/comparison/`.

## Limits

* A verdict holds for the recorded requirement, fixtures, seeds, environment
  and observation point (the loader's output), not for the loader in general.
* DDC reads what its fixtures make visible: frame identities, value scale,
  channels, scale of the content, the stored input and recorded operations.
  It does not check labels, the pairing of inputs with targets, or
  normalisation statistics. A horizontal flip does not show (the content
  fixture is mirror-symmetric).
* Through an adapter, operations are recorded only for the functions it names;
  through the wizard, calls inside libraries are not recorded, only the calls
  your code makes into them.

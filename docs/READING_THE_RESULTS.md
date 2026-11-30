# Reading the results

Every run of DDC writes JSON (the record, for machines and for the archive) and,
next to it, a Markdown report (for people). Verdicts also get a CSV. Examples
of all of them, from one run of the examples, are in
[`examples/sample_output/`](../examples/sample_output/).

## The files

| File | Written by | What it holds |
|---|---|---|
| `profile.json` | every run (`describe_loader`, the wizard's `--profile`) | what the loader delivered: no requirement, no verdict |
| `profile.md` | written next to it | the same, readable |
| `certificate.json` | runs with requirements (`Certificate.write`, the wizard's `--certificate`) | the profile, a status per requirement with its evidence, and the run's context; validated against the JSON schema `treatment-certificate/1.3` |
| `certificate.md` | written next to it | the report: result, how DDC is validated, verdicts, the trace of each verdict, the profile |
| `certificate.checks.csv` | written next to it | one row per check: check, status, declared, observed, source, message |
| `ddc_answers.json` | the wizard | every answer it used, including proposals it accepted without asking |
| `ddc_answers.created.txt` | the wizard | files it created (never removed by it) |

The terminal shows a summary too: one line per check
(`PASS  frames: declared 5 (options.yml: datasets.train.num_frame); 5 frame(s) per item`).

To write a report for a JSON written earlier, or by another tool:

```bash
python -m treatment_identity.report certificate.json profile.json
```

## The statuses

A check can end in more ways than pass or fail:

| Status | Meaning | Example |
|---|---|---|
| ✅ `PASS` | the delivery met the declared requirement | 5 frames declared, 5 delivered |
| ❌ `FAIL` | the delivery contradicts the declared requirement | the window must move; the same window came back in all 8 draws |
| ⚠️ `UNDECL` | no requirement was declared: the observation is reported **without a verdict** | the target is sharpened once per frame, and no document says how often it should be |
| ➖ `N/A` | the contract says the check does not apply to this loader | a loader that always makes its input has no stored input to check |
| ⏭️ `SKIP` | a requirement was declared but DDC could not obtain the observation | no operation was recorded, so the order cannot be judged |

The overall status of a certificate: `FAIL` if any check failed;
`UNDECLARED` if a requirement was missing; `INCONCLUSIVE` if no check passed;
`PARTIAL` if some passed and others were skipped; `PASS` otherwise. An error
that stops the loader is reported apart: no observation was obtained.

**What a status means, and what it does not.** Every verdict concerns the
recorded requirement, fixtures, seeds and environment, at the loader's output.
`PASS` says the delivery met that requirement in that run; it does not prove
the loader correct in general, nor that real data are labelled correctly.
`FAIL` says the delivery contradicted the requirement; whether it matters for
the experiment is the experimenter's decision. `UNDECL` is not a fault of the
loader: it shows a requirement nobody wrote down.

## The report, part by part

1. **Files**: links to the JSON and the CSV it was written from.
2. **Result**: the overall status and the count of each status.
3. **Can these checks be trusted?** The version of DDC that wrote the record
   and the report, the schema, and **the self-test of DDC run in this
   environment when the report was written**, with its full output. See
   [VALIDATING_DDC.md](VALIDATING_DDC.md).
4. **Verdicts**: one row per check, with what was declared, what was
   observed and where the requirement comes from (a contract file, or a file
   and key of your configuration such as `options.yml: datasets.train.num_frame`).
5. **Trace of each verdict**: each one opens to show the chain from the
   requirement to the status:
   1. the requirement and its source;
   2. what DDC ran (which fixture, how many draws) and the rule it applied;
   3. what DDC observed;
   4. the verdict;
   5. the raw evidence, and where it is in the JSON (`gates[3].evidence`).
6. **What the loader delivered (profile)**, in tables:
   * *Streams*: shape of one frame, frames per item, value range, channels,
     and whether the channels are identical, for the input and the ground truth.
   * *Frame window*: frames per item and how many different windows appeared.
   * *Input source*: whether the stored input came back, with the score of
     each draw.
   * *Content scale*: one row per fixture shape (16:9, 4:3, 1:1, 3:4, 9:16),
     the stored and delivered sizes and the scale factor of each axis.
   * *Operations*: how many times each recorded function ran per delivered
     frame, and whether their order changed between draws.
   * *Settings switched* (wizard): for each true/false setting, whether the
     delivery changed.
7. **Environment**: Python, platform and package versions.

## The JSON

The certificate's fields are listed in the schema
(`treatment_identity/schemas/treatment-certificate-1.3.schema.json`):

* identification: `pipeline`, `expected_treatment`, `schema`, `created_utc`;
* provenance: `repository`, `commit`, `working_tree_dirty`;
* the run: seeds and the random generators no seed controls
  (`uncontrolled_rng`), `environment` (including the DDC version since 1.15),
  `notes` (including the command that wrote the record);
* `gates`: one entry per check, `{gate, status, message, evidence}`;
  `evidence` holds `declared`, `observed`, `source` and the values behind the
  status;
* `profile`; `status`, `failed_gates`, `undeclared_gates` (derived from the
  checks, never supplied).

To read them in code:

```python
import json
cert = json.load(open("out/certificate.json"))
for g in cert["gates"]:
    print(g["status"], g["gate"], g["evidence"].get("declared"), g["evidence"].get("observed"))
```

## The results of the article

Every result of the article's studies has a report next to its JSON, and every
loader a page with its files and its rows of the study CSV files:
[`studies/data_1.14.0/README.md`](../studies/data_1.14.0/README.md). The
certificates of the old-film systems (Study 4) are in
[`studies/old_film/certificates/released/`](../studies/old_film/certificates/released/).

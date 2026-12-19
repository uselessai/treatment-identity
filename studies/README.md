# Studies

The studies of the article *The data-delivery checker: testing what data
loaders deliver in deep-learning experiments*, with
the scripts that ran them and their results. Every study was run with the DDC
package of release 1.14.0 (release 1.14.1 adds Study 6 and leaves the package
unchanged, so the results are those of 1.14.0), on one performance core of an Intel Core i9-12900K, with one
thread and no GPU (`taskset -c 4`, `OMP_NUM_THREADS=1`,
`CUDA_VISIBLE_DEVICES=`). External projects are not included; they are cloned
at the commits listed in the certificates and in `data_1.14.0/P_effort.csv`.

## Where things are

```
studies/
  loaders/<loader>/       ONE FOLDER PER ARCHITECTURE (start at loaders/README.md)
    README.md             its page: what it must deliver, how DDC was connected, the commands, the results
    contract.yml          what it must deliver (when a contract was written)
    person.wizard.json    the answers the person gave the wizard (Study 5)
    answers.wizard.json   every answer the wizard used: the person's, the proposals accepted,
                          what it found without asking
    results/              what DDC wrote: profile.adapter, certificate.adapter (Study 4),
                          profile.wizard, certificate.wizard, questions.wizard; each JSON
                          with its report (.md) and, for a certificate, its checks (.checks.csv);
                          console.wizard.txt (what the wizard printed), created.wizard.txt
                          (what it created in the project)
  data_1.14.0/            the tables of each study: M_* (Studies 1, 2), P_* (Study 3),
                          W_* (Study 5), comparison/ (Study 6); index in data_1.14.0/README.md
  adapters/               the adapters of the sixteen loaders of Study 3
  old_film/               the adapter and audit of the old-film systems (Study 4),
                          the documents inspected, and the repeated draws
  wizard/                 how Study 5 ran the wizard; wizard/README.md: every project, its call,
                          what had to be answered, what it printed and wrote
  COMMANDS.md             the command lines of every loader, in one page
```

How to write a contract: [`../docs/CONTRACTS.md`](../docs/CONTRACTS.md).

| Study | Question | Script | Results |
|---|---|---|---|
| 1, 2 | Does DDC detect introduced defects, without false alarms, and at what cost? | `campaign_M_seeded_defects.py`, `campaign_M2_multi_defect.py` | `data_1.14.0/M_*` |
| 3 | What does applying DDC to sixteen external loaders cost, and what does it report about them? | `campaign_P_portability.py`, `profile_loader.py`, `sweep_settings.py`, `adapters/` | `data_1.14.0/P_*` |
| 4 | Which defects appear in four released old-film restoration systems that share code? | `old_film/audit_old_film.py`, `old_film/repeat_draws.py` | `loaders/<system>/results/certificate.adapter.json`, `old_film/certificates/repeat_draws.csv` |
| 5 | How much of connecting DDC, and of its requirements, comes from each project's training command and configuration? | `wizard/run_trials.sh`, `wizard/trial.py`, `wizard/summarize.py` | `data_1.14.0/W_wizard.csv`, `data_1.14.0/W_heldout.csv`, `loaders/<loader>/results/` |
| 6 | What do ruff, pylint, Deepchecks, Evidently and hand-written tests report on five defects that DDC detects (RTN and MambaOFR: frame window, operation order; Zero-DCE: reshaping; GFPGAN: size; DDColor: image mixing)? | `compare_tools.py`, `compare_tools_external.py` | `data_1.14.0/comparison/` |
| 4, follow-ups | DDColor image mixing | `campaign_S_ddcolor_cutmix.py`, `probe_ddcolor_cutmix.py` | printed |

`old_film/documents/` holds the documents inspected for Study 4 (publications,
README files at the audited commits, search log and decisions) and a verifier
that checks them against the certificates. `figures/` holds the scripts that
draw the article's figures from the released loaders. Results of earlier
releases are in the history of this repository and in their Zenodo archives.

## Command lines of every project

The wizard on every project, step by step (the call, every question and how it
was answered, what it printed, the files it wrote):
[`wizard/README.md`](wizard/README.md).

[`COMMANDS.md`](COMMANDS.md), written by `make_commands.py`, gives for every
loader the DDC command lines: `profile` through its adapter, `check` against
its contract (`loaders/<loader>/contract.yml`), and `wizard` through the project's
training command, as `wizard/run_trials.sh` and `wizard/run_heldout.sh` ran
them, with what the study obtained.

## Readable reports

`make_reports.py` writes a Markdown report next to every JSON of
`loaders/<loader>/results/`, the page of every loader
(`loaders/<loader>/README.md`), the list of loaders
([`loaders/README.md`](loaders/README.md)) and the index of the studies
([`data_1.14.0/README.md`](data_1.14.0/README.md)). `run_all.sh` runs it last.

```bash
python studies/make_reports.py --data studies/data_1.14.0
```

## Commands

The inspected projects are separate clones, all in one folder. The adapters
and campaigns look for them in `DDC_PROJECTS`, or, without it, in the folder
that holds the folder this repository was cloned into
(`studies/adapters/_paths.py`). The wizard's trials and reruns read the paths
of the machine that runs them from `studies/wizard/paths.local.env`, which is
not in git: copy `studies/wizard/paths.example.env` beside it and fill it in.

```bash
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1
taskset -c 4 python studies/campaign_M_seeded_defects.py --seeds 20 --out studies/data_1.14.0
taskset -c 4 python studies/campaign_M2_multi_defect.py --seeds 5 --out studies/data_1.14.0
taskset -c 4 python studies/campaign_P_portability.py --out studies/data_1.14.0
taskset -c 4 python studies/profile_loader.py --data studies/data_1.14.0
taskset -c 4 python studies/sweep_settings.py --out studies/data_1.14.0
taskset -c 4 python studies/old_film/audit_old_film.py --repos /path/to/clones \
    --bank /path/to/noise_data --out studies/loaders
taskset -c 4 python studies/old_film/repeat_draws.py --repos /path/to/clones \
    --bank /path/to/noise_data --draws 100 --seeds 5
python studies/old_film/documents/verify_documentary_audit.py
# Study 6: other tools on the released loaders and on copies with one line corrected
python studies/compare_tools.py --repos /path/to/clones --bank /path/to/noise_data \
    --natural /path/to/DAVIS/camel --out studies/data_1.14.0/comparison
python studies/compare_tools_external.py --projects /path/with/zZero-DCE,zGFPGAN,zDDColor \
    --natural /path/to/DAVIS --out studies/data_1.14.0/comparison
# Study 5: the wizard on the twenty-one loaders, each in its own environment, then
# each trial into its loader's folder, the summary, and the article's two tables
bash studies/wizard/run_trials.sh
python studies/wizard/summarize.py --data studies/data_1.14.0 \
    --cost-tex tab_cost17.tex --tex tab_wizard.tex
# Study 5, held out: the wizard, unchanged (wizard/heldout_frozen.sha256), on eight
# projects not used to develop it; their trials go to W_heldout.csv, apart from the
# twenty-one loaders
# (the hashes are those of release 1.14.1, with which the held-out projects ran:
#  check them in a checkout of that tag, git checkout v1.14.1)
sha256sum -c studies/wizard/heldout_frozen.sha256
bash studies/wizard/run_heldout.sh
python studies/wizard/summarize.py --data studies/data_1.14.0 --heldout-tex tab_heldout.tex
```

The roots of the external projects are set in `campaign_P_portability.py`
(`SUBJECTS`); `audit_old_film.py` expects clean clones of RTN, RRTN,
MambaOFR and MgfrOFR under `--repos`.

Results about one loader are kept once, in `loaders/<loader>/results/` (see
`data_layout.py`): `profile.adapter.json`, taken through its adapter (Studies 3
and 4); `certificate.adapter.json` for the old-film systems (Study 4); and from
Study 5 `profile.wizard.json`, `certificate.wizard.json` (the requirements the
configuration states, the configured values changed and the true/false
settings switched) and `questions.wizard.json` (every question and how it was
answered), `console.wizard.txt` and `created.wizard.txt`; `answers.wizard.json` and
`person.wizard.json` are beside the contract.
`data_1.14.0/comparison_adapter_wizard.csv` sets the two profiles of each
loader side by side, field by field. `run_trials.sh` gives each project's training command and the
environment it runs in; packages an environment lacked were installed beside
it, in the folder that `ENVS` names.

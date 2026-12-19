#!/usr/bin/env python3
"""One folder per architecture, with everything about it, and the index of the studies.

    python studies/make_reports.py [--data studies/data_1.14.0]

For every loader in studies/loaders/<loader>/ it writes:
  * a readable report next to each JSON of results/ (<name>.md, and
    <name>.checks.csv for a certificate);
  * README.md, the loader's page: the project, its contract (what it must
    deliver) and the requirements its configuration states, how DDC was
    connected (its adapter, its training command), the commands to run it
    again, its results with their reports, and its rows of every study table;
and studies/loaders/README.md (every architecture) and <data>/README.md (the
studies). Nothing is recomputed: every value comes from the JSON, YAML and CSV
files.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))

from treatment_identity.report import (_cell, _declared_observed_source,   # noqa: E402
                                       _mark, _table, write_report)
import make_commands as mc                                                  # noqa: E402

LOADERS = HERE / "loaders"
NOT_IN_ARTICLE = {"dart"}

# Columns of each study table that a reader of one loader needs.
CSV_VIEWS = {
    "P_effort.csv": ("Study 3: cost of the adapter", "subject",
                     ["adapter_loc", "adapter_seconds", "gates_seconds", "gates_applicable", "gates_failed",
                      "gates_undecl", "commit"]),
    "P_portability_matrix.csv": ("Study 3: checks run through the adapter, without a contract", "subject",
                                 ["gate", "status", "message"]),
    "P_settings_sweep.csv": ("Study 3: one setting switched", "subject",
                             ["setting", "value_a", "value_b", "compared", "delivered_differs", "branch_reached",
                              "unchanged_when_reached", "changed_without_reach"]),
    "W_wizard.csv": ("Study 5: connecting through the training command", "subject",
                     ["configuration", "profile", "person_loader", "person_layout_absent_data",
                      "wizard_seconds_per_run", "configured_requirements", "configured_met", "configured_not_met",
                      "changed_values", "changed_followed", "changed_not_followed", "contract_met",
                      "contract_not_met"]),
    "W_heldout.csv": ("Study 5: projects held out from the wizard's development", "subject",
                      ["configuration", "profile", "person_loader", "person_layout_absent_data",
                       "wizard_seconds_per_run", "configured_met", "configured_not_met", "changed_followed",
                       "changed_not_followed"]),
    "comparison_adapter_wizard.csv": ("Study 5: the profile through the adapter and through the wizard, "
                                      "field by field", "loader", ["field", "adapter", "wizard", "same"]),
}
RESULTS = [("profile.adapter.json", "profile through the adapter (Studies 3 and 4)"),
           ("certificate.adapter.json", "certificate through the adapter, with the requirements of Study 4"),
           ("profile.wizard.json", "profile through the training command (Study 5)"),
           ("certificate.wizard.json", "requirements of the configuration and of the contract, values followed, "
                                       "switches (Study 5)"),
           ("questions.wizard.json", "every question the wizard asked, and how it was answered"),
           ("console.wizard.txt", "everything the wizard printed"),
           ("created.wizard.txt", "what the wizard created in the project (nothing was deleted)")]


def rel(target: Path, base: Path) -> str:
    return os.path.relpath(target, base).replace(os.sep, "/")


def read_csv(path: Path) -> list[dict]:
    return list(csv.DictReader(open(path, newline=""))) if path.exists() else []


def read_json(path: Path):
    return json.loads(path.read_text()) if path.exists() else None


def release(data: Path) -> str:
    return (f"{data.name.split('_', 1)[-1]} (the release the studies were run with; records of this release "
            f"do not name it themselves)")


def short_source(src) -> str:
    if isinstance(src, str) and "treatment-identity/" in src:
        src = src.split("treatment-identity/")[-1]
    if isinstance(src, str) and src.startswith("studies/wizard/contracts/"):
        return "contract.yml (then at studies/wizard/contracts/)"
    return src


def verdicts(cert: dict, written_in: str | None = None) -> str:
    rows = []
    for g in cert.get("gates") or []:
        declared, observed, src = _declared_observed_source(g.get("evidence") or {})
        if written_in and isinstance(src, str) and src.startswith("not recorded"):
            src = f"written in {written_in}"
        rows.append([_mark(g["status"]), f"`{g['gate']}`", _cell(declared, 50), _cell(observed, 60),
                     _cell(short_source(src), 60)])
    return _table(["Status", "Check", "Declared", "Observed", "Source of the requirement"], rows)


def loader_page(key: str, data: Path, csvs: dict, runs: dict) -> Path:
    d = LOADERS / key
    res = d / "results"
    study, task, project, url, commit = mc.SUBJECTS.get(key, ("—", "", key, "", ""))
    md = [f"# {key}: {project}\n"]
    if url:
        md.append(f"{task} · Study {study} · [{url.split('github.com/')[1]}]({url}) at commit `{commit}`\n")
    md.append("Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the "
              "commands to run it again, and the results. The results are those of DDC "
              f"{data.name.split('_', 1)[-1]}, the release the article's studies were run with.\n")
    if key in NOT_IN_ARTICLE:
        md.append("**Not part of the article**: checked while DDC was developed.\n")

    # 1. what it must deliver
    md.append("## 1. What it must deliver\n")
    contract = d / "contract.yml"
    if contract.exists():
        md.append("**Its contract**, [contract.yml](contract.yml), written for the study (how to write one: "
                  "[docs/CONTRACTS.md](../../../docs/CONTRACTS.md)):\n")
        md.append("```yaml\n" + contract.read_text().strip() + "\n```\n")
    else:
        md.append("No contract was written for this loader: DDC described what it delivers (the profile, "
                  "with no verdict) and, through the wizard, judged the requirements its own configuration "
                  "states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).\n")
    wcert = read_json(res / "certificate.wizard.json")
    if wcert:
        conf = [g for g in wcert.get("gates", []) if g["gate"].startswith("requirement:")
                and "contract" not in str((g.get("evidence") or {}).get("source", ""))]
        if conf:
            md.append("**Requirements its own configuration states**, read by the wizard:\n")
            md.append(_table(["Requirement", "Value", "From"],
                             [[f"`{g['gate'].split(':', 1)[1]}`", _cell(g["evidence"].get("declared"), 40),
                               f"`{_cell(short_source(g['evidence'].get('source')), 80)}`"] for g in conf]))

    # 2. how DDC was connected, and the commands
    md.append("\n## 2. How DDC was connected, and the commands to run it again\n")
    ad = mc.adapter_of(key)
    if ad:
        md.append(f"Its adapter: [{ad[0]}](../../../{ad[0]}) (class `{ad[1]}`).\n")
    md += mc.commands_section(key, runs, d)
    steps = wizard_steps(key, d, runs, heading="####", call=False)
    if steps:
        md.append("\n### The wizard on this project, step by step\n")
        md += steps

    # 3. results
    md.append("\n## 3. Results\n")
    rows = []
    for name, what in RESULTS:
        f = res / name
        if not f.exists():
            continue
        reps = []
        if name.endswith(".json") and name != "questions.wizard.json":
            written = write_report(f, links={"this loader's page": d / "README.md"}, written_by=release(data))
            reps = [f"[{w.name}]({rel(w, d)})" for w in written]
        rows.append([f"[{name}](results/{name})", what, " · ".join(reps)])
    md.append(_table(["Result", "What it holds", "Readable report"], rows) if rows else "No result.\n")
    for rerun in sorted(res.glob("rerun_*")):
        version = rerun.name.split("_", 1)[1]
        rrows = []
        for folder, way in ((rerun, "adapter"), (rerun / "wizard", "wizard")):
            for stem, what in (("profile", "what the loader delivers (profile)"),
                               ("certificate", "the verdicts" + (" against the contract of the study" if way == "adapter"
                                                                 else ": configuration, contract, values changed"))):
                if (folder / f"{stem}.json").exists():
                    rrows.append([f"{way}: {what}", f"[{stem}.md]({rel(folder / (stem + '.md'), d)})",
                                  f"[{stem}.trace.md]({rel(folder / (stem + '.trace.md'), d)})"
                                  if (folder / f"{stem}.trace.md").exists() else "—",
                                  f"[{stem}.json]({rel(folder / (stem + '.json'), d)})"])
            if way == "wizard" and (folder / "console.txt").exists() and not (folder / "profile.json").exists():
                rrows.append(["wizard: the run stopped", "—", "—", f"[console.txt]({rel(folder / 'console.txt', d)})"])
        if rrows:
            md.append(f"\n**Run again with DDC {version}, step by step.** The commands of section 2 were run again "
                      f"with DDC {version}, which writes what it did, step by step, next to every report "
                      f"(`.trace.md`; thumbnails left out); the wizard ran in a copy of the project, with the answers "
                      f"of the study (`studies/wizard/rerun_in_copies.py`; the copy's paths are written `/path/to/`). The results of the study above were written by release 1.14.0, before "
                      f"step-by-step records existed.\n")
            md.append(_table(["", "Report", "Step by step", "Record"], rrows))
    adapter_profile = (res / "profile.adapter.json").exists()
    prof = read_json(res / "profile.adapter.json") or read_json(res / "profile.wizard.json")
    if prof:
        md.append(f"\n**What it delivers** (profile through the {'adapter' if adapter_profile else 'wizard'}):\n")
        md.append(_table(["", ""], [
            ["frame window", _cell((prof.get("window") or {}).get("note"), 120)],
            ["input", _cell((prof.get("input_source") or {}).get("note"), 120)],
            ["content", _cell(f"{(prof.get('content') or {}).get('behaviour') or 'not measurable'}: "
                              f"{(prof.get('content') or {}).get('note', '')}", 160)],
            ["operations", _cell((prof.get("operators") or {}).get("note"), 120)]]))
    acert = read_json(res / "certificate.adapter.json")
    if acert:
        md.append(f"\n**Study 4, through its adapter: {_mark(acert.get('status', '?'))}**\n")
        md.append(verdicts(acert, "studies/old_film/audit_old_film.py"))
    if wcert:
        md.append(f"\n**Study 5, through its training command: {_mark(wcert.get('status', '?'))}**\n")
        md.append(verdicts(wcert))

    # 4. rows of the study tables
    first = True
    for csv_name, (title, col, cols) in CSV_VIEWS.items():
        mine = [r for r in csvs.get(csv_name, []) if r.get(col) == key]
        if not mine:
            continue
        if first:
            md.append("\n## 4. Its rows in the tables of the studies\n")
            first = False
        md.append(f"\n**{title}**, from [{csv_name}]({rel(data / csv_name, d)}):\n")
        md.append(_table(cols, [[_cell(r.get(c), 160) for c in cols] for r in mine]))
    (d / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return d / "README.md"


# ---------------------------------------------------------------- the wizard, step by step
#: What each question of the wizard asks (its key, before any ":<folder>").
QUESTION_TEXT = {
    "set": "Configuration values to set before the run (key path: value), such as the data folders",
    "set_in": "The same, in a named configuration file",
    "setup": "Python lines to run before the training command (such as a folder of extra packages)",
    "files": "Files to write in the project before the run",
    "data_roots": "Which folders hold the training data, and which stream does each hold "
                  "(\"gt\" the target, \"lq\" a stored input)?",
    "layout": "This data folder does not exist here: what is its layout (clips, frames per clip, "
              "extension), or how many images does it hold?",
    "list": "This list of files does not exist here: how many images does it list, and which stream?",
    "target_key": "Which entry of a dataset item is the target?",
    "input_key": "Which entry of a dataset item is the model input?",
    "lq_scale": "How many times smaller is the stored input than the target?",
    "min_frame_size": "The smallest picture side the loader accepts (the patch it crops), in target pixels",
    "set_lmdb": "The data are read from LMDB: which configuration values should change to read folders?",
    "observe": "Which functions should be observed (module:function)?",
}
HOW = {"given up front": "written by the person before the run",
       "proposal accepted": "**Enter**: the person accepted what the wizard proposed",
       "given by a person": "**typed by the person**",
       "needs a person": "not answered: the run stopped here",
       "without asking": "not asked: the wizard was sure and used what it detected",
       "found": "not asked: found by the wizard and written to the answers file"}


def _study_paths() -> tuple[str, str]:
    """The study machine's project folder and conda envs folder, as recorded runs wrote them.

    They come from studies/wizard/paths.local.env (not in git; see
    paths.example.env). Without it no path is shortened.
    """
    f = Path(__file__).resolve().parent / "wizard" / "paths.local.env"
    found = {}
    if f.exists():
        for line in f.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                found[k.strip()] = v.strip().strip('"')
    root = found.get("Z_ALIAS") or found.get("Z") or "\0no study root"
    envs = found.get("C") or "\0no conda envs"
    return root.rstrip("/") + "/", envs.rstrip("/") + "/"


STUDY_ROOT, STUDY_ENVS = _study_paths()


def short_path(text: str) -> str:
    """Paths of the study machine, as a reader would write them."""
    import re
    text = text.replace(STUDY_ROOT + "github/treatment-identity/", "")
    text = re.sub(re.escape(STUDY_ROOT) + r"(ddc_wizard_projects/|ddc_wizard_envs/)?", "/path/to/", text)
    for clone, name in sorted(mc.CLONE.items(), key=lambda kv: -len(kv[0])):
        text = text.replace(f"/path/to/{clone}/", f"/path/to/{name}/")
    # files of this repository, where they are now
    text = re.sub(r"studies/wizard/([\w.-]+)\.created\.txt", r"studies/loaders/\1/results/created.wizard.txt", text)
    text = re.sub(r"studies/wizard/contracts/([\w.-]+)\.yml", r"studies/loaders/\1/contract.yml", text)
    return text.replace(STUDY_ENVS, "<conda envs>/")


def _answer_cell(key: str, answers: dict, how: str) -> str:
    if how == "proposal accepted" or answers.get(key) == "detected":
        return "its proposal"
    if key not in answers:
        return "—"
    return "`" + _cell(short_path(json.dumps(answers[key], ensure_ascii=False)), 140).replace("|", "\\|") + "`"


def wizard_call(key: str, r: dict) -> str:
    """The wizard's command line for one project, with its contract when the study wrote one."""
    contract = f"studies/loaders/{key}/contract.yml" if (LOADERS / key / "contract.yml").exists() else None
    return mc.wizard_command(key, r, contract)


def wizard_steps(key: str, base: Path, runs: dict, heading: str = "###", call: bool = True) -> list[str]:
    """The wizard on one project: the call, every question and its answer, what it printed and wrote."""
    d = LOADERS / key
    res = d / "results"
    log = read_json(res / "questions.wizard.json")
    if log is None:
        return []
    answers = read_json(d / "answers.wizard.json") or {}
    link = lambda f: rel(f, base)                                       # noqa: E731
    md = []
    r = runs.get(key)
    if r and call:
        k = (f" --contract /path/to/treatment-identity/studies/loaders/{key}/contract.yml"
             if (d / "contract.yml").exists() else "")
        md.append(f"{heading} The call\n")
        md.append("```bash\n" + wizard_call(key, r) + "\n```\n")
    # the questions, in the order they came
    rows, n = [], 0
    for h in log:
        for k in h.get("given up front", []):
            rows.append(["—", QUESTION_TEXT.get(k.split(":")[0], k), f"`{k}`", _answer_cell(k, answers, "given up front"),
                         HOW["given up front"]])
        if "question" in h:
            n += 1
            k = h["question"]
            folder = f" ({short_path(k.split(':', 1)[1])})" if ":" in k else ""
            rows.append([str(n), QUESTION_TEXT.get(k.split(":")[0], h.get("text", k)) + folder,
                         f"`{k.split(':')[0]}`", _answer_cell(k, answers, h["answered"]),
                         HOW.get(h["answered"], h["answered"])])
        for k in h.get("used_without_asking", []):
            folder = f" ({short_path(k.split(':', 1)[1])})" if ":" in k else ""
            rows.append(["—", QUESTION_TEXT.get(k.split(":")[0], k) + folder, f"`{k.split(':')[0]}`",
                         _answer_cell(k, answers, "without asking"), HOW["without asking"]])
    shown = {k for h in log for k in h.get("given up front", []) + h.get("used_without_asking", [])} \
        | {h["question"] for h in log if "question" in h}
    for k, v in answers.items():
        if k not in shown:
            folder = f" ({short_path(k.split(':', 1)[1])})" if ":" in k else ""
            rows.append(["—", QUESTION_TEXT.get(k.split(":")[0], k) + folder, f"`{k.split(':')[0]}`",
                         _answer_cell(k, answers, "found"), HOW["found"]])
    md.append(f"{heading} What had to be answered\n")
    asked = [h for h in log if "question" in h]
    typed = sum(h["answered"] == "given by a person" for h in asked)
    accepted = sum(h["answered"] == "proposal accepted" for h in asked)
    md.append(f"The wizard asked {len(asked)} question(s): {typed} answered by the person typing, {accepted} by "
              f"pressing Enter to accept its proposal. The table also lists what was written before the run and "
              f"what the wizard found without asking. All the answers are kept in "
              f"[answers.wizard.json]({link(d / 'answers.wizard.json')})"
              + (f"; the person's own answers in [person.wizard.json]({link(d / 'person.wizard.json')})"
                 if (d / "person.wizard.json").exists() else "") + ".\n")
    md.append(_table(["#", "The wizard asks", "Key", "Answer", "How it was answered"], rows) if rows
              else "No question.\n")
    end = log[-1] if log else {}
    if end.get("result") == "error":
        md.append("\n**The run stopped with an error**:\n\n```\n" + short_path("\n".join(end.get("tail", []))) + "\n```\n")
    # what it printed
    console = res / "console.wizard.txt"
    if console.exists():
        err = console.read_text(errors="replace").split("\n--- stderr ---\n", 1)[-1]
        lines = err.splitlines()
        # DDC's own lines start where it lists what the run created; before them the project logs its start
        start = next((i for i, l in enumerate(lines) if l.startswith("created by this run")), None)
        keep = [short_path(l) for l in (lines[start:] if start is not None else lines[-25:])
                if l.strip() and "Warning" not in l and "warnings.warn" not in l and not l.startswith("  warnings")]
        if keep:
            md.append(f"\n{heading} What it printed at the end\n")
            md.append(("What DDC printed after the project's own start-up messages" if start is not None
                       else "The last lines of the run") +
                      f" (Python warnings left out; the whole output, with the profile, is in "
                      f"[console.wizard.txt]({link(console)})):\n")
            md.append("```\n" + "\n".join(keep[:60]) + ("\n..." if len(keep) > 60 else "") + "\n```\n")
    # what it wrote
    files = [(f, w) for f, w in (
        ("profile.wizard.md", "what the loader delivers (readable)"),
        ("certificate.wizard.md", "the verdicts: configuration, contract, values changed, switches (readable)"),
        ("certificate.wizard.checks.csv", "one row per verdict"),
        ("questions.wizard.json", "every question and how it was answered"),
        ("console.wizard.txt", "everything the run printed"),
        ("created.wizard.txt", "what the run created in the project (stand-in data, copies); nothing was deleted"))
        if (res / f).exists()]
    if files:
        md.append(f"\n{heading} What it wrote\n")
        cert = read_json(res / "certificate.wizard.json")
        if cert:
            counts = {}
            for g in cert.get("gates", []):
                counts[g["status"]] = counts.get(g["status"], 0) + 1
            md.append(f"Certificate: {_mark(cert.get('status', '?'))} ("
                      + ", ".join(f"{v} {k}" for k, v in sorted(counts.items())) + ")"
                      + (f"; {end['seconds_per_run']} s per run of the wizard" if end.get("seconds_per_run") else "")
                      + ".\n")
        md.append(_table(["File", "What it holds"], [[f"[{f}]({link(res / f)})", w] for f, w in files]))
    return md


def wizard_page(keys: list[str], runs: dict) -> Path:
    """studies/wizard/README.md: the wizard on every project, one after the other."""
    out = HERE / "wizard" / "README.md"
    done = [k for k in keys if (LOADERS / k / "results" / "questions.wizard.json").exists()]
    held = set()
    if (HERE / "wizard" / "run_heldout.sh").exists():
        import re
        held = set(re.findall(r"^\s*(?:\S+=\S+\s+)*t (\S+) ", (HERE / "wizard" / "run_heldout.sh").read_text(), re.M))
    md = ["# The wizard on every project of the article\n",
          "For each project: the call, what the wizard asked and how it was answered, what it printed at the end, "
          "and the files it wrote. These are the runs of Study 5, with DDC 1.14.0: the twenty-one loaders used while "
          "the wizard was developed, then the eight held out from its development. Each project's folder, "
          "`studies/loaders/<loader>/`, holds the same and the rest of its results. Written by "
          "`studies/make_reports.py`.\n",
          "## How the questions are answered\n",
          "Run in a terminal, the wizard asks each question with its proposal in brackets. **Enter** accepts the "
          "proposal; otherwise type the answer (a number, a word, or JSON). Every answer is saved in the "
          "`--answers` file, so the next run asks nothing:\n",
          "```\nWhich folders hold the training data, and which stream does each hold (\"gt\" for the target, "
          "\"lq\" for a stored input)? Found in the configuration: [...] [{\"/path/to/data/train/target\": \"gt\", "
          "\"/path/to/data/train/input\": \"lq\"}]: ⏎\n```\n",
          "With no terminal (a script, a CI job) it stops at the first question it cannot answer alone and prints "
          "it, with its proposal; add the answer to the `--answers` file under its key and run again:\n",
          "```\nQUESTION [min_frame_size]: The smallest picture side the loader accepts (the patch it crops), in "
          "target pixels\n  add it to ddc_mprnet.json and run again\n```\n",
          "That is how Study 5 ran them: `studies/wizard/trial.py` accepted every proposal and gave the person's "
          "answers (`person.wizard.json`) only when the wizard asked. Paths of the study machine are written "
          "`/path/to/...`, and files of this repository at their present place.\n",
          "Every call, ready to copy, with and without a contract, and through an adapter as well: "
          "[../COMMANDS.md](../COMMANDS.md), which also says what each part of a call means.\n",
          "## The projects\n"]
    rows = []
    for k in done:
        log = read_json(LOADERS / k / "results" / "questions.wizard.json") or []
        asked = [h for h in log if "question" in h]
        typed = sum(h["answered"] == "given by a person" for h in asked)
        layout = sum(h["answered"] == "given by a person" and h["question"].startswith(("layout:", "list:"))
                     for h in asked)
        accepted = sum(h["answered"] == "proposal accepted" for h in asked)
        up = sum(len(h.get("given up front", [])) for h in log)
        cert = read_json(LOADERS / k / "results" / "certificate.wizard.json")
        status = _mark(cert["status"]) if cert else ("stopped: error" if log and log[-1].get("result") == "error"
                                                     else "no profile")
        group = "not in the article" if k in NOT_IN_ARTICLE else "held out" if k in held else "development"
        rows.append([f"[{k}](#{k})", group, str(up), str(len(asked)), str(accepted), str(typed - layout),
                     str(layout), status])
    md.append("Questions answered with Enter accepted the wizard's proposal; the others the person typed, about "
              "the loader or about the layout of data absent from the study machine (the two counts of the "
              "article's Study 5 tables, `data_1.14.0/W_wizard.csv` and `W_heldout.csv`).\n")
    md.append(_table(["Project", "Set", "Written before the run", "Questions", "Enter", "Typed: loader",
                      "Typed: absent data", "Certificate"], rows))
    for k in done:
        study, task, project, url, commit = mc.SUBJECTS.get(k, ("—", "", k, "", ""))
        md.append(f"\n## {k}\n")
        md.append(f"{project}" + (f" · {task}" if task else "") + (f" · [{url.split('github.com/')[1]}]({url}) at `{commit}`" if url else "")
                  + f" · its folder: [loaders/{k}/]({rel(LOADERS / k / 'README.md', out.parent)})\n")
        md += wizard_steps(k, out.parent, runs, heading="###")
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    return out


def loaders_index(keys: list[str]) -> Path:
    md = ["# One folder per architecture\n",
          "Each folder holds everything about one loader of the article's studies:\n",
          "```\n<loader>/\n"
          "  README.md             its page: what it must deliver, how DDC was connected, the commands, the results\n"
          "  contract.yml          what it must deliver (when a contract was written)\n"
          "  answers.wizard.json   the answers the wizard used\n"
          "  results/              what DDC wrote: profiles and certificates (JSON), with their reports (.md, .checks.csv)\n"
          "```\n",
          "How to write a contract: [docs/CONTRACTS.md](../../docs/CONTRACTS.md).\n",
          "| Loader | Project | Study | Task | Contract | Study 4 | Study 5 |", "|---|---|---|---|---|---|---|"]
    for key in keys:
        study, task, project, url, commit = mc.SUBJECTS.get(key, ("—", "", key, "", ""))
        a = read_json(LOADERS / key / "results" / "certificate.adapter.json")
        w = read_json(LOADERS / key / "results" / "certificate.wizard.json")
        has = (LOADERS / key / "contract.yml").exists()
        md.append(f"| [{key}]({key}/README.md) | {project} | {study} | {task} | "
                  f"{f'[✅]({key}/contract.yml)' if has else '—'} | "
                  f"{_mark(a['status']) if a else '—'} | {_mark(w['status']) if w else '—'} |")
    (LOADERS / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return LOADERS / "README.md"


def studies_index(data: Path, keys: list[str]) -> Path:
    m = read_json(data / "M_summary.json") or {}
    matrix = read_csv(data / "M_seeded_defects_matrix.csv")
    md = [f"# Results of the studies ({data.name})\n",
          "The tables of every study of the article, with links to the CSV files the article's tables come "
          "from. The results of each loader are in its own folder: "
          f"[studies/loaders/]({rel(LOADERS / 'README.md', data)}). Written by `studies/make_reports.py`; "
          "nothing is recomputed.\n",
          "## Studies 1 and 2: does DDC detect introduced defects, without false alarms?\n",
          "A reference loader written for the purpose, eleven variants with one introduced defect each, and two "
          "conforming controls. This is the controlled validation of DDC itself.\n"]
    if m:
        md.append(_table(["", ""], [
            ["defects introduced", m.get("targeted_defects")], ["detected by their own check", m.get("targeted_detected")],
            ["checks that failed without cause", m.get("collateral_failures")],
            ["runs of the defect-free loader", m.get("false_alarm_runs")], ["false alarms", m.get("false_alarms")],
            ["median time of a full run (s)", m.get("one_pass_median_seconds")]]))
    if matrix:
        rows = [[r["defect"], r["defect_description"], f"`{r['targeted_gate']}`", _mark(r["status"]),
                 "✅ yes" if r.get("detected") == "1" else "❌ no"] for r in matrix if r.get("is_target") == "1"]
        md.append("\nEach defect and the check it targets. Here a FAIL is the right answer: the check saw the "
                  "defect.\n\n" + _table(["Defect", "What it does", "Check", "Status of the check", "Detected?"], rows))
    md.append("\nFiles: " + " · ".join(f"[{n}]({n})" for n in ("M_summary.json", "M_seeded_defects_matrix.csv",
                                                                "M_collateral.csv", "M_false_alarms.csv",
                                                                "M2_multi_defect.csv", "M_gate_cost.csv",
                                                                "M_pass_cost.csv") if (data / n).exists()) + "\n")
    md.append("\n## Studies 3, 4 and 5: every loader\n\nEach links to its folder: its contract, its results "
              "and their reports, and the commands to run it again.\n")
    effort = {r["subject"]: r for r in read_csv(data / "P_effort.csv")}
    wizard = {r["subject"]: r for r in read_csv(data / "W_wizard.csv") + read_csv(data / "W_heldout.csv")}
    rows = []
    for key in keys:
        e, w = effort.get(key, {}), wizard.get(key, {})
        a = read_json(LOADERS / key / "results" / "certificate.adapter.json")
        rows.append([f"[{key}]({rel(LOADERS / key / 'README.md', data)})", e.get("adapter_loc", ""),
                     _mark(a["status"]) if a else "", w.get("profile", ""), w.get("configured_met", ""),
                     w.get("configured_not_met", "")])
    md.append(_table(["Loader", "Adapter lines", "Study 4", "Wizard profile", "Configured requirements met",
                      "Not met"], rows))
    md.append("\nFiles: " + " · ".join(f"[{n}]({n})" for n in ("P_effort.csv", "P_portability_matrix.csv",
                                                                "P_settings_sweep.csv", "W_wizard.csv",
                                                                "W_heldout.csv", "comparison_adapter_wizard.csv")
                                        if (data / n).exists()) + "\n")
    if (data / "comparison").exists():
        md.append("\n## Study 6: other tools on five defects\n\nFiles: " + " · ".join(
            f"[{f.name}]({rel(f, data)})" for f in sorted((data / "comparison").glob("C_*"))) + "\n")
    (data / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return data / "README.md"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", type=Path, default=HERE / "data_1.14.0")
    args = ap.parse_args()
    csvs = {name: read_csv(args.data / name) for name in CSV_VIEWS}
    runs = mc.trials()
    keys = [k for k in mc.SUBJECTS if (LOADERS / k).is_dir()]
    extra = sorted(p.name for p in LOADERS.iterdir() if p.is_dir() and p.name not in keys)
    for key in keys + extra:
        loader_page(key, args.data, csvs, runs)
    loaders_index(keys)
    studies_index(args.data, keys)
    wizard_page(keys + extra, runs)
    print(f"wrote the pages of {len(keys) + len(extra)} loaders, studies/loaders/README.md, "
          f"studies/wizard/README.md and {args.data}/README.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

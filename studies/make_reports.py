#!/usr/bin/env python3
"""Readable reports of the studies' results, in Markdown, next to the JSON and CSV they come from.

    python studies/make_reports.py --data studies/data_1.14.0

Writes, for every loader in <data>/loaders/<loader>/:
  * a report next to each JSON (profile.adapter.md, profile.wizard.md,
    certificate.wizard.md and certificate.wizard.checks.csv);
  * README.md, the loader's page: links to every file of the loader and the
    rows of each study CSV that concern it, with links to those CSVs;
and <data>/README.md, the index of all studies, and a report next to each
certificate of Study 4 (old_film/certificates/released/*.json).
Nothing is recomputed: every value comes from the JSON and CSV files.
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

from treatment_identity.report import _cell, _mark, _table, write_report  # noqa: E402

NOT_IN_ARTICLE = {"dart"}

# Columns of each study CSV that a reader of one loader needs.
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
    "loaders/comparison.csv": ("Study 5: the profile through the adapter and through the wizard, field by field",
                               "loader", ["field", "adapter", "wizard", "same"]),
}
FILES = [("profile.adapter.json", "profile through the adapter (Studies 3 and 4)"),
         ("profile.wizard.json", "profile through the training command (Study 5)"),
         ("certificate.wizard.json", "requirements of the configuration and contract, values followed, switches (Study 5)"),
         ("answers.wizard.json", "answers the wizard used"),
         ("questions.wizard.json", "every question the wizard asked, and how it was answered")]


def release(data: Path) -> str:
    """The release a data folder was written with, from its name (data_<release>)."""
    return (f"{data.name.split('_', 1)[-1]} (the release the studies were run with, from the name of the data "
            f"folder; records of this release do not name it themselves)")


def rel(target: Path, base: Path) -> str:
    return os.path.relpath(target, base).replace(os.sep, "/")


def read_csv(path: Path) -> list[dict]:
    return list(csv.DictReader(open(path, newline=""))) if path.exists() else []


def loader_page(data: Path, key: str, csvs: dict[str, list[dict]]) -> Path:
    d = data / "loaders" / key
    md = [f"# {key}: results of the studies\n",
          f"Results of DDC on this loader, as stored in `{data.name}`. Each JSON has a readable report next to it; "
          "the tables below are the rows of the study CSV files that concern this loader.\n",
          "## Files\n"]
    rows = []
    for name, what in FILES:
        f = d / name
        if not f.exists():
            continue
        reps = []
        if name.endswith(".json") and not name.startswith(("answers", "questions")):
            written = write_report(f, links={"this loader's page": d / "README.md"}, written_by=release(data))
            reps = [f"[{w.name}]({w.name})" for w in written]
        rows.append([f"[{name}]({name})", what, " · ".join(reps)])
    md.append(_table(["JSON", "What it holds", "Readable report"], rows))
    cert = d / "certificate.wizard.json"
    if cert.exists():
        doc = json.loads(cert.read_text())
        md.append(f"\n**Requirements read from the configuration and the contract (Study 5):** {_mark(doc.get('status', '?'))} — "
                  + ", ".join(f"`{g['gate']}` {g['status']}" for g in doc.get("gates", [])) + "\n")
    for csv_name, (title, col, cols) in CSV_VIEWS.items():
        mine = [r for r in csvs.get(csv_name, []) if r.get(col) == key]
        if not mine:
            continue
        md.append(f"\n## {title}\n\nFrom [{csv_name}]({rel(data / csv_name, d)}), {len(mine)} row(s).\n")
        md.append(_table(cols, [[_cell(r.get(c), 160) for c in cols] for r in mine]))
    (d / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return d / "README.md"


def index(data: Path, pages: list[Path], certs: list[Path]) -> Path:
    m = json.loads((data / "M_summary.json").read_text()) if (data / "M_summary.json").exists() else {}
    matrix = read_csv(data / "M_seeded_defects_matrix.csv")
    md = [f"# Results of the studies ({data.name})\n",
          "Every result of the article's studies, with a readable report next to each JSON file and links to the "
          "CSV files the article's tables come from. Written by `studies/make_reports.py`; nothing is recomputed.\n",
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
                 "✅ yes" if r.get("detected") == "1" else "❌ no"]
                for r in matrix if r.get("is_target") == "1"]
        md.append("\nEach defect and the check it targets. Here a FAIL is the right answer: the check saw the "
                  "defect.\n\n" + _table(["Defect", "What it does", "Check", "Status of the check", "Detected?"], rows))
    md.append("\nFiles: " + " · ".join(f"[{n}]({n})" for n in ("M_summary.json", "M_seeded_defects_matrix.csv",
                                                                "M_collateral.csv", "M_false_alarms.csv",
                                                                "M2_multi_defect.csv", "M_gate_cost.csv",
                                                                "M_pass_cost.csv") if (data / n).exists()) + "\n")
    md.append("\n## Studies 3, 4 and 5: every loader\n\nOne page per loader, with its JSON files, their reports and its rows "
              "of every study CSV.\n")
    effort = {r["subject"]: r for r in read_csv(data / "P_effort.csv")}
    wizard = {r["subject"]: r for r in read_csv(data / "W_wizard.csv") + read_csv(data / "W_heldout.csv")}
    rows = []
    for p in pages:
        key = p.parent.name
        e, w = effort.get(key, {}), wizard.get(key, {})
        rows.append([f"[{key}]({rel(p, data)})", e.get("adapter_loc", ""), w.get("profile", ""),
                     w.get("configured_met", ""), w.get("configured_not_met", "")])
    md.append(_table(["Loader", "Adapter lines", "Wizard profile", "Configured requirements met", "Not met"], rows))
    md.append("\nFiles: " + " · ".join(f"[{n}]({n})" for n in ("P_effort.csv", "P_portability_matrix.csv",
                                                                "P_settings_sweep.csv", "W_wizard.csv",
                                                                "W_heldout.csv", "loaders/comparison.csv") if (data / n).exists()) + "\n")
    if certs:
        md.append("\n## Study 4: certificates of the old-film restoration systems\n")
        rows = []
        for c in certs:
            doc = json.loads(c.read_text())
            rows.append([f"[{c.stem}]({rel(c.with_suffix('.md'), data)})", _mark(doc.get("status", "?")),
                         ", ".join(f"`{x}`" for x in doc.get("failed_gates", [])),
                         f"[JSON]({rel(c, data)}) · [CSV]({rel(c.with_suffix('.checks.csv'), data)})"])
        md.append(_table(["System", "Overall", "Failed checks", "Files"], rows))
    if (data / "comparison").exists():
        md.append("\n## Study 6: other tools on five defects\n\nFiles: " + " · ".join(
            f"[{f.name}]({rel(f, data)})" for f in sorted((data / "comparison").glob("C_*"))) + "\n")
    (data / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return data / "README.md"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", type=Path, default=HERE / "data_1.14.0")
    ap.add_argument("--certificates", type=Path, default=HERE / "old_film" / "certificates" / "released")
    args = ap.parse_args()
    csvs = {name: read_csv(args.data / name) for name in CSV_VIEWS}
    # DART was checked during development and is not part of the article
    pages = [loader_page(args.data, d.name, csvs) for d in sorted((args.data / "loaders").iterdir())
             if d.is_dir() and d.name not in NOT_IN_ARTICLE]
    certs = sorted(c for c in args.certificates.glob("*.json") if c.stem not in NOT_IN_ARTICLE) \
        if args.certificates.exists() else []
    for c in certs:
        write_report(c, written_by=release(args.data))
    out = index(args.data, pages, certs)
    print(f"wrote {out} and the pages of {len(pages)} loaders; reports of {len(certs)} Study 4 certificates")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

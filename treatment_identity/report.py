"""A readable report, in Markdown, of what DDC wrote.

DDC writes its results as JSON: a profile (what the loader delivered) and, when
requirements are declared, a certificate (the profile plus a status for each
requirement, with its evidence). Next to each of those files this module
writes a Markdown report that a person can read, with links back to the JSON,
and, for a certificate, a CSV with one row per check:

    certificate.json          the record (validated against the schema)
    certificate.md            the report: verdicts, evidence, profile
    certificate.checks.csv    one row per check: status, declared, observed, source

``Certificate.write`` and the wizard write the report themselves. For files
written earlier, or by other tools:

    python -m treatment_identity.report certificate.json [profile.json ...]

Nothing is recomputed: the report shows what the JSON contains.
"""
from __future__ import annotations

import argparse
import contextlib
import csv
import io
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

from ._version import __version__

STATUS_MARK = {"PASS": "✅ PASS", "FAIL": "❌ FAIL", "UNDECL": "⚠️ UNDECL", "N/A": "➖ N/A", "SKIP": "⏭️ SKIP",
               "UNDECLARED": "⚠️ UNDECLARED", "INCONCLUSIVE": "➖ INCONCLUSIVE", "PARTIAL": "⏭️ PARTIAL"}
STATUS_TEXT = {
    "PASS": "the delivery met the declared requirement",
    "FAIL": "the delivery contradicts the declared requirement",
    "UNDECL": "no requirement was declared: the observation is reported without a verdict",
    "N/A": "the contract states that this check does not apply to this loader",
    "SKIP": "a requirement was declared, but DDC could not obtain the observation it needs",
}
OVERALL_TEXT = {
    "PASS": "every declared requirement was met",
    "FAIL": "at least one declared requirement was contradicted by the delivery",
    "UNDECLARED": "nothing was contradicted, but at least one check had no requirement to compare with",
    "INCONCLUSIVE": "no check passed",
    "PARTIAL": "some checks passed and others could not be observed",
}

#: How each check reaches its verdict: what DDC ran, what it read, and the rule.
#: Shown in the report next to every verdict, so that the chain from the
#: requirement to the status can be followed and checked by hand.
RULES = {
    "requirement:frames": "Frame-window fixture (a clip whose frame i has every pixel at value i), 8 draws: "
                          "the number of frames in each delivered item must equal the declared number.",
    "requirement:window": "Frame-window fixture, 8 draws, every delivered frame decoded back to its index: "
                          "'moves' if more than one distinct window appears, 'fixed' if one. N/A for single images.",
    "requirement:patch": "The size delivered from the 512 x 512 stream fixture and from the five content fixtures "
                         "(16:9, 4:3, 1:1, 3:4, 9:16) must all equal the declared size.",
    "requirement:short_side": "The shorter delivered side, for the stream fixture and the five content fixtures, "
                              "must equal the declared value.",
    "requirement:scale": "Height of the delivered ground truth divided by the height of the delivered input "
                         "must equal the declared scale.",
    "requirement:input": "Stored-input fixture (checkerboard input, flat grey ground truth), 8 draws: 'stored' if "
                         "the checkerboard comes back in all 8 (score >= 0.8), 'made' if in none.",
    "requirement:rotation": "Content fixtures: how many arrive turned. 'none' requires none, 'present' at least one, "
                            "'allowed' accepts either.",
    "requirement:content": "Content fixtures with a known period on each axis: measured period / drawn period on each "
                           "axis; both 1 = crop, equal = rescale, different = reshape (tolerance 0.06).",
    "requirement:value_range": "Stream fixture: the smallest and largest delivered values of every stream must lie "
                               "within the declared bounds.",
    "requirement:channels": "Stream fixture: the number of channels of the delivered ground truth (or input) must "
                            "equal the declared number.",
    "requirement:operator_order": "12 draws while every call is recorded: 'fixed' if each function made its calls in "
                                  "the same order in every draw, 'random' otherwise.",
    "requirement:operations": "12 draws while every call is recorded: calls of each named function per delivered "
                              "frame must equal the declared number.",
    "follows:": "The configured value was changed as the project reads it (no file is modified), the loader run "
                "again and the delivery measured again: PASS if it follows the new value.",
    "precomputed_input": "Checkerboard input and flat grey ground truth; the generator that would build an input is "
                         "replaced by one that raises if called. PASS if the checkerboard is delivered and the "
                         "generator is never reached.",
    "temporal_window": "Frame-window fixture, 8 draws, every delivered frame decoded back to its index: each item "
                       "must hold the requested number of consecutive frames, and the window must move between draws.",
    "target_transforms": "The named transformation of the ground truth is recorded while items are drawn: calls per "
                         "delivered frame must equal the declared count.",
    "operator_trace": "12 draws while the named operations are recorded: the orders seen must agree with the declared "
                      "policy (a random policy needs at least two distinct orders).",
    "value_range": "Content-signature fixture (every crop holds pure 0 and 255 pixels): delivered values within the "
                   "declared bounds and, when required, the 0/255 anchors arriving at those bounds.",
    "channel_content": "Content-signature fixture (a different pattern in each channel): channel count as declared "
                       "and, when required, every pair of channels still different.",
    "content_scale": "Content fixtures with a known period on each axis at five proportions: crop, rescale or "
                     "reshape from the measured scale factors.",
    "separability": "Both conditions run on the same fixtures and seeds; arrays compared pairwise on a 0-255 scale: "
                    "a difference above 1e-6 counts as different.",
    "geometry": "Shape of the predictions against the shape of the references used for scoring: the aspect ratio "
                "must agree within 0.5 %.",
}


def _rule(gate: str) -> str:
    if gate in RULES:
        return RULES[gate]
    for key, text in RULES.items():
        if gate.startswith(key) or gate.split("[")[0] == key:
            return text
    return ""


_SELFTEST: dict | None = None


def selftest_result() -> dict:
    """Run DDC's self-test once per process, here, and keep what it printed.

    The self-test checks that the checks discriminate in this environment: a
    reference loader passes every delivery check, loaders with one introduced
    defect each fail exactly their own check, and separability and geometry
    tell equal from different. Its result goes into every report written in
    the process. Set DDC_REPORT_SELFTEST=0 to skip it.
    """
    global _SELFTEST
    if _SELFTEST is not None:
        return _SELFTEST
    if os.environ.get("DDC_REPORT_SELFTEST", "1") == "0":
        _SELFTEST = {"ran": False, "note": "skipped (DDC_REPORT_SELFTEST=0)"}
        return _SELFTEST
    try:
        try:
            import selftest
        except ImportError:
            root = Path(__file__).resolve().parents[1]
            if not (root / "selftest.py").exists():
                raise
            sys.path.insert(0, str(root))
            import selftest
        from . import trace
        buf, start = io.StringIO(), time.monotonic()
        with contextlib.redirect_stdout(buf), trace.paused():
            code = selftest.main()
        text = buf.getvalue()
        _SELFTEST = {"ran": True, "passed": code == 0, "output": text,
                     "ok": sum(1 for line in text.splitlines() if line.strip().startswith("OK")),
                     "bad": sum(1 for line in text.splitlines() if line.strip().startswith("BAD")),
                     "seconds": round(time.monotonic() - start, 1)}
    except Exception as exc:                                    # noqa: BLE001
        _SELFTEST = {"ran": False, "note": f"could not run: {type(exc).__name__}: {exc}"}
    return _SELFTEST


def _trust(doc: dict, selftest: bool, written_by: str | None = None) -> str:
    from .certificate import ddc_version
    recorded = ((doc.get("environment") or {}).get("packages") or {}).get("treatment-identity")
    out = ["## Can these checks be trusted?\n",
           "How DDC itself is validated, and what was run with this report.\n",
           f"- **DDC that wrote the record:** {recorded or written_by or 'not recorded (records written before version 1.15 do not name it)'}",
           f"- **DDC that wrote this report:** {ddc_version()}"]
    if doc.get("schema"):
        out.append(f"- **Record format:** validated against the JSON schema `{doc['schema']}` when it was written.")
    if selftest:
        st = selftest_result()
        if st.get("ran"):
            out.append(f"- **Self-test, run in this environment when this report was written:** "
                       f"{'✅ PASSED' if st['passed'] else '❌ FAILED'} ({st['ok']} expected outcomes, {st['bad']} wrong, "
                       f"{st['seconds']} s). A reference loader passes every delivery check, six loaders with one "
                       f"introduced defect each fail exactly their own check, and separability and geometry tell "
                       f"equal from different. Run it again with `treatment-identity-selftest`.")
        else:
            out.append(f"- **Self-test:** {st.get('note')}")
    out += ["- **Controlled validation (Studies 1 and 2 of the article):** eleven introduced defects, each detected "
            "by its own check and by no other; no false alarm in 140 runs of the defect-free loader; 34 pairs of "
            "defects, both detected in all 170 runs. Data: `studies/data_1.14.0/M_summary.json` in "
            "https://github.com/uselessai/treatment-identity.",
            "- **On your own loader:** change one line of a copy of it so that it breaks one property, and check that "
            "the matching check fails and no other (`examples/03_mutants.py`).",
            "- **By hand:** below, every verdict opens to show the requirement, its source, what DDC ran, "
            "what it observed and the rule it applied; the raw values are in the JSON.",
            "- **Step by step:** the `.trace.md` file listed under *Files* records everything DDC did in this run, "
            "in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC "
            "read, every change it made to the execution and every verdict."]
    if selftest and _SELFTEST and _SELFTEST.get("ran"):
        out.append(f"\n<details><summary>Self-test output</summary>\n\n```\n{_SELFTEST['output'].strip()}\n```\n\n</details>\n")
    return "\n".join(out) + "\n"


__all__ = ["markdown", "checks_csv", "write_report", "write_profile", "selftest_result", "RULES", "main"]


# ------------------------------------------------------------------ helpers
def _cell(v: Any, n: int = 140) -> str:
    """A value as it fits in one Markdown table cell."""
    if v is None or v == "":
        return ""
    s = v if isinstance(v, str) else json.dumps(v, default=str)
    s = s.replace("\n", " ").replace("|", "\\|")
    return s if len(s) <= n else s[: n - 1] + "…"


def _table(headers, rows) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


def _mark(status: str) -> str:
    return STATUS_MARK.get(status, status)


def _link(target: str | Path, base: Path, text: str | None = None) -> str:
    rel = os.path.relpath(Path(target), base)
    return f"[{text or Path(target).name}]({rel.replace(os.sep, '/')})"


NO_SOURCE = "not recorded: declared in the code that called the check"


def _declared_observed_source(ev: dict) -> tuple[Any, Any, Any]:
    """The three values a reader looks for, under the names each check uses."""
    declared = ev.get("declared", ev.get("declared_policy", ev.get("expected_per_frame")))
    observed = ev.get("observed", ev.get("orders_observed", ev.get("windows_observed")))
    streams = ev.get("streams")
    if isinstance(streams, dict) and streams and declared is None:
        declared, observed = {}, {}
        for name, s in streams.items():
            if not isinstance(s, dict):
                continue
            if "declared_channels" in s:
                declared[name] = {"channels": s["declared_channels"], "distinct": s.get("require_distinct_channels")}
                observed[name] = {"channels": sorted(set(s.get("observed_channels") or [])),
                                  "smallest difference between channels": s.get("minimum_pairwise_channel_mae")}
            else:
                declared[name] = {"range": s.get("declared"), "extrema required": s.get("require_extrema")}
                observed[name] = s.get("observed")
    if declared is None and "windows_observed" in ev:
        declared = "consecutive frames, in a window that moves between draws"
    source = ev.get("source", ev.get("expectation_origin"))
    if source is None and declared is not None:
        source = NO_SOURCE
    return declared, observed, source


# ------------------------------------------------------------------ CSV
def checks_csv(cert: dict) -> str:
    """One row per check of a certificate."""
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["check", "status", "declared", "observed", "source", "message"])
    for g in cert.get("gates") or []:
        d, o, s = _declared_observed_source(g.get("evidence") or {})
        w.writerow([g.get("gate"), g.get("status"),
                     "" if d is None else json.dumps(d, default=str) if not isinstance(d, str) else d,
                     "" if o is None else json.dumps(o, default=str) if not isinstance(o, str) else o,
                     "" if s is None else s, g.get("message", "")])
    return buf.getvalue()


# ------------------------------------------------------------------ profile
def _profile_md(p: dict) -> str:
    out = []
    rows = []
    for name, label in (("lq", "input (`lq`)"), ("gt", "ground truth (`gt`)")):
        s = (p.get("streams") or {}).get(name)
        if not s:
            rows.append([label, "not delivered", "", "", "", ""])
            continue
        rows.append([label, " × ".join(map(str, s.get("shape", []))), s.get("frames", ""),
                     _cell(s.get("range")), s.get("channels", ""), s.get("identical_channels", "")])
    out.append("### Streams: what the model receives\n\n"
               + _table(["Stream", "One frame (H × W × C)", "Frames per item", "Value range", "Channels",
                         "Identical channels"], rows))

    w = p.get("window") or {}
    out.append("### Frame window\n\n" + (f"{w.get('note', 'not observed')}.\n" if w else "Not observed.\n"))

    i = p.get("input_source") or {}
    if i:
        out.append(f"### Input source: read from disk, or made by the loader?\n\n**{i.get('source', '')}**: "
                   f"{i.get('note', '')}.\n" + (f"\nScore of the stored checkerboard in each draw (1 = it came back): "
                                                 f"`{i['checkerboard_scores']}`\n" if i.get("checkerboard_scores") is not None else ""))

    c = p.get("content") or {}
    if c:
        txt = f"### Content scale: crop, rescale, reshape or turn?\n\n**{c.get('behaviour') or 'not measurable'}**: {c.get('note', '')}.\n"
        readings = (c.get("evidence") or {}).get("readings") or []
        sizes = c.get("sizes") or []
        if readings or sizes:
            rows = []
            for k in range(max(len(readings), len(sizes))):
                r = readings[k] if k < len(readings) else {}
                s = sizes[k] if k < len(sizes) else {}
                rows.append([_cell(s.get("stored")), _cell(s.get("delivered")), r.get("scale_x", ""),
                             r.get("scale_y", ""), r.get("anisotropy", ""), r.get("rotation_deg", "")])
            txt += ("\nOne row per fixture of known proportions. Scale = period of the pattern measured in the "
                    "delivery ÷ period drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.\n\n"
                    + _table(["Stored (H, W)", "Delivered (H, W)", "Scale across", "Scale down",
                              "Difference between axes", "Turned (°)"], rows))
        if c.get("per_item"):
            txt += f"\nItem by item: {c['per_item'].get('note', '')}.\n"
        out.append(txt)

    o = p.get("operators") or {}
    if o:
        txt = "### Operations\n\n" + (o.get("note", "") + (f" (recorded: {o['recorded']})" if o.get("recorded") else "") + ".\n")
        if o.get("order"):
            txt += f"\nOrder: **{o['order']}**.\n"
        if o.get("example"):
            txt += f"\nOrder seen: `{' → '.join(o['example'])}`\n"
        if o.get("changing"):
            txt += f"\nFunctions whose calls changed order between draws: `{_cell(o['changing'], 600)}`\n"
        ops = o.get("operations") or {}
        if ops:
            rows = [[f"`{k}`", v.get("per_frame"), v.get("draws")] for k, v in sorted(ops.items(), key=lambda kv: kv[0].lower())]
            txt += (f"\n<details><summary>{len(ops)} operations: how many times each ran per delivered frame</summary>\n\n"
                    + _table(["Function", "Calls per delivered frame", f"Draws in which it ran (of {o.get('draws', '?')})"], rows)
                    + "\n</details>\n")
        out.append(txt)

    sw = [s for s in p.get("switched_settings") or [] if "setting" in s]
    if sw:
        rows = []
        for s in sw:
            ch = s.get("changes") or {}
            what = "; ".join(f"{k}: {_cell(v.get('before'), 30)} → {_cell(v.get('after'), 30)}"
                             for k, v in ch.items() if k != "operations" and isinstance(v, dict))
            rows.append([f"`{s['setting']}`", f"{s.get('from')} → {s.get('to')}", s.get("effect", s.get("error", "")), _cell(what, 200)])
        notes = [s for s in p.get("switched_settings") or [] if "setting" not in s]
        out.append("### True/false settings switched (wizard)\n\n"
                   + ("".join(f"{_cell(n, 300)}\n\n" for n in notes))
                   + _table(["Setting", "Switched", "Effect", "What changed"], rows))
    if p.get("variations"):
        out.append("### Variations requested by the contract\n\n```json\n" + json.dumps(p["variations"], indent=2, default=str) + "\n```\n")
    if p.get("probe"):
        out.append("### How the profile was taken\n\n" + _table(["Setting", "Value"], [[k, _cell(v)] for k, v in p["probe"].items()]))
    return "\n".join(out)


# ------------------------------------------------------------------ page
def _again(doc: dict, fresh: bool, written_by: str | None = None) -> str:
    """How to run this again: the command and folder of the record, or of this process."""
    from .certificate import run_notes
    notes = doc.get("notes") or []
    cmd = next((n.split(": ", 1)[1] for n in notes if n.startswith("command: ")), None)
    where = next((n.split(": ", 1)[1] for n in notes if n.startswith("run from: ")), None)
    if cmd is None and fresh:
        mine = run_notes()
        if mine:
            cmd, where = mine[0].split(": ", 1)[1], mine[1].split(": ", 1)[1]
    out = ["## How to run this again\n"]
    if cmd:
        out.append(f"From the folder `{where}`:\n\n```bash\n{cmd}\n```\n")
    else:
        out.append("The record does not say which command wrote it (records written before version 1.17 do "
                   "not). The command line of DDC is described in "
                   "[docs/COMMAND_LINE.md](https://github.com/uselessai/treatment-identity/blob/main/docs/COMMAND_LINE.md).\n")
    recorded = ((doc.get("environment") or {}).get("packages") or {}).get("treatment-identity")
    version = __version__ if fresh else ((recorded or written_by or "").split() or [None])[0]
    pip = "pip install \"git+https://github.com/uselessai/treatment-identity.git@v{}\""
    if version and ".dev" not in version:
        out.append(f"With the same version of DDC: `{pip.format(version)}`.")
    else:
        out.append(f"The record does not name the version of DDC that wrote it; this report was written with "
                   f"{__version__}: `{pip.format(__version__.split('.dev')[0])}`.")
    out.append("Every command has `--help` with examples (`python -m treatment_identity --help`).\n")
    return "\n".join(out)


def markdown(doc: dict, json_path: Path, *, csv_path: Path | None = None,
             links: dict[str, Path] | None = None, title: str | None = None,
             selftest: bool = True, written_by: str | None = None, fresh: bool = False) -> str:
    """The report of one profile or certificate, with links relative to its folder."""
    base = Path(json_path).parent
    is_cert = "gates" in doc
    profile = doc.get("profile") if is_cert else doc
    name = title or (doc.get("pipeline") if is_cert else (doc.get("loader") or doc.get("subject"))) or Path(json_path).stem
    out = [f"# DDC report: {name}\n"]
    files = [_link(json_path, base, f"{Path(json_path).name} (the record)")]
    if csv_path:
        files.append(_link(csv_path, base, f"{Path(csv_path).name} (one row per check)"))
    for text, target in (links or {}).items():
        files.append(_link(target, base, text))
    out.append("**Files:** " + " · ".join(files) + "\n")
    meta = {k: doc.get(k) for k in ("expected_treatment", "created_utc", "schema", "repository", "commit",
                                     "working_tree_dirty", "subject_commit", "seconds") if doc.get(k) not in (None, "", [])}
    for k, note in enumerate(doc.get("notes") or []):
        meta[f"note {k + 1}"] = note
    meta["report written by"] = f"treatment_identity {__version__}"
    out.append(_table(["", ""], [[k, _cell(v, 200)] for k, v in meta.items()]))

    if is_cert:
        gates = doc.get("gates") or []
        status = doc.get("status", "?")
        counts: dict[str, int] = {}
        for g in gates:
            counts[g["status"]] = counts.get(g["status"], 0) + 1
        out.append(f"## Result: {_mark(status)}\n\n{OVERALL_TEXT.get(status, '').capitalize()}. "
                   f"{len(gates)} checks: " + ", ".join(f"{n} {s}" for s, n in sorted(counts.items())) + ".\n")
        if doc.get("failed_gates"):
            out.append("Failed: " + ", ".join(f"`{x}`" for x in doc["failed_gates"]) + "  ")
        if doc.get("undeclared_gates"):
            out.append("No requirement declared: " + ", ".join(f"`{x}`" for x in doc["undeclared_gates"]) + "\n")
        out.append(_trust(doc, selftest, written_by))
        rows = []
        for g in gates:
            d, o, s = _declared_observed_source(g.get("evidence") or {})
            rows.append([_mark(g["status"]), f"`{g['gate']}`", _cell(d, 60), _cell(o, 80), _cell(s, 70), _cell(g.get("message", ""), 260)])
        out.append("## Verdicts\n\n" + _table(["Status", "Check", "Declared", "Observed", "Source of the requirement",
                                              "What DDC says"], rows))
        traces = []
        for g in gates:
            e = g.get("evidence") or {}
            d, o, s = _declared_observed_source(e)
            lines = [f"<details><summary>{_mark(g['status'])} · <code>{g['gate']}</code></summary>\n"]
            lines.append(f"1. **Requirement:** {'`' + _cell(d, 300) + '`' if d is not None else 'none declared'}"
                         + (f" — from `{_cell(s, 300)}`" if s else ""))
            if e.get("replaces"):
                lines.append(f"   (replaces `{_cell(e['replaces'], 200)}`)")
            rule = _rule(g["gate"])
            lines.append(f"2. **What DDC ran and the rule it applied:** {rule or 'see the message and the evidence'}")
            lines.append(f"3. **What DDC observed:** {'`' + _cell(o, 400) + '`' if o is not None else 'see the evidence'}")
            lines.append(f"4. **Verdict:** {_mark(g['status'])} — {STATUS_TEXT.get(g['status'], '')}. {g.get('message', '')}")
            lines.append(f"5. **Raw evidence** (in the JSON, `gates[{gates.index(g)}].evidence`):\n\n```json\n"
                         f"{json.dumps(e, indent=2, default=str)}\n```\n\n</details>\n")
            traces.append("\n".join(lines))
        out.append("### Trace of each verdict\n\nOpen one to follow it from the requirement to the status: where the "
                   "requirement comes from, what DDC ran, what it observed, the rule, and the raw values.\n\n"
                   + "\n".join(traces))
    if not is_cert:
        out.append(_trust(doc, selftest, written_by))
    if profile:
        out.append("## What the loader delivered (profile)\n\n" + _profile_md(profile))
    if doc.get("environment"):
        env = doc["environment"]
        out.append("## Environment\n\n" + _table(["", ""], [["python", env.get("python", "")], ["platform", env.get("platform", "")]]
                                               + [[k, v] for k, v in (env.get("packages") or {}).items()]))
    out.append(_again(doc, fresh, written_by))
    out.append("## How to read the statuses\n\n" + _table(["Status", "Meaning"], [[_mark(k), v] for k, v in STATUS_TEXT.items()]))
    return "\n".join(out)


def write_report(json_path: str | Path, doc: dict | None = None, *,
                 links: dict[str, Path] | None = None, title: str | None = None,
                 selftest: bool = True, written_by: str | None = None) -> list[Path]:
    """Write ``<stem>.md`` (and ``<stem>.checks.csv`` for a certificate) next to a JSON file."""
    json_path = Path(json_path)
    fresh = doc is not None                 # written by this process, not read from an earlier file
    doc = doc if doc is not None else json.loads(json_path.read_text())
    written = []
    csv_path = None
    from . import trace
    is_cert = "gates" in doc
    name = title or (doc.get("pipeline") if is_cert else (doc.get("loader") or doc.get("subject"))) or json_path.stem
    # run the self-test first, so that its own loaders are not in the trace
    if selftest:
        selftest_result()
    steps = trace.write(json_path, "certificate" if is_cert else "profile", name)
    if steps:
        links = dict(links or {})
        links[f"{steps[0].name} (what DDC did, step by step)"] = steps[0]
        written += steps
    if "gates" in doc:
        csv_path = json_path.with_suffix(".checks.csv")
        csv_path.write_text(checks_csv(doc))
        written.append(csv_path)
    md_path = json_path.with_suffix(".md")
    md_path.write_text(markdown(doc, json_path, csv_path=csv_path, links=links, title=title,
                                selftest=selftest, written_by=written_by, fresh=fresh), encoding="utf-8")
    written.insert(0, md_path)
    return written


def write_profile(profile: dict, path: str | Path) -> list[Path]:
    """Write a profile as JSON and its report next to it; returns the files written."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(profile, indent=2, default=str) + "\n")
    return [path] + write_report(path, profile)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", type=Path, help="profile or certificate JSON files")
    args = ap.parse_args(argv)
    for f in args.files:
        for w in write_report(f):
            print(f"wrote {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

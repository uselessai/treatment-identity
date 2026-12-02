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
    kind, _, name = gate.partition(":")
    if kind == "requirement":
        from .requirements import SPEC
        if name in SPEC:
            return SPEC[name][2][0].upper() + SPEC[name][2][1:] + "."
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


FINGERPRINT = ("A *fingerprint* is a short code computed from every value delivered: the same code means "
               "exactly the same data, a different code means that something changed.")


def _trust(doc: dict, json_path: Path, written_by: str | None = None) -> str:
    """Which DDC wrote the record and the report, whether the run can be repeated, and the step-by-step record."""
    import re
    from .certificate import ddc_version
    recorded = ((doc.get("environment") or {}).get("packages") or {}).get("treatment-identity")
    mine = ddc_version()

    def version(v):
        if not isinstance(v, str):
            return v
        m = re.search(r"\(git ([0-9a-f]+)(, modified)?\)", v)
        plain = re.sub(r"\s*\(git [^)]*\)", "", v)
        if not m:
            return plain
        return (f"{plain} (exact code: git commit `{m.group(1)}`" + (", with local changes" if m.group(2) else "")
                + "; a git commit identifies one exact version of DDC's code in its repository)")
    out = ["## This run\n",
           f"- **DDC that wrote the record:** {version(recorded) or written_by or 'not recorded (records written before version 1.15 do not name it)'}",
           f"- **DDC that wrote this report:** {version(mine)}"]
    steps = Path(json_path).with_suffix(".trace.md")
    if steps.exists():
        out.append(f"- **Step by step:** [{steps.name}]({steps.name}) records everything DDC did in this run, in "
                   "order: every fixture, every call to the loader and what it returned (with a thumbnail), what "
                   "DDC read, every change it made to the execution and every verdict.")

    # can it be repeated?
    prof = doc.get("profile") if "gates" in doc else doc
    prof = prof or {}
    seed = (prof.get("probe") or {}).get("seed")
    rep = ["\n### Can it be repeated?\n",
           "DDC makes its own pictures the same way every time and, before each measurement, fixes the random "
           "generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random "
           "generator: the same seed gives the same sequence of random choices)"
           + (f", here {seed}" if seed is not None else "") + ". On the same code, a run gives the same result."]
    same = prof.get("repeat") or {}
    if same.get("same") is True:
        rep.append(f"\n**Same items twice:** DDC asked for the same {same.get('draws')} items twice, setting the "
                   "same seed before each, and got exactly the same data (fingerprints "
                   f"`{same['fingerprints'][0]}` and `{same['fingerprints'][1]}`).")
    elif same.get("same") is False:
        called, loaded = same.get("libraries_called") or [], same.get("libraries_loaded") or []
        rep.append(f"\n**Same items twice:** DDC asked for the same {same.get('draws')} items twice, setting the "
                   "same seed before each, and got different data (fingerprints "
                   f"`{same['fingerprints'][0]}` and `{same['fingerprints'][1]}`): something in the loader draws "
                   "at random outside the generators DDC fixes."
                   + (f" The loader called {', '.join(called)}, a library that keeps a random generator of its "
                      "own: the probable cause." if called else
                      f" The loader loaded {', '.join(loaded)}, a library that keeps a random generator of its own; "
                      "its calls were not recorded, so this is a probable cause, not an observed one." if loaded else
                      " No library known to keep its own generator was called or loaded; the cause is in the "
                      "loader's code.")
                   + " What depends on chance may change from one run to another; run again to confirm such a "
                     "verdict.")
    unc = doc.get("uncontrolled_rng") or []
    if unc:
        rep.append(f"\n**Named by the script that ran the check:** {', '.join(unc)}.")
    repeats = None if same else next((n.get("delivery repeats under the fixed seed") for n in prof.get("switched_settings") or []
                                      if isinstance(n, dict) and "delivery repeats under the fixed seed" in n), None)
    if repeats is True:
        rep.append("\n**Same items twice:** DDC asked for the same items twice with the same seed and got exactly "
                   "the same data.")
    elif repeats is False:
        rep.append("\n**Same items twice:** DDC asked for the same items twice with the same seed and got "
                   "different data: something in the loader draws at random outside the generators DDC fixes.")
    rows = []
    for key, what in (("training_seed", "seed of the training run, as the loader received it"),
                      ("render_seed", "seed with which the degradations were made"),
                      ("data_order_seed", "seed of the order in which items are drawn"),
                      ("gt_stream_sha256", "fingerprint of every ground-truth value delivered"),
                      ("lq_stream_sha256", "fingerprint of every input value delivered")):
        if doc.get(key) not in (None, "", []):
            v = doc[key]
            rows.append([f"`{key}`", f"`{str(v)[:16]}…`" if key.endswith("sha256") else _cell(v, 120), what])
    digest = (prof.get("window") or {}).get("digest")
    if digest:
        rows.append(["`window.digest`", f"`{digest}`", "fingerprint of everything delivered in the items asked "
                                                     "for to read the frame window"])
    if rows:
        rep.append("\n" + FINGERPRINT + " Another run that gives the same fingerprints delivered the same data.\n\n"
                   + _table(["Name in the record", "Value", "What it is"], rows))
    return "\n".join(out + rep) + "\n"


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
def _frames_text(ids: list) -> str:
    """Frame numbers as a reader says them: 12–41, or 41–12 backwards."""
    if not ids:
        return "no frame number could be read"
    n = len(ids)
    if n == 1:
        return f"frame {ids[0]}"
    if ids == list(range(ids[0], ids[0] + n)):
        return f"frames {ids[0]}–{ids[-1]}"
    if ids == list(range(ids[0], ids[0] - n, -1)):
        return f"frames {ids[0]}–{ids[-1]}, backwards"
    shown = ", ".join(map(str, ids[:8])) + (", …" if n > 8 else "")
    return f"frames {shown}"


def _convention(rng) -> str:
    """The numeric convention a delivered range belongs to."""
    if not rng or len(rng) != 2:
        return ""
    lo, hi = float(rng[0]), float(rng[1])
    if lo >= -1e-3 and hi <= 1 + 1e-3:
        return "the 0–1 convention"
    if lo >= -1 - 1e-3 and hi <= 1 + 1e-3:
        return "the −1…1 convention"
    if lo >= -0.5 and hi <= 255.5:
        return "the 0–255 convention"
    return "no usual image convention"


def _colour(s: dict) -> str:
    ch = s.get("channels")
    if ch == 3:
        return ("3 channels, all identical: the colour is lost (one grey image copied three times)"
                if s.get("identical_channels") else "3 channels, each different: colour kept")
    if ch == 1:
        return "1 channel: grey"
    if ch == 2:
        return "2 channels (as the two colour channels of Lab)"
    return f"{ch} channels" if ch is not None else "not read"


CHANGE_TEXT = {"delivered values": "the delivered images", "rotated probes": "pictures turned (of 5)",
               "operations": "the operations that ran", "frames": "frames per item", "content": "how the picture is treated",
               "input": "where the input comes from", "target shape": "size of the ground truth",
               "input shape": "size of the input", "window": "frames per item, read on the window clip"}


def _profile_md(p: dict) -> str:
    out = []
    streams = p.get("streams") or {}
    lq, gt = streams.get("lq") or {}, streams.get("gt") or {}
    w = p.get("window") or {}
    i = p.get("input_source") or {}
    c = p.get("content") or {}
    o = p.get("operators") or {}

    # ---- in short
    rows = []
    n = w.get("frames") or gt.get("frames") or lq.get("frames")
    if n:
        rows.append(["Frames per item", f"**{n}**" + (" (single images)" if n == 1 else "")])
    if w:
        if not n or n <= 1:
            same = "does not apply: the loader delivers single images"
        elif w.get("distinct_windows") == 1:
            first = (w.get("windows") or [[]])[0]
            same = (f"**yes**: all {w.get('draws')} items held the same frames"
                    + (f" ({_frames_text(first)})" if first else "") + ": the window never moves")
        else:
            same = (f"**no**: {w.get('distinct_windows')} different windows in {w.get('draws')} items: "
                    "the window moves")
        rows.append(["Same frames every time?", same])
    if gt or lq:
        size = "; ".join(f"{lab} {' × '.join(map(str, s['shape'][:2]))}" for lab, s in (("input", lq), ("ground truth", gt))
                         if s.get("shape"))
        if lq.get("shape") and gt.get("shape") and lq["shape"][0] and gt["shape"][0] != lq["shape"][0]:
            size += f" (the ground truth is {gt['shape'][0] / lq['shape'][0]:g} times the input: super-resolution)"
        rows.append(["Size of one frame", size])
        vals = "; ".join(f"{lab} from {s['range'][0]:g} to {s['range'][1]:g}" for lab, s in (("input", lq), ("ground truth", gt))
                         if s.get("range"))
        conv = _convention((gt or lq).get("range"))
        rows.append(["Values (from a pure black and a pure white)", vals + (f": {conv}" if conv else "")])
        rows.append(["Colour", "; ".join(f"{lab}: {_colour(s)}" for lab, s in (("input", lq), ("ground truth", gt)) if s)])
    if i:
        src = i.get("source", "")
        rows.append(["Degraded input", "**read from disk** (stored pairs)" if src.startswith("reads")
                     else "**made from the ground truth** while training" if src.startswith("manufactures")
                     else src])
    if c:
        beh = c.get("behaviour")
        what = {"crop": "**cut out** (crop): the picture keeps its scale",
                "rescale": "**resized**, keeping its proportions",
                "reshape": "**stretched** (reshape): resized differently across and down"}.get(beh, beh or "not measurable")
        rows.append(["The picture", what])
        turned = [r for r in (c.get("evidence") or {}).get("readings") or [] if r.get("rotation_deg")]
        total = len((c.get("evidence") or {}).get("readings") or [])
        if total:
            rows.append(["Turned", f"{len(turned)} of {total} pictures arrived turned" if turned else "no picture arrived turned"])
    if o:
        if o.get("observed"):
            rows.append(["Operations", f"{len(o.get('operations') or {})} functions recorded; their order: "
                                       f"**{o.get('order') or ('random' if (o.get('distinct_orders') or 0) > 1 else 'fixed')}**"])
        else:
            rows.append(["Operations", o.get("note", "not observed")])
    rp = p.get("repeat") or {}
    if rp.get("same") is not None:
        cause = rp.get("libraries_called") or rp.get("libraries_loaded") or []
        rows.append(["Same items twice, same seed", "**identical**: the run can be repeated" if rp["same"] else
                     "**different**" + (f" (probable cause: {', '.join(cause)})" if cause else "")
                     + ": what depends on chance may change between runs"])
    sw = [s for s in p.get("switched_settings") or [] if "setting" in s]
    if sw:
        changes = sum(s.get("effect") == "changes the delivery" for s in sw)
        rows.append(["True/false settings switched", f"{len(sw)}; {changes} change what is delivered"])
    if rows:
        out.append("### In short\n\n" + _table(["", "What DDC found"], rows))

    # ---- details
    srows = []
    for name, label in (("lq", "input (`lq`)"), ("gt", "ground truth (`gt`)")):
        s = streams.get(name)
        if not s:
            srows.append([label, "not delivered", "", "", ""])
            continue
        srows.append([label, " × ".join(map(str, s.get("shape", []))), s.get("frames", ""),
                      f"{s['range'][0]:g} to {s['range'][1]:g}" if s.get("range") else "", _colour(s)])
    out.append("### What the model receives\n\nDDC stored a 512 × 512 picture with pure black and pure white pixels and "
               "a different pattern in each colour channel, asked the loader for one item, and read it.\n\n"
               + _table(["", "One frame (height × width × channels)", "Frames per item", "Values", "Colour"], srows))

    if w:
        txt = ("### Which frames each item holds\n\nDDC stored a clip of 128 frames in which every pixel of frame "
               "*i* has the value *i*, asked the loader for items and read the number of every frame it delivered.\n\n"
               f"{w.get('note', '')}.\n")
        if w.get("windows"):
            txt += "\n" + _table(["Item", "Frames delivered"], [[k + 1, _frames_text(ids)] for k, ids in enumerate(w["windows"])])
        elif n and n > 1:
            txt += ("\nThis record does not keep the frame numbers item by item (records written before "
                    "version 1.17.1 do not); the `.trace.md` of a run lists them.\n")
        out.append(txt)

    if i:
        scores = i.get("checkerboard_scores")
        txt = ("### Where the degraded input comes from\n\nDDC stored a checkerboard as the degraded input and a flat "
               "grey as the ground truth, and asked for items: if the checkerboard comes back, the input is read from "
               f"disk; if not, the loader made it from the ground truth.\n\n**{i.get('source', '')}**: {i.get('note', '')}.\n")
        if scores is not None:
            txt += "\n" + _table(["Item", "Checkerboard came back? (1 = yes, 0 = no)"],
                                 [[k + 1, v] for k, v in enumerate(scores)])
        out.append(txt)

    if c:
        txt = ("### Is the picture cut, resized or stretched?\n\nDDC drew bars of known width in pictures of five "
               "proportions and measured their width in what came back: unchanged both ways is a crop, changed "
               "equally a resize, changed unequally a stretch.\n\n"
               f"**{c.get('behaviour') or 'not measurable'}**: {c.get('note', '')}.\n")
        readings = (c.get("evidence") or {}).get("readings") or []
        sizes = c.get("sizes") or []
        if readings or sizes:
            crow = []
            for k in range(max(len(readings), len(sizes))):
                rd = readings[k] if k < len(readings) else {}
                sz = sizes[k] if k < len(sizes) else {}
                crow.append([_cell(sz.get("stored")), _cell(sz.get("delivered")), rd.get("scale_x", ""),
                             rd.get("scale_y", ""), f"{rd['rotation_deg']:g}°" if rd.get("rotation_deg") else "no"])
            txt += "\n" + _table(["Stored (height, width)", "Delivered (height, width)", "Bar width across (1 = unchanged)",
                                  "Bar width down (1 = unchanged)", "Turned"], crow)
        if c.get("per_item"):
            txt += f"\nItem by item: {c['per_item'].get('note', '')}.\n"
        out.append(txt)

    if o:
        txt = ("### Operations\n\nDDC asked for 12 items and noted, in each one, which functions ran and in what order"
               + (f" ({o['recorded']})" if o.get("recorded") else "") + f". {o.get('note', '')}.\n")
        if o.get("order"):
            txt += f"\nOrder: **{o['order']}**.\n"
        if o.get("example"):
            txt += f"\nOrder seen: `{' → '.join(o['example'])}`\n"
        if o.get("changing"):
            txt += f"\nFunctions whose calls changed order between items: `{_cell(o['changing'], 600)}`\n"
        ops = o.get("operations") or {}
        if ops:
            orow = [[f"`{k}`", v.get("per_frame"), v.get("draws")] for k, v in sorted(ops.items(), key=lambda kv: kv[0].lower())]
            txt += (f"\n<details><summary>The {len(ops)} functions: how many times each ran per delivered frame</summary>\n\n"
                    + _table(["Function", "Times per delivered frame", f"Items in which it ran (of {o.get('draws', '?')})"], orow)
                    + "\n</details>\n")
        out.append(txt)

    if sw:
        notes = [s for s in p.get("switched_settings") or [] if "setting" not in s]
        repeats = next((n_.get("delivery repeats under the fixed seed") for n_ in notes
                        if "delivery repeats under the fixed seed" in n_), None)
        txt = ("### True/false settings switched (wizard)\n\nThe wizard switched, one at a time, each true/false "
               "setting of the loader's part of the configuration, and looked at whether what is delivered "
               "changes.")
        if repeats is True:
            txt += (" Before switching anything it checked that the loader delivers exactly the same thing twice "
                    "with the same seed, so a change below is caused by the switch.")
        elif repeats is False:
            txt += (" The loader does not deliver the same thing twice with the same seed, so a change below may "
                    "not be caused by the switch.")
        rows = []
        for s in sw:
            ch = s.get("changes") or {}
            parts = []
            for k, v in ch.items():
                if not isinstance(v, dict):
                    continue
                label = CHANGE_TEXT.get(k, k)
                if k == "delivered values":
                    parts.append(f"{label} change (fingerprint `{v.get('before')}` → `{v.get('after')}`)")
                elif k == "operations":
                    parts.append(f"{label} change")
                else:
                    after = v.get("after")
                    parts.append(f"{label}: {_cell(v.get('before'), 30)} → "
                                 f"{_cell(after, 30) if after is not None else 'nothing delivered'}")
            setting = s["setting"]
            rows.append([f"`{setting}`", f"{s.get('from')} → {s.get('to')}" if s.get("effect") != "not switched" else "—",
                         s.get("effect", s.get("error", "")), _cell("; ".join(parts), 200)])
        out.append(txt + " " + FINGERPRINT + "\n\n" + _table(["Setting", "Switched", "Effect", "What changed"], rows))
    if p.get("variations"):
        out.append("### Variations requested by the contract\n\n```json\n" + json.dumps(p["variations"], indent=2, default=str) + "\n```\n")
    if p.get("probe"):
        out.append("### How the profile was taken\n\n" + _table(["", "Value", "Name in the record"],
                                                                 [[PROBE_TEXT.get(k, k), _cell(v), f"`probe.{k}`"]
                                                                  for k, v in p["probe"].items()]))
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


#: What each check is about, in words, for the verdict table.
TITLES = {
    "frames": "Frames per item", "window": "The frame window moves (a different clip each time)",
    "patch": "Size of the delivered ground truth", "short_side": "Shorter side of the delivered ground truth",
    "scale": "Ground truth size ÷ input size", "input": "Where the degraded input comes from",
    "rotation": "Pictures turned", "content": "The picture is cut, resized or stretched",
    "value_range": "Range of the delivered values", "channels": "Colour channels",
    "operator_order": "Order of the operations", "operations": "Times each operation runs per frame",
    "temporal_window": "The frame window moves (a different clip each time)",
    "precomputed_input": "Where the degraded input comes from",
    "target_transforms": "Operations applied to the ground truth",
    "operator_trace": "Order of the operations", "channel_content": "Colour channels keep their content",
    "geometry": "Shape of the pictures used for scoring", "content_scale": "The picture is cut, resized or stretched",
    "separability": "The two conditions deliver different data",
}


def _title(gate: str) -> str:
    """A check's name, in words."""
    kind, _, rest = gate.partition(":")
    if kind == "requirement":
        return TITLES.get(rest, rest)
    if kind == "follows":
        return f"Follows a change of the configuration: {TITLES.get(rest, rest).lower()}"
    base = gate.split("[")[0]
    title = TITLES.get(base, gate)
    if "[" in gate:
        title += f" ({gate.split('[', 1)[1].rstrip(']').replace('_vs_', ' and ')})"
    return title


def _source_text(src) -> str:
    """Where a requirement comes from, short: a file and key, or a file name."""
    if not src or src == NO_SOURCE:
        return "the code that called the check"
    text = str(src)
    if text.startswith("/"):
        return Path(text).name
    return text


#: Sentences of the checks' messages, as a reader without the code says them.
PLAIN_SENTENCES = [
    ("precomputed-input applicability was not declared; documentary silence is not inapplicability",
     "nobody stated whether the input should be read from disk or made from the ground truth, so there is "
     "nothing to compare with"),
    ("paired outputs observed; no requirement of identity or distinction was supplied",
     "DDC compared what the two deliver, but nobody stated whether they should differ"),
    ("no expected count was declared in the inspected contract", "nobody stated how many times it should run"),
    ("This establishes no observed order variation; inspect source to determine the cause.",
     "The order never changed; the cause is in the code."),
    ("; source inspection is required for an exhaustive claim", ""),
    (" source inspection is required for an exhaustive claim.", ""),
    ("metrics computed here are not on the declared geometry",
     "scores computed on these pictures are not on the declared shape"),
    ("random_permutation", "random"), ("policy declared", "required"),
]
PLAIN_WORDS = [(r"Observed (\d+)/(\d+) frames \(([\d.]+%)\) under this probe",
                r"In all, the items used \1 of the clip's \2 frames (\3)"),
               (r"returned the clip prefix", "returned the first frames of the clip,"),
               (r"\bdraws\b", "items"), (r"\bdraw\b", "item"), (r"\bprobes\b", "pictures"),
               (r"\bprobe\b", "picture"), (r"\bentries\b", "items"), (r"\bframe\(s\)", "frames"),
               (r"\btarget\b", "ground truth"), (r"\bstream\(s\)", "streams"), (r"->", " → ")]


def _plain(text) -> str:
    """A message of a check in plain words; the record keeps the original."""
    import re
    t = str(text)
    for a, b in PLAIN_SENTENCES:
        t = t.replace(a, b)
    for a, b in PLAIN_WORDS:
        t = re.sub(a, b, t)
    return t


def _required_text(d) -> str:
    """What was required, in words: ranges and channels of each stream rather than JSON."""
    names = {"lq": "input", "gt": "ground truth"}
    if isinstance(d, dict) and d and all(isinstance(v, dict) for v in d.values()):
        parts = []
        for k, v in d.items():
            if "range" in v and v["range"]:
                parts.append(f"{names.get(k, k)} from {v['range'][0]:g} to {v['range'][1]:g}")
            elif "channels" in v:
                parts.append(f"{names.get(k, k)} {v['channels']} channels"
                             + (", each different" if v.get("distinct") else ""))
        if parts:
            return "; ".join(parts)
    return _plain(_cell(d, 60))


def _seen(gate: dict) -> str:
    """What DDC saw, from the check's message, without repeating the requirement."""
    msg = str(gate.get("message", ""))
    if gate["gate"].startswith("requirement:") and "; " in msg:
        msg = msg.split("; ", 1)[1]
    return _plain(msg)


PROBE_TEXT = {"seed": "random seed DDC fixed", "requested_frames": "frames per item DDC asked for",
              "window_draws": "items asked for, to read the frame window",
              "operator_draws": "items asked for, to record the operations",
              "input_source_draws": "items asked for, to see where the input comes from",
              "stream_fixture": "picture used to read sizes, values and colour",
              "content_sources": "proportions of the pictures used to see crop, resize or stretch"}


def markdown(doc: dict, json_path: Path, *, csv_path: Path | None = None,
             links: dict[str, Path] | None = None, title: str | None = None,
             selftest: bool = False, written_by: str | None = None, fresh: bool = False) -> str:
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
    if is_cert:
        out.append("DDC ran this project's data loader on pictures it made itself, whose content it knows, and "
                   "compared what the loader delivered with what it should deliver. This page says what was "
                   "required, where each requirement comes from, what DDC saw, and whether they agree. The last "
                   "part describes everything the loader delivered.\n")
    else:
        out.append("DDC ran this project's data loader on pictures it made itself, whose content it knows, and "
                   "describes what the loader delivered. It judges nothing: there is no requirement here.\n")
    meta = [(label, doc.get(k), what) for k, label, what in (
        ("expected_treatment", "Requirements judged", "where the requirements come from"),
        ("created_utc", "Written on", "date and time of the run, in universal time (UTC)"),
        ("repository", "Project", "the folder or repository of the project checked"),
        ("commit", "Project version", "git commit of the project: the exact version of its code"),
        ("subject_commit", "Project version", "git commit of the project: the exact version of its code"),
        ("working_tree_dirty", "Project changed locally", "true if the project's code had changes not saved in git"),
        ("seconds", "Seconds", "how long the run took"),
        ("schema", "Record format", "the name of the format of the JSON record, so that programs can read it")
    ) if doc.get(k) not in (None, "", [])]
    for k, note in enumerate(doc.get("notes") or []):
        what = ("the command that wrote this record" if str(note).startswith("command:")
                else "the folder it was run from" if str(note).startswith("run from:") else "a note of the run")
        meta.append((f"Note {k + 1}", note, what))

    if is_cert:
        gates = doc.get("gates") or []
        status = doc.get("status", "?")
        counts: dict[str, int] = {}
        for g in gates:
            counts[g["status"]] = counts.get(g["status"], 0) + 1
        failed = [g for g in gates if g["status"] == "FAIL"]
        out.append(f"## Result: {_mark(status)}\n\n{OVERALL_TEXT.get(status, '').capitalize()}. "
                   f"{len(gates)} checks: " + ", ".join(f"{n} {s_}" for s_, n in sorted(counts.items())) + ".\n")
        if failed:
            out.append("What does not agree:\n\n" + "\n".join(
                f"- **{_title(g['gate'])}**"
                + (f" — required by `{_source_text(_declared_observed_source(g.get('evidence') or {})[2])}`"
                   if g["gate"].startswith("requirement:") else "")
                + f": {_cell(_seen(g), 400)}" for g in failed) + "\n")
        out.append(_trust(doc, json_path, written_by))
        rows = []
        for g in gates:
            d, o, src = _declared_observed_source(g.get("evidence") or {})
            required = _required_text(d) if d is not None and g["status"] != "UNDECL" else ("the delivery follows the change"
                                                           if g["gate"].startswith("follows:") else "—")
            rows.append([_mark(g["status"]), _title(g["gate"]), required,
                         _cell(_seen(g), 260), _cell(_source_text(src), 70) if d is not None else "—"])
        out.append("## Verdicts\n\nOne row per check. *Required by* is the file (and the key in it) that states "
                   "the requirement: the project's configuration or a contract.\n\n"
                   + _table(["Verdict", "What is checked", "Required", "What DDC saw", "Required by"], rows))
        traces = []
        for g in gates:
            e = g.get("evidence") or {}
            d, o, s = _declared_observed_source(e)
            lines = [f"<details><summary>{_mark(g['status'])} · {_title(g['gate'])}</summary>\n",
                     f"Name in the record and in the CSV: `{g['gate']}`.\n"]
            lines.append(f"1. **Requirement:** {'`' + _cell(d, 300) + '`' if d is not None else 'none declared'}"
                         + (f" — from `{_cell(s, 300)}`" if s else ""))
            if e.get("replaces"):
                lines.append(f"   (replaces `{_cell(e['replaces'], 200)}`)")
            rule = _rule(g["gate"])
            lines.append(f"2. **What DDC did, and how it decided:** {rule or 'see what DDC saw and the values below'}")
            lines.append(f"3. **What DDC observed:** {'`' + _cell(o, 400) + '`' if o is not None else 'see the evidence'}")
            lines.append(f"4. **Verdict:** {_mark(g['status'])} — {STATUS_TEXT.get(g['status'], '')}. {g.get('message', '')}")
            lines.append(f"5. **The values DDC recorded** (in the JSON, `gates[{gates.index(g)}].evidence`):\n\n```json\n"
                         f"{json.dumps(e, indent=2, default=str)}\n```\n\n</details>\n")
            traces.append("\n".join(lines))
        out.append("### Each verdict, step by step\n\nOpen one to follow it from the requirement to the verdict: "
                   "where the requirement comes from, what DDC did, what it saw, and the values it recorded.\n\n"
                   + "\n".join(traces))
    if not is_cert:
        out.append(_trust(doc, json_path, written_by))
    if profile:
        out.append("## What the loader delivered (profile)\n\n" + _profile_md(profile))
    if meta:
        out.append("## About this record\n\n" + _table(["", "Value", "What it is"],
                                                         [[k, _cell(v, 200), w] for k, v, w in meta]))
    if doc.get("environment"):
        env = doc["environment"]
        out.append("## The computer it ran on\n\nThe versions of Python and of the packages that read the "
                   "pictures. A computer with other versions may read some pictures differently.\n\n" + _table(["", ""], [["Python", env.get("python", "")], ["system", env.get("platform", "")]]
                                               + [[k, v] for k, v in (env.get("packages") or {}).items()]))
    out.append(_again(doc, fresh, written_by))
    out.append("## How to read the statuses\n\n" + _table(["Status", "Meaning"], [[_mark(k), v] for k, v in STATUS_TEXT.items()]))
    return "\n".join(out)


def write_report(json_path: str | Path, doc: dict | None = None, *,
                 links: dict[str, Path] | None = None, title: str | None = None,
                 selftest: bool = False, written_by: str | None = None) -> list[Path]:
    """Write ``<stem>.md`` (and ``<stem>.checks.csv`` for a certificate) next to a JSON file."""
    json_path = Path(json_path)
    fresh = doc is not None                 # written by this process, not read from an earlier file
    doc = doc if doc is not None else json.loads(json_path.read_text())
    written = []
    csv_path = None
    from . import trace
    is_cert = "gates" in doc
    name = title or (doc.get("pipeline") if is_cert else (doc.get("loader") or doc.get("subject"))) or json_path.stem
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

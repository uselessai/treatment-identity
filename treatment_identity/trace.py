"""What DDC did, step by step: a record of the run, written next to every report.

While DDC works, this module notes every step: each fixture it writes, the
seeds it sets, every call it makes to the loader (``build`` with the folders it
passes, ``sample`` with what the loader returned, the files the loader opened
and the operations recorded), what DDC read from each item, every change it
makes to the execution (functions wrapped, a generator replaced, a training
command stopped), and every verdict. When a report is written, the steps since
the previous one are written next to it:

    certificate.trace.md      the steps, readable, with a thumbnail of what each item delivered
    certificate.trace.jsonl   the same steps, one JSON object per line
    certificate.trace/        the thumbnails

Set DDC_TRACE=0 to record nothing, DDC_TRACE_IMAGES=0 to keep no thumbnails.
"""
from __future__ import annotations

import contextlib
import json
import os
import time
from pathlib import Path
from typing import Any

import numpy as np

__all__ = ["attach", "section", "note", "reading", "intervention", "fixture", "verdict",
           "begin_check", "paused", "write", "events_since"]

MAX_IMAGES = 400          # thumbnails kept per process
THUMB = 96                # largest side of a thumbnail, in pixels

ICON = {"section": "", "fixture": "🧪", "seed": "🎲", "build": "➡️", "sample": "⬅️",
        "reading": "🔎", "intervention": "🔧", "verdict": "", "note": "📝", "error": "🛑"}


def _enabled() -> bool:
    return os.environ.get("DDC_TRACE", "1") != "0"


class _Trace:
    def __init__(self) -> None:
        self.t0 = time.time()
        self.events: list[dict] = []
        self.paused = 0
        self.images = 0
        self.cursor = {"certificate": 0, "profile": 0}

    def add(self, kind: str, text: str, **data) -> dict | None:
        if self.paused or not _enabled():
            return None
        ev = {"t": round(time.time() - self.t0, 3), "kind": kind, "text": text}
        ev.update({k: v for k, v in data.items() if v is not None})
        self.events.append(ev)
        return ev


_T = _Trace()


@contextlib.contextmanager
def paused():
    """Record nothing inside (DDC's self-test runs its own loaders)."""
    _T.paused += 1
    try:
        yield
    finally:
        _T.paused -= 1


def section(title: str, about: str | None = None) -> None:
    _T.add("section", title, about=about)


def note(text: str, **data) -> None:
    _T.add("note", text, **data)


def reading(text: str, **data) -> None:
    _T.add("reading", text, **data)


def intervention(text: str, **data) -> None:
    _T.add("intervention", text, **data)


def fixture(kind: str, root, frames: list) -> None:
    if not frames:
        return
    h, w = frames[0].shape[:2]
    _T.add("fixture", f"DDC wrote the {kind} fixture: {len(frames)} frame(s) of {w}×{h} px",
           path=str(root))


def seed(record: dict) -> None:
    _T.add("seed", f"DDC seeded {', '.join(record.get('seeded', []))} with {record.get('seed')}"
           + (f"; not controlled by any seed: {', '.join(record['uncontrolled'])}"
              if record.get("uncontrolled") else ""))


def verdict(result) -> None:
    _T.add("verdict", f"{result.status} · {result.name}: {result.message}", status=result.status,
           check=result.name)


def begin_check(name: str, adapter=None) -> None:
    attach(adapter)
    section(f"Check · {name}")


# ------------------------------------------------------------------ the adapter
def _spec_text(spec) -> str:
    parts = []
    for k in ("gt_root", "lq_root", "num_frames", "seed", "use_precomputed_lq", "train"):
        v = getattr(spec, k, None)
        if v is None:
            continue
        if k.endswith("_root"):
            v = "…/" + "/".join(Path(str(v)).parts[-2:])
        parts.append(f"{k}={v}")
    if getattr(spec, "options", None):
        parts.append(f"options={spec.options}")
    return ", ".join(parts)


def _stream(x) -> dict | None:
    if x is None:
        return None
    try:
        a = np.asarray(x)
        if a.dtype == object:
            raise ValueError
        f = a.astype(np.float64)
        return {"shape": list(a.shape), "dtype": str(a.dtype),
                "min": round(float(np.nanmin(f)), 4), "max": round(float(np.nanmax(f)), 4)}
    except Exception:                                           # noqa: BLE001
        return {"type": type(x).__name__}


def _stream_text(s: dict | None) -> str:
    if s is None:
        return "none"
    if "shape" not in s:
        return s.get("type", "?")
    return f"{tuple(s['shape'])} {s['dtype']} in [{s['min']:g}, {s['max']:g}]"


def _thumb(x):
    """The first frame of a delivered stream, as a small uint8 image (values mapped to 0-255)."""
    try:
        a = np.asarray(x, dtype=np.float64)
    except Exception:                                           # noqa: BLE001
        return None
    while a.ndim > 3:
        a = a[0]
    if a.ndim == 3 and a.shape[0] in (1, 2, 3) and a.shape[-1] not in (1, 2, 3):
        a = np.moveaxis(a, 0, -1)
    if a.ndim == 3 and a.shape[-1] == 2:
        a = a[..., 0]
    if a.ndim not in (2, 3) or min(a.shape[:2]) < 1:
        return None
    lo, hi = np.nanmin(a), np.nanmax(a)
    if hi <= 1.0 + 1e-6:
        a = (a + 1.0) * 127.5 if lo < -1e-6 else a * 255.0
    elif lo < 0 or hi > 255:
        a = (a - lo) / max(hi - lo, 1e-9) * 255.0
    a = np.clip(np.nan_to_num(a), 0, 255).astype(np.uint8)
    import cv2
    h, w = a.shape[:2]
    k = THUMB / max(h, w)
    if k < 1:
        a = cv2.resize(a, (max(1, int(w * k)), max(1, int(h * k))), interpolation=cv2.INTER_AREA)
    return a


def attach(adapter):
    """Note every call DDC makes to this adapter's ``build`` and ``sample``.

    The adapter's own methods are kept and called unchanged; only the call and
    what it returned are noted. Idempotent.
    """
    if adapter is None or getattr(adapter, "_ddc_traced", False):
        return adapter
    try:
        build, sample = adapter.build, adapter.sample
    except AttributeError:
        return adapter

    def traced_build(spec, *a, **kw):
        start = time.time()
        try:
            loader = build(spec, *a, **kw)
        except Exception as exc:                                # noqa: BLE001
            _T.add("error", f"build({_spec_text(spec)}) raised {type(exc).__name__}: {str(exc)[:200]}")
            raise
        try:
            n = len(loader)
        except Exception:                                       # noqa: BLE001
            n = None
        _T.add("build", f"DDC called build({_spec_text(spec)}) → {type(loader).__name__}"
               + (f" with {n} item(s)" if n is not None else ""), seconds=round(time.time() - start, 3))
        return loader

    def traced_sample(loader, index, *a, **kw):
        data = getattr(adapter, "data", None)
        files = getattr(data, "trace", None)
        files_before = len(files) if isinstance(files, list) else None
        rec = getattr(adapter, "recorder", None)
        start = time.time()
        try:
            s = sample(loader, index, *a, **kw)
        except Exception as exc:                                # noqa: BLE001
            _T.add("error", f"sample(loader, {index}) raised {type(exc).__name__}: {str(exc)[:200]}")
            raise
        lq, gt = _stream(getattr(s, "lq", None)), _stream(getattr(s, "gt", None))
        ev = _T.add("sample", f"DDC called sample(loader, {index}) → input {_stream_text(lq)}; "
                    f"GT {_stream_text(gt)}", seconds=round(time.time() - start, 3), lq=lq, gt=gt,
                    frame_ids=getattr(s, "frame_ids", None))
        if ev is None:
            return s
        if files_before is not None:
            opened = files[files_before:]
            if opened:
                ev["opened"] = [str(p) for p in opened]
        calls = list(getattr(rec, "calls", []) or [])
        if calls:
            counts: dict[str, int] = {}
            for c in calls:
                counts[c] = counts.get(c, 0) + 1
            ev["operations"] = counts
        if os.environ.get("DDC_TRACE_IMAGES", "1") != "0" and _T.images < MAX_IMAGES:
            thumbs = {}
            for name, x in (("lq", getattr(s, "lq", None)), ("gt", getattr(s, "gt", None))):
                t = _thumb(x) if x is not None else None
                if t is not None:
                    thumbs[name] = t
            if thumbs:
                ev["_thumbs"] = thumbs
                _T.images += 1
        return s

    try:
        adapter.build, adapter.sample = traced_build, traced_sample
        adapter._ddc_traced = True
    except (AttributeError, TypeError):
        pass
    return adapter


# ------------------------------------------------------------------ writing
def events_since(kind: str) -> list[dict]:
    start = _T.cursor[kind]
    return _T.events[start:]


def _advance(kind: str) -> None:
    end = len(_T.events)
    _T.cursor["profile"] = end
    if kind == "certificate":
        _T.cursor["certificate"] = end


def _steps(events: list[dict]) -> list[tuple[str, str | None, list[dict]]]:
    steps: list[tuple[str, str | None, list[dict]]] = []
    for ev in events:
        if ev["kind"] == "section":
            steps.append((ev["text"], ev.get("about"), []))
            continue
        if not steps:
            steps.append(("Before the first step", None, []))
        steps[-1][2].append(ev)
    return [s for s in steps if s[2] or s[1]]


def write(json_path: str | Path, kind: str, title: str) -> list[Path]:
    """Write the steps since the previous report next to ``json_path``; return the files."""
    events = events_since(kind)
    _advance(kind)
    if not events:
        return []
    json_path = Path(json_path)
    stem = json_path.with_suffix("")
    md_path = Path(f"{stem}.trace.md")
    jl_path = Path(f"{stem}.trace.jsonl")
    img_dir = Path(f"{stem}.trace")
    import cv2
    written = [md_path, jl_path]
    n_img = 0
    for i, ev in enumerate(events):
        for name, img in (ev.pop("_thumbs", None) or {}).items():
            img_dir.mkdir(parents=True, exist_ok=True)
            f = img_dir / f"{i:04d}_{name}.png"
            cv2.imwrite(str(f), img)
            ev.setdefault("images", {})[name] = f"{img_dir.name}/{f.name}"
            n_img += 1
    with open(jl_path, "w") as fh:
        for ev in events:
            fh.write(json.dumps(ev, default=str) + "\n")
    if n_img:
        written.append(img_dir)
    md_path.write_text(_markdown(events, json_path, md_path, jl_path, title), encoding="utf-8")
    return written


def _cell(s: Any, n: int = 120) -> str:
    s = str(s).replace("|", "\\|").replace("\n", " ")
    return s if len(s) <= n else s[: n - 1] + "…"


def _markdown(events, json_path: Path, md_path: Path, jl_path: Path, title: str) -> str:
    from .certificate import ddc_version
    steps = _steps(events)
    n_build = sum(e["kind"] == "build" for e in events)
    n_sample = sum(e["kind"] == "sample" for e in events)
    n_fix = sum(e["kind"] == "fixture" for e in events)
    span = events[-1]["t"] - events[0]["t"] if len(events) > 1 else 0
    report = json_path.with_suffix(".md")
    from .certificate import command_line
    cmd = command_line()
    out = [f"# What DDC did, step by step: {title}\n",
           *([f"Run with `{cmd}`, from `{Path.cwd()}`.\n"] if cmd else []),
           f"**Files:** [{report.name} (the report)]({report.name}) · [{json_path.name} (the record)]({json_path.name})"
           f" · [{jl_path.name} (these steps, one JSON object per line)]({jl_path.name})\n",
           f"DDC {ddc_version()}. {len(steps)} steps in {span:.1f} s: DDC wrote {n_fix} fixture(s), called your "
           f"loader's `build` {n_build} time(s) and `sample` {n_sample} time(s). Every call below is DDC calling "
           "the adapter, which calls your project's own code unchanged. Thumbnails show the first frame of what "
           "each item delivered, with its values mapped to 0–255; channel order is not interpreted.\n",
           "| Icon | Meaning |", "|---|---|",
           "| 🧪 | a fixture DDC wrote to disk |", "| 🎲 | the seeds DDC set |",
           "| ➡️ | DDC called `build`: your loader was made on the fixture |",
           "| ⬅️ | DDC called `sample`: what your loader returned |",
           "| 🔎 | what DDC read from what was returned |",
           "| 🔧 | a change DDC made to the execution |", "| 📝 | a note |",
           "| ✅ ❌ ⚠️ ➖ ⏭️ | a verdict |", "| 🛑 | an error raised by the loader |\n",
           "## Steps\n", "| # | Step | Fixtures | `build` | `sample` | Verdicts |", "|---|---|---|---|---|---|"]
    for k, (name, _about, evs) in enumerate(steps, 1):
        verdicts = ", ".join(f"{_mark(e['status'])} `{e['check']}`" for e in evs if e["kind"] == "verdict")
        out.append(f"| {k} | [{_cell(name, 60)}](#step-{k}) | {sum(e['kind'] == 'fixture' for e in evs)} | "
                   f"{sum(e['kind'] == 'build' for e in evs)} | {sum(e['kind'] == 'sample' for e in evs)} | {verdicts} |")
    for k, (name, about, evs) in enumerate(steps, 1):
        out.append(f"\n<a id=\"step-{k}\"></a>\n## {k}. {name}\n")
        if about:
            out.append(f"{about}\n")
        for e in evs:
            icon = _mark(e["status"]).split()[0] if e["kind"] == "verdict" else ICON.get(e["kind"], "")
            line = f"- `{e['t']:.2f} s` {icon} {e['text']}"
            if e.get("seconds") is not None and e["kind"] in ("build", "sample"):
                line += f" ({e['seconds']:.2f} s)"
            if e.get("path"):
                line += f" — `{e['path']}`"
            out.append(line)
            if e.get("frame_ids"):
                out.append(f"  - frames the loader says it selected: `{e['frame_ids']}`")
            if e.get("opened"):
                op = e["opened"]
                shown = ", ".join(f"`{'/'.join(Path(p).parts[-3:])}`" for p in op[:6]) + (f" … ({len(op)} files)" if len(op) > 6 else "")
                out.append(f"  - your loader opened (served from the fixture): {shown}")
            if e.get("operations"):
                ops = sorted(e["operations"].items(), key=lambda kv: -kv[1])
                shown = ", ".join(f"`{k_}` ×{v}" for k_, v in ops[:8]) + (f" … ({len(ops)} functions)" if len(ops) > 8 else "")
                out.append(f"  - operations recorded: {shown}")
            if e.get("images"):
                out.append("  - " + " ".join(f"{'input' if n == 'lq' else 'GT'}: ![{n}]({p})" for n, p in e["images"].items()))
    return "\n".join(out) + "\n"


def _mark(status: str) -> str:
    return {"PASS": "✅ PASS", "FAIL": "❌ FAIL", "UNDECL": "⚠️ UNDECL", "N/A": "➖ N/A",
            "SKIP": "⏭️ SKIP"}.get(status, status)

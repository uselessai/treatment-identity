"""Describe what a loader delivers, on every run.

A check answers "does the loader do what was declared?", and needs the
declaration. A profile answers the other half --- "what does the loader do?"
--- and needs none. It still needs an execution protocol: an adapter, fixtures,
a requested sample length, a seed and a number of draws. Those settings are
recorded with the profile; they are not expectations the loader can fail.

The profile is produced on every run, and the certificate carries it next to
any verdicts, so a reader sees what was delivered as well as whether it met
each declared requirement.
"""
from __future__ import annotations

import itertools
import tempfile
from pathlib import Path

import numpy as np

from .adapter import LoaderSpec
from .checks import (check_content_scale, check_content_scale_by_item,
                     measure_content_scale)
from .fixtures import (SCALE_PROBE_SOURCES, decode_index, make_index_encoded,
                       make_pair, make_scale_grid)
from .seeding import seed_all
from . import trace

__all__ = ["describe_loader", "PROBE_FRAMES", "PROBE_SEED"]


#: What every probe asks for, the same for every subject. Reading this from a
#: per-subject registry would be reading a declaration, and the point of a
#: profile is that it reads none: a loader that ignores the request and returns
#: one frame is reporting its own behaviour, which is the observation wanted.
PROBE_FRAMES = 5
PROBE_SEED = 0
WINDOW_DRAWS = 8
OPERATOR_DRAWS = 12
INPUT_SOURCE_DRAWS = 8
CONTENT_ITEM_DRAWS = 8
STREAM_FIXTURE = (512, 512)


def _hwc(a):
    a = np.asarray(a, dtype=np.float64)
    while a.ndim > 3:
        a = a[0]
    if a.ndim == 3 and a.shape[0] in (1, 2, 3) and a.shape[2] not in (1, 2, 3):
        a = np.transpose(a, (1, 2, 0))
    return a


def _to_255(a):
    """Map the numeric conventions used by these adapters to level units."""
    a = np.asarray(a, dtype=np.float64)
    if a.size == 0:
        return a
    if a.max() <= 1.0 + 1e-6 and a.min() >= -1e-6:
        return a * 255.0
    if a.max() <= 1.0 + 1e-6 and a.min() >= -1.0 - 1e-6:
        return (a + 1.0) * 127.5
    return a


def _checkerboard_score(a) -> float:
    """Fraction near the black/white anchors of the stored checkerboard.

    This is the same discriminator used by ``precomputed_input``.  It tests
    for the fixture itself, rather than treating any high-variance output as
    evidence that the stored input was read.
    """
    # Both anchors, as in the gate: black alone is an inpainting hole or a
    # [-1, 1] grey read as [0, 1], not the checkerboard coming back.
    v = _to_255(a).ravel()
    black, white = float(np.mean(v < 15.0)), float(np.mean(v > 240.0))
    return black + white if min(black, white) >= 0.2 else 0.0


def observe_streams(adapter, workdir: Path) -> dict:
    """Per-frame shape, observed extrema and channels of each stream."""
    seed_all(PROBE_SEED)
    # Larger than the patch most loaders are configured to crop, so the shape
    # recorded is the loader's, not the fixture's.
    # Both streams carry a different pattern in each channel, so a delivery
    # whose channels are all equal shows that the loader made them so.
    make_pair(workdir, n_frames=100, shape=STREAM_FIXTURE, gt_kind="signature",
              lq_kind="signature")
    spec = LoaderSpec(gt_root=workdir / "GT", lq_root=workdir / "LQ",
                      num_frames=PROBE_FRAMES, seed=PROBE_SEED)
    loader = adapter.build(spec)
    sample = adapter.sample(loader, 0)
    out = {}
    for name in ("lq", "gt"):
        stream = getattr(sample, name, None)
        if stream is None:
            out[name] = None
            continue
        raw = np.asarray(stream)
        a = _hwc(raw)
        out[name] = {
            "full_shape": [int(v) for v in raw.shape],
            "shape": [int(v) for v in a.shape],
            "frames": int(raw.shape[0]) if raw.ndim == 4 else 1,
            "range": [round(float(a.min()), 3), round(float(a.max()), 3)],
            "channels": int(a.shape[2]) if a.ndim == 3 else 1,
            "identical_channels": _identical_channels(a),
        }
        trace.reading(f"{'input' if name == 'lq' else 'GT'}: one frame {out[name]['shape']}, "
                      f"{out[name]['frames']} frame(s), values from {out[name]['range'][0]} to "
                      f"{out[name]['range'][1]}, {out[name]['channels']} channel(s)"
                      + (", channels identical" if out[name]["identical_channels"] else ""))
    return out


def _identical_channels(a) -> bool | None:
    """Whether every channel of a multi-channel frame carries the same values,
    as when one luminance is copied into three channels. None for one channel,
    and for a constant frame, whose channels are equal whatever the loader does."""
    if a.ndim != 3 or a.shape[2] < 2 or float(np.ptp(a)) == 0.0:
        return None
    return bool(all(np.allclose(a[..., 0], a[..., c], atol=1e-6)
                    for c in range(1, a.shape[2])))


def observe_operators(adapter, workdir: Path,
                      draws: int = OPERATOR_DRAWS, seed: int = PROBE_SEED) -> dict:
    """Which recorded operations run, how often, and in how many orders.

    The adapter names the functions to observe, or, when it knows the folders
    of the project's code, every call there and from there is recorded. For
    each function the profile gives how many times it ran per delivered frame
    and in how many of the draws. For named functions it gives how many
    distinct orders the draws realised; for recorded calls, whether the calls
    one function makes ever ran in a different order (see ``_call_orders``).
    """
    recorder = getattr(adapter, "recorder", None)
    if recorder is None:
        return {"observed": False,
                "note": "the adapter exposes no operator instrumentation"}
    seed_all(seed)
    make_pair(workdir, n_frames=100, shape=(128, 128))
    spec = LoaderSpec(gt_root=workdir / "GT", lq_root=workdir / "LQ",
                      num_frames=PROBE_FRAMES, seed=seed)
    loader = adapter.build(spec)
    recorder.watching = True
    try:
        return _operators(adapter, loader, recorder, draws)
    finally:
        recorder.watching = False


def _operators(adapter, loader, recorder, draws: int) -> dict:
    orders = []
    nested: list[list] = []
    calls: dict[str, int] = {}
    draws_with: dict[str, int] = {}
    frames = 0
    for i in range(draws):
        try:
            recorder.reset()
        except AttributeError:
            pass
        sample = adapter.sample(loader, i)
        stream = sample.gt if sample.gt is not None else sample.lq
        a = np.asarray(stream) if stream is not None else None
        frames += int(a.shape[0]) if a is not None and a.ndim == 4 else 1
        seen = list(recorder.calls) if hasattr(recorder, "calls") else []
        if seen and not getattr(recorder, "nested", None):
            trace.reading(f"draw {i + 1}: operations in this order: {' → '.join(seen)}")
        elif seen:
            trace.reading(f"draw {i + 1}: {len(seen)} calls recorded, {len(set(seen))} different functions")
        for name in seen:
            calls[name] = calls.get(name, 0) + 1
        for name in set(seen):
            draws_with[name] = draws_with.get(name, 0) + 1
        if seen:
            orders.append(tuple(seen))
        nested.append(list(getattr(recorder, "nested", [])))
    if not orders:
        return {"observed": False, "note": "no operator calls were seen"}
    operations = {name: {"per_frame": round(calls[name] / frames, 3),
                         "draws": draws_with[name]}
                  for name in sorted(calls)}
    if any(nested):
        return {"observed": True, "recorded": "every call of the project's code",
                "draws": len(orders), "frames": frames, "operations": operations,
                **_call_orders(nested)}
    distinct = len({o for o in orders})
    return {"observed": True, "draws": len(orders), "distinct_orders": distinct,
            "frames": frames, "operations": operations,
            "example": list(orders[0]),
            "note": ("every draw realised the same order"
                     if distinct == 1 else
                     f"{distinct} distinct orders over {len(orders)} draws")}


def _call_orders(nested: list[list]) -> dict:
    """Whether the calls each function makes ever ran in another order.

    Within one call of a function, the functions it calls once are taken in
    the order they ran; a pair of them that ran in one order in one call and
    in the other order in another changes order. Calls made more than once in
    the same call (a helper used throughout) and calls that a branch skips do
    not change the order of the others, so a fixed sequence with optional
    steps reads as fixed and a sequence drawn at random as changing.
    """
    seen: dict[tuple, set] = {}
    sequence: dict[str, list] = {}
    for draw in nested:
        made: dict[tuple, list] = {}
        for call, caller, called in draw:
            made.setdefault((call, caller), []).append(called)
        for (_, caller), names in made.items():
            once = [n for n in names if names.count(n) == 1]
            if len(once) > len(sequence.get(caller, [])):
                sequence[caller] = once
            position = {n: k for k, n in enumerate(once)}
            for a, b in itertools.combinations(sorted(once), 2):
                seen.setdefault((caller, a, b), set()).add(position[a] < position[b])
    changing: dict[str, list] = {}
    for (caller, a, b), ways in sorted(seen.items()):
        if len(ways) == 2:
            changing.setdefault(caller, []).append([a, b])
    callers = {c for c, _, _ in seen}
    out = {"order": "random" if changing else "fixed",
           "callers": len(callers),
           "changing": {c: {"pairs": len(p), "example": p[0], "calls": sequence[c]}
                        for c, p in changing.items()}}
    if changing:
        out["note"] = (f"the calls made by {len(changing)} of {len(callers)} functions "
                       f"ran in different orders: {', '.join(sorted(changing))}")
    else:
        out["note"] = (f"each of {len(callers)} functions made its calls in the same "
                       "order in every draw")
    return out


def _undeclared(message: str) -> str:
    suffix = "; no declaration of this was found"
    return message[:-len(suffix)] if message.endswith(suffix) else message


def observe_content(adapter, workdir: Path) -> dict:
    """Whether the loader crops the picture, rescales it, or reshapes it."""
    seed_all(PROBE_SEED)
    probes = []
    by_item: dict = {}
    sizes = []
    for tag, (sh, sw) in SCALE_PROBE_SOURCES:
        for px, py in ((6, 10), (12, 20), (24, 40), (40, 60)):
            d = workdir / f"{tag}_{px}"
            for side in ("GT", "LQ"):
                make_scale_grid(d / side, n_frames=100, shape=(sh, sw),
                                period_x=px, period_y=py)
            spec = LoaderSpec(gt_root=d / "GT", lq_root=d / "LQ",
                              num_frames=PROBE_FRAMES, seed=PROBE_SEED)
            loader = adapter.build(spec)
            sample = adapter.sample(loader, 0)
            stream = sample.gt if sample.gt is not None else sample.lq
            if stream is None:
                continue
            # the size delivered for each stored size, whatever is measured
            if not sizes or sizes[-1]["stored"] != [sh, sw]:
                sizes.append({"stored": [sh, sw],
                              "delivered": [int(v) for v in _hwc(stream).shape[:2]]})
            mx, my = measure_content_scale(stream)
            if mx is not None and my is not None:
                trace.reading(f"source {sh}×{sw}, bars every {px}/{py} px: delivered "
                              f"{sizes[-1]['delivered'][0]}×{sizes[-1]['delivered'][1]}, periods measured "
                              f"{mx:.1f}/{my:.1f} px → scale across ×{mx / px:.2f}, down ×{my / py:.2f}")
                probes.append((stream, px, py, sw / sh))
                # The same fixture, further items. One reading says what the
                # loader did to the item that was looked at; it does not say
                # that every item was treated that way.
                for i in range(CONTENT_ITEM_DRAWS):
                    try:
                        item = adapter.sample(loader, i)
                    except IndexError:
                        break
                    stream_i = item.gt if item.gt is not None else item.lq
                    if stream_i is not None:
                        by_item[f"{tag}:{i}"] = [(stream_i, px, py, sw / sh)]
                break
    res = check_content_scale(probes)
    # ``check_content_scale`` also returns a status, which is a verdict.
    # A profile describes; verdicts belong to the checks, so PASS/UNDECL must
    # not leak into it:
    # here the only distinction is whether the measurement was readable.
    note = _undeclared(res.message)
    per_item = check_content_scale_by_item(by_item) if by_item else None
    return {"behaviour": res.evidence.get("behaviour"),
            "sizes": sizes,
            "measurement": ("unreadable" if res.status == "SKIP"
                            else "observed"),
            "note": note, "evidence": res.evidence,
            "per_item": ({"behaviour": per_item.evidence.get("behaviour"),
                          "counts": per_item.evidence.get("counts"),
                          "items_read": per_item.evidence.get("items_read"),
                          "items_unreadable": per_item.evidence.get(
                              "items_unreadable"),
                          "note": _undeclared(per_item.message)}
                         if per_item is not None else
                         {"behaviour": None, "items_read": 0,
                          "note": "no item delivered a readable pattern"})}


def observe_window(adapter, workdir: Path,
                   draws: int = WINDOW_DRAWS, seed: int = PROBE_SEED) -> dict:
    """How many frames arrive, and whether the window moves between draws.

    The fixture writes a recoverable index into every frame, so the window a
    loader opened can be read back from what it delivered. A window that never
    moves is the shape of the seeded ``frozen_window`` defect, and
    saying so needs nothing declared.
    """
    seed_all(seed)
    make_index_encoded(workdir / "GT", n_frames=128)
    make_index_encoded(workdir / "LQ", n_frames=128)
    spec = LoaderSpec(gt_root=workdir / "GT", lq_root=workdir / "LQ",
                      num_frames=PROBE_FRAMES, seed=seed)
    loader = adapter.build(spec)
    windows = []
    import hashlib
    digest = hashlib.sha256()
    for i in range(draws):
        sample = adapter.sample(loader, i)
        # every delivered value of every draw, under the fixed seed
        for part in (sample.lq, sample.gt):
            if part is not None:
                digest.update(np.ascontiguousarray(np.asarray(part, dtype=np.float32)).tobytes())
        stream = sample.gt if sample.gt is not None else sample.lq
        a = np.asarray(stream)
        frames = a.shape[0] if a.ndim == 4 else 1
        ids = []
        for f in range(frames):
            idx = decode_index(a[f] if a.ndim == 4 else a)
            if idx is not None:
                ids.append(idx)
        windows.append(tuple(ids))
        trace.reading(f"draw {i + 1}: DDC read the frame numbers {ids} in the delivered frames")
    legible = [w for w in windows if w]
    if not legible:
        return {"frames": None,
                "note": "the delivered frames carry no recoverable index"}
    distinct = len(set(legible))
    n = len(legible[0])
    if n <= 1:
        detalle = "single image: there is no window to move"
        distinct_value = None
    elif distinct == 1:
        detalle = f"the same window in all {len(legible)} draws"
        distinct_value = distinct
    else:
        detalle = f"{distinct} distinct windows over {len(legible)} draws"
        distinct_value = distinct
    return {"frames": n, "draws": len(legible),
            "distinct_windows": distinct_value,
            # the number of every delivered frame, item by item
            "windows": [list(w) for w in windows],
            "digest": digest.hexdigest()[:16],
            "note": f"{n} frame(s) per item; {detalle}"}


def _fingerprint(adapter, loader, draws: int) -> str:
    import hashlib
    digest = hashlib.sha256()
    for i in range(draws):
        sample = adapter.sample(loader, i)
        for part in (sample.lq, sample.gt):
            if part is not None:
                digest.update(np.ascontiguousarray(np.asarray(part, dtype=np.float32)).tobytes())
    return digest.hexdigest()[:16]


def observe_repeat(adapter, workdir: Path, draws: int = WINDOW_DRAWS, seed: int = PROBE_SEED) -> dict:
    """Whether the loader delivers exactly the same items twice under the same seed.

    The loader is built twice on the frame-window fixture, the same seed set
    before each, and asked for the same items; the fingerprints of the two
    deliveries are compared. When they differ, the libraries known to keep a
    random generator of their own that the loader called (calls recorded) or
    loaded are named as the probable cause.
    """
    import sys
    from .seeding import UNCONTROLLED
    make_index_encoded(workdir / "GT", n_frames=128)
    make_index_encoded(workdir / "LQ", n_frames=128)
    spec = LoaderSpec(gt_root=workdir / "GT", lq_root=workdir / "LQ",
                      num_frames=PROBE_FRAMES, seed=seed)
    prints = []
    for run in (1, 2):
        seed_all(seed)
        loader = adapter.build(spec)
        prints.append(_fingerprint(adapter, loader, draws))
        trace.reading(f"run {run}: fingerprint of the {draws} items delivered: {prints[-1]}")
    same = prints[0] == prints[1]
    out = {"same": same, "draws": draws, "fingerprints": prints}
    if same:
        out["note"] = f"the same {draws} items asked for twice, with the same seed, came back identical"
        return out
    loaded = [lib for lib in sorted(UNCONTROLLED) if lib in sys.modules]
    out["libraries_loaded"] = loaded
    out["note"] = (f"the same {draws} items asked for twice, with the same seed, came back different: "
                   "something in the loader draws at random outside the generators DDC fixes")
    return out


def observe_input_source(adapter, workdir: Path) -> dict:
    """Whether the input is read from storage or manufactured from the target.

    The fixture writes a checkerboard low-quality stream that no degradation
    would produce. If it comes back, the loader read it; if it does not, the
    loader built its own input.
    """
    seed_all(PROBE_SEED)
    make_pair(workdir, n_frames=128, shape=(128, 128),
              gt_kind="flat", lq_kind="checker")
    spec = LoaderSpec(gt_root=workdir / "GT", lq_root=workdir / "LQ",
                      num_frames=PROBE_FRAMES, seed=PROBE_SEED,
                      use_precomputed_lq=True)
    loader = adapter.build(spec)
    scores = []
    has_target = None
    for i in range(INPUT_SOURCE_DRAWS):
        item = adapter.sample(loader, i)
        if item.lq is None:
            continue
        has_target = item.gt is not None
        scores.append(_checkerboard_score(item.lq))
        trace.reading(f"draw {i + 1}: share of pure black + pure white pixels in the input = "
                      f"{scores[-1]:.2f} ({'the stored checkerboard came back' if scores[-1] >= 0.8 else 'not the checkerboard'})")
    if not scores:
        return {"source": None, "note": "no comparable pair was delivered"}
    if not has_target:
        # A zero-reference loader has no target from which an alternative
        # input could be manufactured, so this two-source comparison does not
        # apply.  Do not turn one delivered stream into an inferred lineage.
        return {"source": "one stream; source not classified",
                "draws": len(scores),
                "checkerboard_scores": [round(v, 4) for v in scores],
                "note": "zero-reference: no target exists for the comparison"}
    votes = [score >= 0.80 for score in scores]
    reads = sum(votes)
    if reads not in (0, len(votes)):
        return {"source": "not decided",
                "draws": len(votes), "read_votes": reads,
                "checkerboard_scores": [round(v, 4) for v in scores],
                "note": (f"the stored checkerboard came back in {reads} of "
                         f"{len(votes)} "
                         "draws and not in the others, so this reading is not "
                         "settled for this subject")}
    read_all = bool(reads)
    return {"source": "reads a pre-rendered input" if read_all
            else "manufactures its input",
            "draws": len(votes), "read_votes": reads,
            "checkerboard_scores": [round(v, 4) for v in scores],
            "note": (f"the stored checkerboard was delivered in all "
                     f"{len(votes)} draws" if read_all
                     else "the stored checkerboard was delivered in none of "
                          f"{len(votes)} draws")}


#: Each part of the profile as a step of the trace: its title, and what DDC does in it.
STEP = {
    "streams": ("Profile · streams: what the model receives",
                "DDC writes a 512 × 512 fixture with pure 0 and 255 pixels and a different pattern in each "
                "channel, asks for one item and reads the shape, value range and channels of the input and "
                "the GT."),
    "operators": ("Profile · operations",
                  "DDC asks for 12 items while the functions named by the adapter (or, through the wizard, "
                  "every call of the project's code) are noted, and compares the orders."),
    "content": ("Profile · content scale",
                "DDC writes bars of known period at five proportions and four bar sizes, asks for items, "
                "measures the period of each axis in what comes back and divides it by the period drawn."),
    "window": ("Profile · frame window",
               "DDC writes a clip of 128 frames where every pixel of frame i is i, asks for 8 items of 5 "
               "frames and reads back the number of every delivered frame."),
    "repeat": ("Profile · same items twice",
               "DDC asks for the same 8 items twice, setting the same seed before each, and compares the "
               "fingerprints of the two deliveries."),
    "input_source": ("Profile · input source",
                     "DDC stores a checkerboard as the degraded input and a flat grey as the GT, asks for 8 "
                     "items and checks whether the checkerboard comes back (read) or not (made from the GT)."),
}


def describe_loader(adapter) -> dict:
    """The profile of one loader: streams, operators, content, window, source.

    Each part is observed on its own fixture. A part the loader cannot be
    observed for is recorded as such, with the reason, rather than dropped:
    what could not be seen is part of the description.
    """
    out = {"loader": getattr(adapter, "name", ""),
           "probe": {"seed": PROBE_SEED,
                     "requested_frames": PROBE_FRAMES,
                     "window_draws": WINDOW_DRAWS,
                     "operator_draws": OPERATOR_DRAWS,
                     "input_source_draws": INPUT_SOURCE_DRAWS,
                     "stream_fixture": "100 frames, {}x{} signature".format(*STREAM_FIXTURE),
                     "content_sources": ["x".join(map(str, s))
                                         for _, s in SCALE_PROBE_SOURCES]}}
    trace.attach(adapter)
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        for name, fn, sub in (("streams", observe_streams, "s"),
                              ("operators", observe_operators, "o"),
                              ("content", observe_content, "c"),
                              ("window", observe_window, "w"),
                              ("input_source", observe_input_source, "i"),
                              ("repeat", observe_repeat, "r")):
            trace.section(*STEP[name])
            try:
                out[name] = fn(adapter, base / sub)
            except Exception as exc:                              # noqa: BLE001
                first = str(exc).strip().splitlines()[:1]
                out[name] = {"note": f"not readable: {type(exc).__name__}"
                                     + (f": {first[0][:200]}" if first else "")}
            part = out[name]
            if isinstance(part, dict) and part.get("note"):
                trace.note(f"profile, {name}: {part['note']}")
    rep = out.get("repeat") or {}
    if rep.get("same") is False:
        from .seeding import UNCONTROLLED
        called = sorted({op.split(".")[0] for op in ((out.get("operators") or {}).get("operations") or {})
                         if op.split(".")[0] in UNCONTROLLED})
        rep["libraries_called"] = called
        cause = called or rep.get("libraries_loaded") or []
        if cause:
            rep["note"] += (f"; probable cause: {', '.join(cause)}, which keeps a random generator of its own, "
                            + ("called by the loader" if called else "loaded by the loader (its calls were not recorded)"))
            trace.note(f"profile, repeat: {rep['note']}")
    return out

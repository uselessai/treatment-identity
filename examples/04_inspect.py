"""Step 4: look at what the loader delivered, next to what DDC read from it.

    python examples/04_inspect.py                    # the toy project's loader
    python examples/04_inspect.py --mutant reshape   # one of the copies of 03_mutants.py

The profile reports numbers: which frames each item holds, whether the stored
input came back, how much each axis was scaled. This script runs the loader on
the same fixtures, with the same seeds, saves the delivered images as PNG, and
puts next to each image the value DDC reads from it with its own functions. A
person can then check every reading by eye, and compare it with the profile.

Writes examples/out/inspect[_<mutant>]/inspect.md and its images.
"""
import argparse
import importlib.util
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from toy_adapter import ToyAdapter                                            # noqa: E402
from treatment_identity.adapter import LoaderSpec                             # noqa: E402
from treatment_identity.checks import measure_content_orientation, measure_content_scale  # noqa: E402
from treatment_identity.fixtures import (SCALE_PROBE_SOURCES, decode_index,   # noqa: E402
                                         make_index_encoded, make_pair, make_scale_grid)
from treatment_identity.profile import _checkerboard_score, describe_loader   # noqa: E402
from treatment_identity.seeding import seed_all                               # noqa: E402

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--mutant", help="a copy written by 03_mutants.py, e.g. frozen_window")
args = ap.parse_args()

if args.mutant:
    path = HERE / "out" / "mutants" / args.mutant / "data.py"
    if not path.exists():
        sys.exit(f"{path} does not exist: run examples/03_mutants.py first")
    spec_ = importlib.util.spec_from_file_location("toy_data_mutant", path)
    module = importlib.util.module_from_spec(spec_)
    spec_.loader.exec_module(module)
    adapter = ToyAdapter(dataset_class=module.ClipDataset)
    out = HERE / "out" / f"inspect_{args.mutant}"
else:
    adapter = ToyAdapter()
    out = HERE / "out" / "inspect"
out.mkdir(parents=True, exist_ok=True)
work = Path(tempfile.mkdtemp(prefix="ddc_inspect_"))


def frames(stream):
    """A delivered stream as a list of uint8 (H, W, C) frames, values mapped to 0-255."""
    a = np.asarray(stream, dtype=np.float64)
    if a.ndim == 3:
        a = a[None]
    if a.shape[1] in (1, 2, 3) and a.shape[-1] not in (1, 2, 3):
        a = np.moveaxis(a, 1, -1)
    if a.max() <= 1.0 + 1e-6:
        a = (a + 1.0) * 127.5 if a.min() < -1e-6 else a * 255.0
    return [np.clip(f, 0, 255).astype(np.uint8) for f in a]


def save(name, img, zoom=1):
    if zoom != 1:
        img = cv2.resize(img, None, fx=zoom, fy=zoom, interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(str(out / name), img[..., ::-1] if img.ndim == 3 and img.shape[-1] == 3 else img)
    return name


profile = describe_loader(adapter)
md = [f"# What `{adapter.name}`{' [' + args.mutant + ']' if args.mutant else ''} delivered, and what DDC read\n",
      "Each section runs the loader on one DDC fixture, with the seed the profile uses, saves the delivered images "
      "and shows next to them the value DDC reads with its own functions. Images are only scaled for display; "
      "the numbers are read from the delivered arrays.\n"]

# ---- 1. frame window
seed_all(0)
make_index_encoded(work / "w" / "GT", n_frames=128)
make_index_encoded(work / "w" / "LQ", n_frames=128)
loader = adapter.build(LoaderSpec(gt_root=work / "w" / "GT", lq_root=work / "w" / "LQ", num_frames=5, seed=0))
md += ["## 1. Frame window\n",
       "Fixture: a clip of 128 frames where every pixel of frame *i* has value *i* (shown here 2x brighter). "
       "DDC reads each delivered frame back to its number.\n",
       "| Draw | Delivered ground-truth frames | Frame numbers DDC reads |", "|---|---|---|"]
windows = []
for i in range(8):
    fs = frames(adapter.sample(loader, i).gt)
    ids = [decode_index(f) for f in fs]
    windows.append(tuple(ids))
    sep = np.zeros((fs[0].shape[0], 3, 3), np.uint8)
    sep[..., 0] = 220                                  # a red line between frames
    parts = []
    for f in fs:
        parts += [np.clip(f.astype(np.int32) * 2, 0, 255).astype(np.uint8), sep]
    strip = np.concatenate(parts[:-1], axis=1)
    md.append(f"| {i + 1} | ![draw {i + 1}]({save(f'window_{i}.png', strip, 2)}) | `{ids}` |")
md += [f"\nDistinct windows in 8 draws: **{len(set(windows))}**. The profile says: *{profile['window'].get('note')}*.\n"]

# ---- 2. input source
seed_all(0)
make_pair(work / "i", n_frames=128, shape=(128, 128), gt_kind="flat", lq_kind="checker")
loader = adapter.build(LoaderSpec(gt_root=work / "i" / "GT", lq_root=work / "i" / "LQ", num_frames=5, seed=0,
                                  use_precomputed_lq=True))
stored_lq = cv2.imread(str(sorted((work / "i" / "LQ").rglob("*.png"))[0]))[..., ::-1]
stored_gt = cv2.imread(str(sorted((work / "i" / "GT").rglob("*.png"))[0]))[..., ::-1]
scores, first = [], None
for i in range(8):
    s = adapter.sample(loader, i)
    scores.append(round(_checkerboard_score(s.lq), 3))
    first = first if first is not None else frames(s.lq)[0]
md += ["## 2. Input source: read from disk, or made by the loader?\n",
       "Fixture: a checkerboard stored as the degraded input, a flat grey stored as the ground truth. No degradation "
       "of the grey can produce the checkerboard, so if it comes back, the loader read the stored input.\n",
       "| Stored input | Stored ground truth | Input delivered (draw 1) |", "|---|---|---|",
       f"| ![]({save('input_stored_lq.png', stored_lq)}) | ![]({save('input_stored_gt.png', stored_gt)}) | "
       f"![]({save('input_delivered.png', first)}) |",
       f"\nCheckerboard score DDC reads in each of the 8 draws (share of pure black plus pure white pixels; "
       f"1 = the checkerboard came back): `{scores}`. The profile says: *{profile['input_source'].get('note')}*.\n"]

# ---- 3. content scale
md += ["## 3. Content scale: crop, rescale, reshape or turn?\n",
       "Fixture: bars that repeat with a known period across and down, drawn at five proportions and four bar sizes "
       "(6/10, 12/20, 24/40 and 40/60 pixels). As the profile does, the smallest size whose pattern can be measured "
       "in the delivery is used. DDC divides the period it measures by the one drawn: 1 and 1 is a crop, equal "
       "values a rescale, different values a reshape.\n",
       "| Stored (H × W) | Stored | Delivered | Delivered (H × W) | Bars used | Scale across | Scale down | Turned | Profile reading |",
       "|---|---|---|---|---|---|---|---|---|"]
readings = (profile["content"].get("evidence") or {}).get("readings") or []
k = 0
for tag, (h, w) in SCALE_PROBE_SOURCES:
    row = None
    for px, py in ((6, 10), (12, 20), (24, 40), (40, 60)):
        d = work / "c" / f"{tag}_{px}"
        for side in ("GT", "LQ"):
            make_scale_grid(d / side, n_frames=100, shape=(h, w), period_x=px, period_y=py)
        seed_all(0)
        loader = adapter.build(LoaderSpec(gt_root=d / "GT", lq_root=d / "LQ", num_frames=5, seed=0))
        stream = adapter.sample(loader, 0).gt
        mx, my = measure_content_scale(stream)
        if mx is None or my is None:
            continue
        f = frames(stream)[0]
        r = measure_content_orientation(stream, px, py) or {"scale_x": mx / px, "scale_y": my / py}
        stored = cv2.imread(str(sorted((d / "GT").rglob("*.png"))[0]))[..., ::-1]
        thumb = cv2.resize(stored, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
        prof = readings[k] if k < len(readings) else {}
        k += 1
        row = (f"| {h} × {w} | ![]({save(f'content_{tag}_stored.png', thumb)}) | "
               f"![]({save(f'content_{tag}_delivered.png', f)}) | {f.shape[0]} × {f.shape[1]} | {px} / {py} px | "
               f"{r['scale_x']:.2f} | {r['scale_y']:.2f} | {abs(r.get('rotation_deg', 0)):.0f}° | "
               f"{prof.get('scale_x', '?')} / {prof.get('scale_y', '?')} |")
        break
    md.append(row or f"| {h} × {w} | | | | none readable | | | | |")
md.append(f"\nThe profile says: **{profile['content'].get('behaviour')}**, *{profile['content'].get('note')}*.\n")

# ---- 4. values and channels
seed_all(0)
make_pair(work / "s", n_frames=100, shape=(512, 512), gt_kind="signature", lq_kind="signature")
loader = adapter.build(LoaderSpec(gt_root=work / "s" / "GT", lq_root=work / "s" / "LQ", num_frames=5, seed=0))
raw = np.asarray(adapter.sample(loader, 0).gt, dtype=np.float64)
f = frames(raw)[0]
chans = [f[..., k] for k in range(f.shape[-1])]
diffs = [float(np.abs(chans[a].astype(float) - chans[b].astype(float)).mean())
         for a in range(len(chans)) for b in range(a + 1, len(chans))]
md += ["## 4. Values and channels\n",
       "Fixture: every crop holds pure 0 and pure 255 pixels, and each channel carries its own pattern. The range is "
       "read on the raw delivered values; the channels are compared pairwise.\n",
       "| Delivered ground truth | " + " | ".join(f"Channel {k + 1}" for k in range(len(chans))) + " |",
       "|---" * (len(chans) + 1) + "|",
       f"| ![]({save('stream_delivered.png', f)}) | " + " | ".join(
           f"![]({save(f'stream_channel_{k + 1}.png', c)})" for k, c in enumerate(chans)) + " |",
       f"\nRaw values delivered: from **{raw.min():g}** to **{raw.max():g}**. Mean difference between channels "
       f"(0-255 scale): `{[round(x, 1) for x in diffs]}` (0 = identical channels). "
       f"The profile says: `{profile['streams']['gt']}`.\n"]

(out / "inspect.md").write_text("\n".join(md) + "\n")
print(f"wrote {out.relative_to(HERE)}/inspect.md and {len(list(out.glob('*.png')))} images")

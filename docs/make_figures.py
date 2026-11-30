"""The figures of docs/HOW_IT_WORKS.md: each fixture as DDC writes it, and what DDC reads back.

Every fixture is drawn by treatment_identity.fixtures and every number under a
figure is measured by DDC's own functions (decode_index, _checkerboard_score,
measure_content_orientation). What the "loader" does in each panel (crop,
degrade, divide by 255...) is an example operation made here.

    python docs/make_figures.py
"""
import sys
import tempfile
from pathlib import Path

import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from treatment_identity import fixtures as fx                                  # noqa: E402
from treatment_identity.checks import (measure_content_orientation,            # noqa: E402
                                       measure_content_scale)
from treatment_identity.fixtures import decode_index                           # noqa: E402
from treatment_identity.profile import _checkerboard_score                     # noqa: E402

OUT = Path(__file__).resolve().parent / "img"
OUT.mkdir(exist_ok=True)
plt.rcParams.update({"font.size": 11, "axes.titlesize": 12, "font.family": "DejaVu Sans"})
AZUL, ROJO, VERDE = "#0f6e6a", "#b3261e", "#1f7a3d"


def rgb(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2RGB) if img.ndim == 3 else img


def panel(ax, img, title=None, cap=None, grey=False, vmax=255, color=None):
    ax.imshow(rgb(img), cmap="gray" if grey else None, vmin=0, vmax=vmax, interpolation="nearest")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color(color or "#999"); s.set_linewidth(2.5 if color else 1)
    if title:
        ax.set_title(title, color=color or "black", fontweight="bold" if color else "normal")
    if cap:
        ax.set_xlabel(cap, fontsize=10.5)


def guarda(fig, nombre):
    fig.savefig(OUT / nombre, dpi=110, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", OUT / nombre)


def lee(d, i=0):
    return cv2.imread(str(sorted(Path(d).rglob("*.png"))[i]))


with tempfile.TemporaryDirectory() as tmp:
    t = Path(tmp)
    fx.make_pair(t / "par", n_frames=1, shape=(128, 128), gt_kind="flat", lq_kind="checker")
    damero, gris = lee(t / "par/LQ"), lee(t / "par/GT")
    fx.make_index_encoded(t / "idx", n_frames=100, shape=(64, 64))
    idx = [lee(t / "idx", i) for i in range(100)]
    fx.make_content_signature(t / "sig", n_frames=1, shape=(128, 128))
    sig = lee(t / "sig")
    PX, PY = 24, 40
    fuentes = {}
    for etiqueta, forma in (("16:9", (480, 854)), ("4:3", (480, 640)), ("1:1", (480, 480)),
                            ("3:4", (640, 480)), ("9:16", (854, 480))):
        fx.make_scale_grid(t / f"g{etiqueta.replace(':', '')}", n_frames=1, shape=forma, period_x=PX, period_y=PY)
        fuentes[etiqueta] = lee(t / f"g{etiqueta.replace(':', '')}")

# ---------------------------------------------------------------- 1. stored input
fig, ax = plt.subplots(1, 2, figsize=(7.6, 4.1))
panel(ax[0], damero, "Folder of degraded INPUTS (LQ)", "DDC writes a checkerboard\n(pure black and white)")
panel(ax[1], gris, "Folder of the GROUND TRUTH (GT)", "DDC writes a flat grey\n(every pixel at 128)")
guarda(fig, "1a_input_fixture.png")

rng = np.random.default_rng(0)
fabricada = cv2.GaussianBlur(gris, (7, 7), 2).astype(np.float64) + rng.normal(0, 12, gris.shape)
fabricada = np.clip(fabricada, 0, 255).astype(np.uint8)
ok, buf = cv2.imencode(".jpg", fabricada, [cv2.IMWRITE_JPEG_QUALITY, 40])
fabricada = cv2.imdecode(buf, cv2.IMREAD_COLOR)
s_lee, s_fab = _checkerboard_score(damero), _checkerboard_score(fabricada)
fig, ax = plt.subplots(1, 2, figsize=(7.2, 4.6), layout="constrained")
panel(ax[0], damero, "Case A: reads the stored input", f"the checkerboard comes out\ncheckerboard score {s_lee:.2f}\n→ uses your degraded images", color=VERDE)
panel(ax[1], fabricada, "Case B: makes its own", f"the grey comes out, degraded\ncheckerboard score {s_fab:.2f}\n→ degrades the GT itself", color=ROJO)
fig.suptitle("The degraded input the loader returns", fontweight="bold")
guarda(fig, "1b_input_outcomes.png")

# ---------------------------------------------------------------- 2. frame window
muestra = [0, 10, 20, 30, 40, 50, 60, 70, 80, 99]
fig = plt.figure(figsize=(11, 3.9))
gs = fig.add_gridspec(1, 2, width_ratios=[4.2, 1], wspace=0.08)
izq = gs[0].subgridspec(2, 5, hspace=0.5, wspace=0.1)
for k, i in enumerate(muestra):
    a = fig.add_subplot(izq[k // 5, k % 5])
    panel(a, idx[i][..., 0], f"frame {i}", f"pixels = {i}", grey=True, vmax=110)
der = fig.add_subplot(gs[1])
zoom = idx[50][:16, :16, 0]
der.imshow(zoom, cmap="gray", vmin=0, vmax=255, interpolation="nearest")
der.set_xticks([]); der.set_yticks([])
der.annotate("pixel at 0", xy=(0, 0), xytext=(4, 6), color=ROJO, fontsize=10.5, fontweight="bold",
             arrowprops=dict(arrowstyle="->", color=ROJO, lw=1.6))
der.annotate("pixel at 255", xy=(1, 0), xytext=(5, 11), color=ROJO, fontsize=10.5, fontweight="bold",
             arrowprops=dict(arrowstyle="->", color=ROJO, lw=1.6))
der.set_title("frame 50, zoomed\n(one 16×16 px tile)")
der.set_xlabel("every other pixel = 50", fontsize=10.5)
fig.suptitle("A clip of 100 frames (10 shown; brightened so that they can be told apart)", y=1.03)
guarda(fig, "2a_window_fixture.png")

for nombre, titulo, inicios, col in (("2b_window_moves.png", "Loader whose window MOVES", [12, 47, 80], VERDE),
                                     ("2c_window_fixed.png", "Loader with a FIXED window", [0, 0, 0], ROJO)):
    fig, ax = plt.subplots(3, 5, figsize=(8.6, 5.6), layout="constrained")
    for d, ini in enumerate(inicios):
        for k in range(5):
            frame = idx[ini + k]
            panel(ax[d, k], frame[..., 0], None, f"DDC reads: {decode_index(frame)}", grey=True, vmax=110, color=col)
        ax[d, 0].set_ylabel(f"draw {d + 1}", fontsize=11, rotation=0, ha="right", va="center", labelpad=10)
    fig.suptitle(titulo + " (5 frames per item)", color=col, fontweight="bold", fontsize=13)
    guarda(fig, nombre)

# ---------------------------------------------------------------- 3. values and channels
fig, ax = plt.subplots(2, 3, figsize=(9.6, 7.4), layout="constrained")
panel(ax[0, 0], sig, "The fixture (colour)", "128×128 px")
panel(ax[0, 1], sig[:12, :12], "12×12 px, zoomed", "1-px columns at 0 and 255\nin all three channels")
ax[0, 2].axis("off")
for k, (nombre, desc) in enumerate((("channel 1", "squares of 0 and 255"), ("channel 2", "squares of 192 and 32\n(opposite to channel 1)"),
                                    ("channel 3", "stripes of 64 and 224"))):
    panel(ax[1, k], sig[..., k], nombre, desc, grey=True)       # channel k of the file, as DDC writes it
guarda(fig, "3a_channels_fixture.png")

f = sig.astype(np.float64)
casos = [("Correct", f, "0 – 255", VERDE),
         ("Divided by 255", f / 255.0, "0 – 1", ROJO),
         ("Channels collapsed", np.repeat(f.mean(axis=2, keepdims=True), 3, axis=2), None, ROJO)]
fig, ax = plt.subplots(1, 3, figsize=(11.5, 5.0), layout="constrained")
for a, (nombre, arr, _, col) in zip(ax, casos):
    lo, hi = arr.min(), arr.max()
    escala = 255.0 / hi if hi <= 1.0 + 1e-9 else 1.0
    vista = np.clip(arr * escala, 0, 255).astype(np.uint8)
    d = [np.abs(arr[..., i] - arr[..., j]).mean() * escala for i, j in ((0, 1), (0, 2), (1, 2))]
    distintos = "yes" if min(d) > 1 else "NO"
    panel(a, vista, nombre, f"values from {lo:g} to {hi:g}\nchannels different? {distintos}\n"
                            f"(difference between channels: {min(d):.0f}–{max(d):.0f})", color=col)
fig.suptitle("What the loader returns, and what DDC reads in the numbers", fontweight="bold")
guarda(fig, "3b_channels_outcomes.png")

# ---------------------------------------------------------------- 4. content scale
g = fuentes["16:9"]
fig = plt.figure(figsize=(12, 4.2))
gs = fig.add_gridspec(1, 2, width_ratios=[1.75, 1], wspace=0.12)
a = fig.add_subplot(gs[0])
panel(a, g, "The 16:9 fixture (854×480 px)", "vertical (green) and horizontal (purple) bars")
z = fig.add_subplot(gs[1])
z.imshow(rgb(g[:120, :96]), interpolation="nearest")
z.set_xticks([]); z.set_yticks([])
z.annotate("", xy=(PX - 0.5, 125), xytext=(-0.5, 125), annotation_clip=False,
           arrowprops=dict(arrowstyle="<->", color=ROJO, lw=2))
z.text(PX / 2, 129, f"{PX} px", color=ROJO, ha="center", va="top", fontweight="bold")
z.annotate("", xy=(98, PY - 0.5), xytext=(98, -0.5), annotation_clip=False,
           arrowprops=dict(arrowstyle="<->", color=ROJO, lw=2))
z.text(101, PY / 2, f"{PY} px", color=ROJO, va="center", fontweight="bold")
z.set_title("zoomed: the pattern repeats\nevery 24 px across and every 40 px down")
guarda(fig, "4a_scale_fixture.png")

fig, ax = plt.subplots(1, 5, figsize=(12, 3.3), gridspec_kw={"width_ratios": [854, 640, 480, 480, 480]})
for a, (et, img) in zip(ax, fuentes.items()):
    a.imshow(rgb(img), interpolation="nearest")
    a.set_xticks([]); a.set_yticks([])
    a.set_title(et); a.set_xlabel(f"{img.shape[1]}×{img.shape[0]}", fontsize=10.5)
guarda(fig, "4a2_five_shapes.png")


def lectura(img):
    o = measure_content_orientation(img, PX, PY)
    if o is None:
        px, py = measure_content_scale(img)
        o = {"rotation_deg": 0.0, "scale_x": px / PX, "scale_y": py / PY}
    return o


ops = [("Crop", g[:256, :256], VERDE),
       ("Rescale", cv2.resize(g, (455, 256), interpolation=cv2.INTER_AREA), VERDE),
       ("Reshape", cv2.resize(g, (256, 256), interpolation=cv2.INTER_AREA), ROJO),
       ("Turn", cv2.rotate(g[:256, :256], cv2.ROTATE_90_CLOCKWISE), AZUL)]
fig, ax = plt.subplots(1, 4, figsize=(12, 3.9), gridspec_kw={"width_ratios": [256, 455, 256, 256]}, layout="constrained")
for a, (nombre, img, col) in zip(ax, ops):
    r = lectura(img)
    cap = (f"delivered {img.shape[1]}×{img.shape[0]}\nacross ×{r['scale_x']:.2f}   down ×{r['scale_y']:.2f}")
    if abs(r["rotation_deg"]) > 1:
        cap += f"\nturned {abs(r['rotation_deg']):.0f}°"
    panel(a, img, nombre, cap, color=col)
fig.suptitle("What a loader may return from the 16:9 fixture, and the factors DDC measures", fontweight="bold")
guarda(fig, "4b_scale_outcomes.png")

cuad = cv2.resize(fuentes["1:1"], (256, 256), interpolation=cv2.INTER_AREA)
anch = cv2.resize(g, (256, 256), interpolation=cv2.INTER_AREA)
fig, ax = plt.subplots(1, 2, figsize=(7.4, 4.6), layout="constrained")
for a, (nombre, img, col) in zip(ax, (("1:1 source → 256×256", cuad, VERDE), ("16:9 source → 256×256", anch, ROJO))):
    r = lectura(img)
    dif = abs(r["scale_x"] - r["scale_y"]) / max(r["scale_x"], r["scale_y"])
    panel(a, img, nombre, f"across ×{r['scale_x']:.2f}   down ×{r['scale_y']:.2f}\n"
                          f"difference between axes: {100 * dif:.0f} %", color=col)
fig.suptitle("The SAME loader (forces everything to 256×256) on two sources", fontweight="bold")
guarda(fig, "4c_why_five_shapes.png")

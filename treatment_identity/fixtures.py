"""Synthetic fixtures whose content makes a delivery divergence unmistakable.

Every fixture is designed so that the failure mode it targets produces a value
that cannot be confused with a plausible result: a checkerboard that no
degradation of a flat field could produce, or an anchored micro-pattern that
encodes its own frame index.

All fixtures are written to disk as 8-bit PNG clips laid out the way film
restoration loaders expect::

    root/
      clip_000/
        00000000.png
        00000001.png
        ...

CPU only; a full fixture is a few hundred kilobytes.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import cv2
import numpy as np

from . import trace

__all__ = [
    "FixtureClip",
    "make_flat_gt",
    "make_checkerboard_lq",
    "make_content_signature",
    "make_index_encoded",
    "decode_index",
    "make_pair",
]

# Frame value reserved for the flat ground truth. Chosen mid-range so that a
# degradation of it stays far from the checkerboard extremes.
FLAT_VALUE = 128

# Checkerboard uses the extremes: no blur/noise/JPEG chain applied to a flat
# field can produce this bimodal histogram.
CHECKER_LO, CHECKER_HI = 0, 255


class FixtureClip:
    """A written-out clip plus the metadata needed to assert on it."""

    def __init__(self, root: Path, name: str, n_frames: int, shape: tuple[int, int]):
        self.root = Path(root)
        self.name = name
        self.n_frames = n_frames
        self.shape = shape

    @property
    def path(self) -> Path:
        return self.root / self.name

    def frame_path(self, i: int) -> Path:
        return self.path / f"{i:08d}.png"

    def read(self, i: int) -> np.ndarray:
        img = cv2.imread(str(self.frame_path(i)))
        if img is None:
            raise FileNotFoundError(self.frame_path(i))
        return img


def _write_clip(root: Path, name: str, frames: list[np.ndarray], kind: str = "") -> FixtureClip:
    d = Path(root) / name
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    for i, f in enumerate(frames):
        cv2.imwrite(str(d / f"{i:08d}.png"), f)
    h, w = frames[0].shape[:2]
    trace.fixture(kind or "clip", d, frames)
    return FixtureClip(root, name, len(frames), (h, w))


def make_flat_gt(root: Path, name: str = "clip_000", n_frames: int = 16,
                 shape: tuple[int, int] = (64, 64), value: int = FLAT_VALUE) -> FixtureClip:
    """A constant grey clip. Any structure in a delivered tensor came from elsewhere."""
    h, w = shape
    frames = [np.full((h, w, 3), value, np.uint8) for _ in range(n_frames)]
    return _write_clip(root, name, frames, "flat grey ground-truth")


def make_checkerboard_lq(root: Path, name: str = "clip_000", n_frames: int = 16,
                         shape: tuple[int, int] = (64, 64), cell: int = 8) -> FixtureClip:
    """A high-contrast checkerboard.

    Delivered as the low-quality stream, it answers one question with no
    ambiguity: did the loader open the pre-computed input, or did it generate
    its own from the target?
    """
    h, w = shape
    yy, xx = np.mgrid[0:h, 0:w]
    board = np.where(((yy // cell) + (xx // cell)) % 2 == 0, CHECKER_HI, CHECKER_LO)
    frames = [np.dstack([board.astype(np.uint8)] * 3) for _ in range(n_frames)]
    return _write_clip(root, name, frames, "checkerboard input")


def make_content_signature(root: Path, name: str = "clip_000",
                           n_frames: int = 16,
                           shape: tuple[int, int] = (64, 64)) -> FixtureClip:
    """A tiled colour fixture carrying range and channel-content anchors.

    Channel 0 contains the numerical extrema 0 and 255, channel 1 alternates
    32 and 192 on the opposite checker phase, and channel 2 uses orthogonal
    64/224 stripes.  A four-pixel micro-pattern also supplies all-zero and
    all-255 anchors, so a colour collapse does not accidentally become a range
    failure. Consequently every ordinary crop contains both range anchors and
    three distinguishable channel signatures.  A uniform
    colour-to-luminance conversion followed by channel replication destroys
    the signatures, while a silent ``/255`` changes the anchors.

    The fixture identifies these two basic content transformations only.  It
    does not make a claim about the semantic correctness of real images.
    """
    h, w = shape
    yy, xx = np.mgrid[0:h, 0:w]
    cell = max(2, min(h, w) // 8)
    checker = ((yy // cell) + (xx // cell)) % 2
    stripes = (xx // cell) % 2
    c0 = np.where(checker == 0, 0, 255)
    c1 = np.where(checker == 0, 192, 32)
    c2 = np.where(stripes == 0, 64, 224)
    signature = np.stack([c0, c1, c2], axis=-1).astype(np.uint8)
    micro = (yy * w + xx) % 4
    signature[micro == 0] = 0
    signature[micro == 1] = 255
    frames = [signature.copy() for _ in range(n_frames)]
    return _write_clip(root, name, frames, "channel-signature (pure 0 and 255, one pattern per channel)")


def make_index_encoded(root: Path, name: str = "clip_000", n_frames: int = 32,
                       shape: tuple[int, int] = (64, 64)) -> FixtureClip:
    """A clip whose frames carry crop-stable, scale-unambiguous indices.

    Most pixels in frame *i* equal *i*. A repeated 16x16 micro-tile also carries
    zero and 255 anchors. The anchors make a raw floating-point frame at level
    one distinguishable from a frame normalised to ``[0, 1]`` and survive any
    crop at least 16 pixels wide and high. The anchors occupy less than one per
    cent of the image, so ordinary 3x3 target transforms do not move the median
    that carries the index.
    """
    if n_frames > 256:
        raise ValueError("index encoding needs n_frames <= 256")
    h, w = shape
    frames = []
    for i in range(n_frames):
        tile = np.full((16, 16, 3), i, dtype=np.uint8)
        tile[0, 0, :] = 0
        tile[0, 1, :] = 255
        frame = np.tile(tile, ((h + 15) // 16, (w + 15) // 16, 1))[:h, :w]
        frames.append(frame)
    return _write_clip(root, name, frames, "frame-index (every pixel of frame i is i)")


def decode_index(frame: np.ndarray, tol: float = 2.0) -> int | None:
    """Recover the frame index written by :func:`make_index_encoded`.

    Accepts level-unit arrays and float tensors in ``[0,1]`` or ``[-1,1]``.
    The zero/255 anchors written by :func:`make_index_encoded` identify the
    numerical convention without relying on dtype or on the frame index.
    Returns ``None`` when the expected three-level signature is not retained.
    """
    raw = np.asarray(frame)
    a = raw.astype(np.float64)
    if a.ndim == 4:
        a = a[0]
    if a.ndim == 3 and a.shape[0] in (1, 3) and a.shape[-1] not in (1, 3):
        a = np.moveaxis(a, 0, -1)  # CHW -> HWC
    # The anchors remove the ambiguity between a raw float frame at level one
    # and a frame normalised to [0,1]. A legacy flat fixture remains readable,
    # but all fixtures manufactured by this package take the anchored path.
    if np.issubdtype(raw.dtype, np.floating):
        amax, amin = float(a.max()), float(a.min())
        if amax <= 1.0 + 1e-6 and amin >= -1e-6:
            a = a * 255.0
        elif amax <= 1.0 + 1e-6 and amin >= -1.0 - 1e-6:
            a = (a + 1.0) * 127.5

    flat = a.reshape(-1)
    anchored = bool(np.any(np.abs(flat) <= tol) and
                    np.any(np.abs(flat - 255.0) <= tol))
    if not anchored and float(a.std()) <= tol:
        return int(round(float(a.mean())))

    index = int(round(float(np.median(flat))))
    if not 0 <= index <= 255:
        return None
    distance = np.minimum.reduce((np.abs(flat), np.abs(flat - 255.0),
                                  np.abs(flat - index)))
    if anchored and float(np.mean(distance <= tol)) >= 0.98:
        return index
    # An interpolating loader (a fixed-size resize) blends the one-pixel
    # anchors into their neighbours, so the three-level signature is no longer
    # pure even though the index level still dominates the frame. Accept the
    # frame when the index holds most of it and a trace of the 255 anchor (or,
    # for a bright index, of the 0 anchor) survives well away from the index;
    # an arbitrary picture does neither.
    dominant = float(np.mean(np.abs(flat - index) <= tol)) >= 0.80
    trace = (bool(np.any(flat >= index + 30.0)) if index <= 200
             else bool(np.any(flat <= index - 30.0)))
    return index if dominant and trace else None


def make_pair(root: Path, *, n_frames: int = 32, shape: tuple[int, int] = (64, 64),
              gt_kind: str = "flat", lq_kind: str = "checker",
              clip: str = "clip_000") -> tuple[FixtureClip, FixtureClip]:
    """Write a matched GT/LQ fixture pair under ``root/GT`` and ``root/LQ``."""
    root = Path(root)
    builders = {
        "flat": make_flat_gt,
        "checker": make_checkerboard_lq,
        "signature": make_content_signature,
        "index": make_index_encoded,
    }
    gt = builders[gt_kind](root / "GT", clip, n_frames, shape)
    lq = builders[lq_kind](root / "LQ", clip, n_frames, shape)
    return gt, lq


#: Source shapes (height, width) the content probes are drawn at: wide and
#: standard landscape, square, and the two portrait formats. The size of a
#: reshape depends on the source, so only its presence across these says
#: something about the loader; a square source alone cannot show a loader that
#: forces every picture into a square, and portrait sources catch the policies
#: written with landscape pictures in mind (fix the width, crop the height).
SCALE_PROBE_SOURCES = (("w169", (480, 854)), ("w43", (480, 640)), ("w11", (480, 480)),
                       ("w34", (640, 480)), ("w916", (854, 480)))


def make_scale_grid(root: Path, name: str = "clip_000", n_frames: int = 8,
                    shape: tuple[int, int] = (480, 854),
                    period_x: int = 16, period_y: int = 24) -> FixtureClip:
    """A clip whose two axes carry different known spatial periods.

    A crop keeps both periods; a resize scales each one by that axis's factor.
    Giving the axes different periods is what makes them separable after
    delivery, so an anisotropic resize --- one that changes the aspect ratio of
    the content rather than of the tensor --- can be measured rather than
    inferred. The default shape is 16:9, because a square source cannot show an
    aspect change at all.

    The vertical-axis bars are on for a third of their period and the
    horizontal ones for half, so the two axes also differ in waveform: only
    the vertical one has a second harmonic. The pattern is binary, so any
    pointwise colour conversion keeps that difference, and a rotated delivery
    can be told from a reshaped one even after colour is gone.
    """
    # A bar is period/2 wide, so an odd period would produce a pattern whose
    # true period is period-1 and every scale would be read against a number the
    # fixture never drew. Both periods are snapped to even and the effective
    # value is what the clip reports.
    period_x = max(4, 2 * (int(period_x) // 2))
    period_y = max(4, 2 * (int(period_y) // 2))
    h, w = shape
    yy, xx = np.mgrid[0:h, 0:w]
    bars_x = ((xx // (period_x // 2)) % 2) * 255
    bars_y = ((yy % period_y) < max(1, round(period_y / 3))) * 255
    frame = np.stack([bars_x, bars_y, (bars_x + bars_y) // 2],
                     axis=-1).astype(np.uint8)
    frames = [frame.copy() for _ in range(n_frames)]
    clip = _write_clip(root, name, frames, f"content-scale (bars every {period_x} px across, {period_y} px down)")
    clip.period_x = period_x            # type: ignore[attr-defined]
    clip.period_y = period_y            # type: ignore[attr-defined]
    return clip


def make_scale_mixed(root: Path, *,
                     shapes: tuple[tuple[int, int], ...] = ((480, 854), (480, 640),
                                                            (240, 427), (180, 240)),
                     n_frames: int = 8, period_x: int = 32, period_y: int = 20,
                     prefix: str = "clip") -> list[FixtureClip]:
    """A dataset whose items differ in size and proportion.

    :func:`make_scale_grid` writes one clip, so every item built from it carries
    the same source shape. A loader whose behaviour depends on the picture ---
    crop what is already larger than the patch, resize what is not --- then does
    one single thing to the whole fixture and reads as uniform whichever item is
    observed. This writes one clip per shape, so that a per-item reading can
    separate a loader that does one thing from one that does several.

    The periods are the same in every clip, which is what keeps the deliveries
    comparable: a difference between items then comes from the loader and not
    from the fixture. Frames within a clip share a shape, so loaders that stack
    a temporal window into one array still work; the shapes vary between items.

    Defaults are chosen so the pattern survives delivery at both ends of the
    range. The binding case is the widest source reduced to a square patch: a
    32-pixel period in an 854-pixel-wide source arrives at 9.5 pixels in a
    256-pixel patch, above the six the period estimator requires. A finer
    pattern is unreadable there, and such an item is counted as unread rather
    than counted as agreeing with the others.
    """
    return [make_scale_grid(root, f"{prefix}_{i:03d}", n_frames=n_frames,
                            shape=shape, period_x=period_x, period_y=period_y)
            for i, shape in enumerate(shapes)]

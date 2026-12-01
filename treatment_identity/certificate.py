"""The treatment certificate.

A configuration file records what a run was *asked* to do. The certificate
records bounded observations at declared boundaries: which branch executed, which
bytes were returned, how many frames were reachable, which operators ran and in
what order, and whether every protocol check passed. Geometry evidence describes
the separate evaluation boundary. The certificate complements the configuration;
it neither replaces it nor proves optimisation correctness.
"""

from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, TypedDict

from .checks import CheckResult
from .schema import validate_certificate

SCHEMA_VERSION = "treatment-certificate/1.3"

__all__ = [
    "Certificate",
    "GateRecord",
    "GeometryEvidence",
    "SCHEMA_VERSION",
    "ValueRangeEvidence",
    "environment_fingerprint",
    "file_sha256",
]


class ValueRangeEvidence(TypedDict, total=False):
    """Observed numeric ranges, or an explanation when probing failed."""

    gt: list[float]
    lq: list[float]
    note: str
    error: str


class GeometryEvidence(TypedDict):
    """Declared and delivered ``[height, width]`` plus evidence provenance."""

    declared: list[int]
    delivered: list[int]
    source: str | None


class GateRecord(TypedDict):
    """Serialised result of one protocol check."""

    gate: str
    status: str
    message: str
    evidence: dict[str, Any]


def file_sha256(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _git_commit(repo: str | Path) -> str | None:
    try:
        out = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"],
                             capture_output=True, text=True, timeout=10)
        return out.stdout.strip() or None
    except Exception:
        return None


def _git_dirty(repo: str | Path) -> bool | None:
    """Is the checkout modified, ignoring bytecode the audit itself produced?

    Importing a repository's modules writes ``__pycache__``, which would mark
    every audited clone dirty and make the flag useless exactly where it is
    supposed to be informative.
    """
    try:
        out = subprocess.run(["git", "-C", str(repo), "status", "--porcelain"],
                             capture_output=True, text=True, timeout=10)
    except Exception:
        return None
    for line in out.stdout.splitlines():
        path = line[3:].strip().strip('"')
        if path.endswith((".pyc", ".pyo")) or "__pycache__" in path:
            continue
        if path:
            return True
    return False


def environment_fingerprint(packages: tuple[str, ...] = (
        "numpy", "torch", "torchvision", "opencv-python", "albumentations",
        "scipy", "Pillow", "scikit-image")) -> dict[str, Any]:
    """Record the versions that change semantics, not just the ones that exist."""
    import importlib.metadata as md
    versions: dict[str, str | None] = {}
    for p in packages:
        try:
            versions[p] = md.version(p)
        except Exception:
            versions[p] = None
    # cv2/albumentations often import under a different name than they ship as
    for mod, key in (("cv2", "opencv-python"), ("albumentations", "albumentations")):
        if versions.get(key) is None:
            try:
                versions[key] = __import__(mod).__version__
            except Exception:
                pass
    versions["treatment-identity"] = ddc_version()
    return {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "packages": versions,
    }


def command_line() -> str | None:
    """The command that is running, as a person would type it again."""
    import os
    import shlex
    if not sys.argv or not sys.argv[0]:
        return None
    first = Path(sys.argv[0])
    package = Path(__file__).resolve().parent
    try:
        resolved = first.resolve()
    except OSError:
        resolved = first
    if resolved.parent == package:                 # python -m treatment_identity[.module]
        module = "treatment_identity" if resolved.stem == "__main__" else f"treatment_identity.{resolved.stem}"
        head = ["python", "-m", module]
    elif resolved.suffix == ".py":
        try:
            shown = os.path.relpath(resolved, Path.cwd())
        except ValueError:
            shown = str(resolved)
        head = ["python", shown if not shown.startswith("../../..") else str(resolved)]
    else:                                          # a console script such as treatment-identity
        head = [first.name]
    return " ".join(shlex.quote(a) for a in head + sys.argv[1:])


def run_notes() -> list[str]:
    """Notes that say how this record was made: the command and the folder it ran from."""
    out = []
    cmd = command_line()
    if cmd:
        out.append(f"command: {cmd}")
        out.append(f"run from: {Path.cwd()}")
    return out


def ddc_version() -> str:
    """The version of DDC that is running, with its git commit when it runs from a clone."""
    from ._version import __version__
    root = Path(__file__).resolve().parents[1]
    if not (root / ".git").exists():
        return __version__
    commit = _git_commit(root)
    if not commit:
        return __version__
    # modified = DDC's own code differs from the commit; reports and other
    # files written into the clone do not count
    try:
        out = subprocess.run(["git", "-C", str(root), "status", "--porcelain", "--untracked-files=no",
                              "--", "treatment_identity", "selftest.py"],
                             capture_output=True, text=True, timeout=10).stdout
        dirty = any(line[3:].strip() and "__pycache__" not in line for line in out.splitlines())
    except Exception:
        dirty = None
    return f"{__version__} (git {commit[:12]}{', modified' if dirty else ''})"


@dataclass
class Certificate:
    """Bounded observations at named delivery and evaluation boundaries."""

    pipeline: str
    expected_treatment: str
    schema: str = SCHEMA_VERSION
    created_utc: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    # provenance
    repository: str | None = None
    commit: str | None = None
    working_tree_dirty: bool | None = None

    # what was reached and delivered
    branch_reached: str | None = None
    delivery_modality: str | None = None          # "online" | "pre-rendered"
    gt_source: str | None = None
    lq_source: str | None = None
    gt_stream_sha256: str | None = None
    lq_stream_sha256: str | None = None
    channels: int | None = None
    value_range: ValueRangeEvidence | None = None
    geometry: GeometryEvidence | None = None
    unique_frames_reachable: int | None = None
    clip_length: int | None = None
    observed_operator_order: list[str] | None = None
    target_transform_count: float | None = None

    # randomness, kept apart on purpose
    training_seed: int | None = None
    render_seed: int | None = None
    data_order_seed: int | str | None = None
    uncontrolled_rng: list[str] = field(default_factory=list)

    environment: dict[str, Any] = field(default_factory=environment_fingerprint)
    gates: list[GateRecord] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    # what was delivered, described on every run
    profile: dict[str, Any] | None = None

    # ------------------------------------------------------------------
    def add(self, result: CheckResult) -> "Certificate":
        from . import trace
        trace.verdict(result)
        self.gates.append({
            "gate": result.name,
            "status": result.status,
            "message": result.message,
            "evidence": result.evidence,
        })
        return self

    def describe(self, adapter) -> "Certificate":
        """Attach the loader's profile, observed through ``adapter``.

        The verdicts say whether the delivery met the contract; the profile
        says what the delivery was. Both belong in the record.
        """
        from .profile import describe_loader
        self.profile = describe_loader(adapter)
        return self

    def with_repository(self, path: str | Path) -> "Certificate":
        self.repository = str(path)
        self.commit = _git_commit(path)
        self.working_tree_dirty = _git_dirty(path)
        return self

    @property
    def status(self) -> str:
        statuses = [g.get("status") for g in self.gates]
        if "FAIL" in statuses:
            return "FAIL"
        # A gate that found the code doing something no publication mentions
        # blocks identity just as a contradicted claim does, but the two must
        # not be reported under one word: one says the paper is wrong, the
        # other says the paper is silent.
        if "UNDECL" in statuses:
            return "UNDECLARED"
        if "PASS" not in statuses:
            return "INCONCLUSIVE"
        if "SKIP" in statuses or any(
                status not in {"PASS", "N/A"} for status in statuses):
            return "PARTIAL"
        return "PASS"

    @property
    def failures(self) -> list[str]:
        """Gates whose delivered tensor contradicts a declaration."""
        return [g["gate"] for g in self.gates if g["status"] == "FAIL"]

    @property
    def undeclared(self) -> list[str]:
        """Gates that found behaviour no publication declares."""
        return [g["gate"] for g in self.gates if g["status"] == "UNDECL"]

    @property
    def divergences(self) -> list[str]:
        """Every gate that blocks identity, of either kind."""
        return self.failures + self.undeclared

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["status"] = self.status
        d["failed_gates"] = self.failures
        d["undeclared_gates"] = self.undeclared
        return d

    def validate(self) -> "Certificate":
        """Validate the serialised certificate against the bundled JSON Schema."""
        validate_certificate(self.to_dict())
        return self

    def write(self, path: str | Path, *, validate: bool = True, report: bool = True) -> Path:
        """Serialise the certificate, validating it by default.

        With ``report`` (the default), a readable Markdown report and a CSV
        with one row per check are written next to it (``<stem>.md`` and
        ``<stem>.checks.csv``; see :mod:`treatment_identity.report`).
        """
        path = Path(path)
        for note in run_notes():
            if note not in self.notes:
                self.notes.append(note)
        document = self.to_dict()
        if validate:
            validate_certificate(document)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(document, indent=2, sort_keys=False) + "\n")
        if report:
            from .report import write_report
            write_report(path, document)
        return path

    def summary(self) -> str:
        lines = [f"treatment certificate — {self.pipeline}",
                 f"  expected treatment : {self.expected_treatment}",
                 f"  commit             : {(self.commit or '?')[:12]}"
                 + ("  (working tree dirty)" if self.working_tree_dirty else ""),
                 f"  overall            : {self.status}"]
        if self.unique_frames_reachable is not None and self.clip_length:
            pct = 100.0 * self.unique_frames_reachable / self.clip_length
            lines.append(f"  frames reachable   : {self.unique_frames_reachable}"
                         f"/{self.clip_length}  ({pct:.1f}%)")
        for g in self.gates:
            lines.append(f"  [{g['status']:4}] {g['gate']}")
        return "\n".join(lines)

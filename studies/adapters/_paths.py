"""Where the studies find the projects they inspect.

Each project the studies inspect (KAIR, Uformer, DART, ...) is its own clone,
outside this repository, and all of them sit in one folder. Set
``DDC_PROJECTS`` to that folder. Without it, the folder is the one that holds
the folder this repository was cloned into, the layout the studies were run
in::

    <projects>/github/treatment-identity     this repository
    <projects>/zKAIR                          one inspected project
    <projects>/zUformer                       another

An adapter's root can also be given per run, with ``--adapter-args``.
"""
from __future__ import annotations

import os
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PROJECTS = Path(os.environ.get("DDC_PROJECTS") or REPO.parent.parent)


def project(*parts: str) -> Path:
    """The clone of one inspected project: ``<projects>/<parts>``."""
    return PROJECTS.joinpath(*parts)

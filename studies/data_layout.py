"""Where the results are kept: one folder per architecture (loader).

    studies/loaders/<loader>/contract.yml                 what it must deliver (when one was declared)
                             answers.wizard.json          the answers the wizard used
                             results/profile.adapter.json through its adapter (Studies 3, 4)
                             results/certificate.adapter.json   Study 4, through its adapter
                             results/profile.wizard.json  through its training command (Study 5)
                             results/certificate.wizard.json    requirements, followed values, switches
                             results/questions.wizard.json      every question, and how it was answered
    studies/data_<release>/                               the tables of each study (M_*, P_*, W_*, comparison)

The results in studies/loaders are those of the latest release the studies
were run with (1.14.0); each result is stored once, and this module reads
them back. ``data`` is kept in the signatures for the scripts that pass it.
"""
from __future__ import annotations

import json
from pathlib import Path

ADAPTER, WIZARD = "profile.adapter.json", "profile.wizard.json"
CERTIFICATE, ANSWERS, QUESTIONS = ("certificate.wizard.json", "answers.wizard.json",
                                   "questions.wizard.json")
LOADERS = Path(__file__).resolve().parent / "loaders"
#: files that are given to a run rather than written by it: beside the contract
INPUTS = {ANSWERS, "contract.yml"}


def loader_dir(data: Path | None, key: str) -> Path:
    """The results folder of one loader."""
    return LOADERS / key / "results"


def _path(key: str, name: str) -> Path:
    return (LOADERS / key / name) if name in INPUTS else loader_dir(None, key) / name


def write(data: Path | None, key: str, name: str, document) -> Path:
    f = _path(key, name)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(document, indent=2, default=str) + "\n")
    return f


def read(data: Path | None, key: str, name: str):
    f = _path(key, name)
    return json.loads(f.read_text()) if f.exists() else None


def adapter_profiles(data: Path | None = None) -> list[dict]:
    """Every profile taken through an adapter."""
    return [json.loads(f.read_text()) for f in sorted(LOADERS.glob(f"*/results/{ADAPTER}"))]

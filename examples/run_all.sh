#!/usr/bin/env bash
# Run the six steps of the example, in order (about three minutes on one CPU core).
#
#     bash examples/run_all.sh                  # with the python on your PATH
#     PYTHON=/path/to/python bash examples/run_all.sh
#
# Every output goes to examples/out/; open examples/out/*.md to read them.
set -euo pipefail
if [ "${1:-}" = "-h" ] || [ "${1:-}" = "--help" ]; then sed -n '2,7p' "$0"; exit 0; fi
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="${PYTHON:-python}"
cd "$HERE"
"$PY" 01_profile.py
"$PY" 02_check.py
# seven copies of the loader: their traces are kept without thumbnails
DDC_TRACE_IMAGES=0 "$PY" 03_mutants.py
"$PY" 04_inspect.py
"$PY" 04_inspect.py --mutant frozen_window
PYTHON="$PY" bash 05_wizard.sh
PYTHON="$PY" bash 06_command_line.sh
echo
echo "done: read examples/out/profile.md, certificate.md, mutants.md, inspect/inspect.md and wizard_certificate.md"

#!/usr/bin/env bash
# Step 6: the same, from DDC's command line, as you would type it on your own project.
#
#     bash examples/06_command_line.sh
#
# Every command used here has --help with examples:
#     python -m treatment_identity --help
#     python -m treatment_identity profile --help
#     python -m treatment_identity check --help
#     python -m treatment_identity wizard --help
#
# Writes examples/out/cli/.
set -uo pipefail
if [ "${1:-}" = "-h" ] || [ "${1:-}" = "--help" ]; then sed -n '2,12p' "$0"; exit 0; fi
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="${PYTHON:-python}"
cd "$HERE/.."
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"     # the DDC of this clone, if it is not installed
OUT=examples/out/cli
# the traces of this step are kept without thumbnails; steps 1, 2 and 5 have them
export DDC_TRACE_IMAGES=0
run() { echo; echo "\$ $*"; "$@"; echo "(exit status $?)"; }

run "$PY" -m treatment_identity --version
# 1. what the loader delivers, no requirement
run "$PY" -m treatment_identity profile --adapter examples/toy_adapter.py --out "$OUT/profile"
# 2. against a contract it meets: exit status 0
run "$PY" -m treatment_identity check --adapter examples/toy_adapter.py --contract examples/contract.yml --strict --out "$OUT/pass"
# 3. against a contract it does not meet: exit status 1, as a CI job would see it
run "$PY" -m treatment_identity check --adapter examples/toy_adapter.py --contract examples/contract_wrong.yml --out "$OUT/fail"
# 4. a readable report for a JSON written earlier (a certificate of the article's Study 4)
mkdir -p "$OUT/report" && cp studies/loaders/rtn/results/certificate.adapter.json "$OUT/report/rtn.json"
run "$PY" -m treatment_identity report "$OUT/report/rtn.json"
# 5. the self-test of DDC in this environment
run "$PY" -m treatment_identity selftest
echo
echo "read $OUT/pass/certificate.md, $OUT/fail/certificate.md and their .trace.md"

#!/usr/bin/env bash
# Step 5: connect DDC through the project's own training command, with no adapter.
#
#     bash examples/05_wizard.sh
#
# The wizard runs `python train.py -opt options.yml`, keeps the dataset the
# project builds from its own configuration when the training DataLoader is
# created, stops before any training step, and serves DDC's fixtures whenever
# the dataset reads an image. It works on a copy of the project in
# examples/out/wizard_project, so nothing in examples/toy_project changes.
#
# Writes examples/out/wizard_profile.json/.md and
# examples/out/wizard_certificate.json/.md/.checks.csv.
set -euo pipefail
if [ "${1:-}" = "-h" ] || [ "${1:-}" = "--help" ]; then sed -n '2,13p' "$0"; exit 0; fi
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="$HERE/out"
PY="${PYTHON:-python}"
mkdir -p "$OUT"
rm -rf "$OUT/wizard_project"
cp -r "$HERE/toy_project" "$OUT/wizard_project"
(cd "$OUT/wizard_project" && "$PY" make_data.py >/dev/null)

# the DDC package of this clone, if it is not installed
export PYTHONPATH="$HERE/..${PYTHONPATH:+:$PYTHONPATH}"

cd "$HERE"
"$PY" -m treatment_identity.wizard \
    --cwd "$OUT/wizard_project" \
    --answers "$OUT/wizard_answers.json" \
    --contract contract_wizard.yml \
    --profile "$OUT/wizard_profile.json" \
    --certificate "$OUT/wizard_certificate.json" \
    --follow-config \
    -- python train.py -opt options.yml > "$OUT/wizard_stdout.json"

echo "wrote out/wizard_profile.md and out/wizard_certificate.md (answers kept in out/wizard_answers.json)"

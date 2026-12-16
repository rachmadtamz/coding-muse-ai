#!/usr/bin/env bash
# Run every local check: unit tests, validator, eval, shell syntax.
# Nothing here installs anything. CI should run this same script
# (see GAP-HUNT.md: workflow update is owner-pasted).
set -eu
cd "$(dirname "$0")/.."
python3 -m unittest discover -s tests -v
python3 scripts/validate-pack.py
python3 scripts/eval-pack.py
bash -n scripts/bootstrap-tools.sh
if command -v shellcheck >/dev/null 2>&1; then
  shellcheck scripts/bootstrap-tools.sh tests/run.sh
else
  echo "shellcheck not installed; bash -n only"
fi
echo "ALL CHECKS PASS"

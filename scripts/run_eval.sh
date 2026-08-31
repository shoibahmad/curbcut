#!/usr/bin/env bash
#
# Runs the evaluation ladder over the twelve-page corpus.
#
# Ordered so the two configurations the headline comparison depends on -- the
# advanced solution and the fair baseline -- complete first. Every configuration
# is resumable: pages that already finished are reused, so re-running after a
# provider usage limit never pays twice for the same work.
#
#   bash scripts/run_eval.sh            # the whole ladder
#   bash scripts/run_eval.sh final b1   # only the named configurations
#
set -u

PY=".venv/Scripts/python.exe"
[ -x "$PY" ] || PY=".venv/bin/python"

CONFIGS=("$@")
if [ ${#CONFIGS[@]} -eq 0 ]; then
  CONFIGS=(final b1 b0 v3 v1 v2 v4 b2)
fi

for cfg in "${CONFIGS[@]}"; do
  echo "########## $cfg  $(date +%H:%M:%S) ##########"
  "$PY" -u -m curbcut run "$cfg" --workers 3
done

# Score everything with one code path, then regenerate the reported evidence.
"$PY" -u -m curbcut rescore
"$PY" -u -m curbcut beyond
"$PY" -u -m curbcut compare
"$PY" -u scripts/make_results.py

#!/usr/bin/env bash
# Finishes the evaluation, most submission-critical configuration first.
# Every config is resumable: pages already completed are reused, so re-running
# after a usage limit costs nothing for work already paid for.
set -u
PY=".venv/Scripts/python.exe"; [ -x "$PY" ] || PY=".venv/bin/python"
for cfg in final v3 v1 v2 v4 b2; do
  echo "########## $cfg $(date +%H:%M:%S) ##########"
  "$PY" -u -m curbcut run "$cfg" --workers 3
done
"$PY" -u -m curbcut rescore
"$PY" -u -m curbcut beyond
"$PY" -u -m curbcut compare

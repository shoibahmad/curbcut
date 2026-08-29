#!/usr/bin/env bash
# Runs the full changelog ladder. Each config is independent: a failure in one
# does not stop the rest, so a long unattended run still produces evidence.
set -u
PY=".venv/Scripts/python.exe"
[ -x "$PY" ] || PY=".venv/bin/python"

for cfg in b0 b1 b2 v1 v2 v3 v4 final; do
  echo "########## $cfg  $(date +%H:%M:%S) ##########"
  "$PY" -m curbcut run "$cfg" --workers 3
  echo "########## $cfg done $(date +%H:%M:%S) ##########"
done

"$PY" -m curbcut compare

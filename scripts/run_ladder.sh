#!/usr/bin/env bash
# Ordered so the two configurations the headline claim depends on run first.
# If a provider usage limit stops the run, re-running reuses finished pages.
set -u
PY=".venv/Scripts/python.exe"; [ -x "$PY" ] || PY=".venv/bin/python"
for cfg in final b1 v3 v1 v2 v4 b2; do
  echo "########## $cfg $(date +%H:%M:%S) ##########"
  "$PY" -u -m curbcut run "$cfg" --workers 3
done
"$PY" -u -m curbcut compare

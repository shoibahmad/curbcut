#!/usr/bin/env bash
# Curbcut one-command setup (macOS / Linux)
#
#   bash setup.sh
#
# Installs everything the project needs, then runs the checks that cost nothing
# and need no API key. If those pass, the install is good.

set -euo pipefail
cd "$(dirname "$0")"

step() { printf "\n\033[36m[%s] %s\033[0m\n" "$1" "$2"; }
ok()   { printf "      \033[32m%s\033[0m\n" "$1"; }
die()  { printf "\n\033[31mSTOPPED: %s\033[0m\n" "$1"; exit 1; }

step 1 "Checking prerequisites"
command -v node >/dev/null 2>&1 || die "Node.js is not installed. Install Node 18 or newer, then re-run."
ok "node $(node --version)"

PY=""
for c in python3 python; do
  if command -v "$c" >/dev/null 2>&1; then PY="$c"; break; fi
done
[ -n "$PY" ] || die "Python is not installed. Install Python 3.11 or newer, then re-run."
ok "python $($PY --version 2>&1)"

step 2 "Installing the measurement harness (axe-core, Playwright, Chromium)"
echo "      This downloads a browser and takes a few minutes the first time."
npm install --no-audit --no-fund || die "npm install failed. Check your network connection and re-run."
ok "harness installed"

step 3 "Creating the Python environment"
[ -d .venv ] || "$PY" -m venv .venv
VENV_PY=".venv/bin/python"
[ -x "$VENV_PY" ] || die "Could not create the virtual environment at .venv"
"$VENV_PY" -m pip install --quiet --upgrade pip
"$VENV_PY" -m pip install --quiet -e ".[web]" || die "Installing the Python package failed."
ok "curbcut installed (with the web extra)"

step 4 "Installing the web interface"
( cd frontend && npm install --no-audit --no-fund ) || die "Installing the frontend failed."
ok "frontend installed"

step 5 "Verifying the install - no API key needed, nothing is charged"
"$VENV_PY" -m curbcut cases || die "The corpus could not be listed."

printf "\n      Proving the harm gates reject deliberately bad fixes...\n"
"$VENV_PY" -m curbcut selftest || die "The self-test failed. The scoring harness is not working correctly."

printf "\n\033[32m=======================================================\n"
printf " Setup complete.\n"
printf "=======================================================\033[0m\n"
cat <<'EOF'

Everything below is free and needs no API key:

  .venv/bin/python -m curbcut beyond --originals   proves no check is vacuous
  .venv/bin/python -m curbcut rescore              re-score every run from stored results
  .venv/bin/python -m curbcut compare              the comparison table
  .venv/bin/python -m curbcut report v3            writes results/v3/report.html

To open the web interface, use two terminals:

  1)  .venv/bin/python -m curbcut serve
  2)  cd frontend && npm run dev        then open http://localhost:3000

To run the agent yourself you need your own credentials (never included here):

  export ANTHROPIC_API_KEY=sk-ant-...        or:  claude login
  .venv/bin/python -m curbcut run v3

See REPRODUCTION.md for the full guide.
EOF

# Curbcut one-command setup (Windows / PowerShell)
#
#   powershell -ExecutionPolicy Bypass -File setup.ps1
#
# Installs everything the project needs, then runs the checks that cost nothing
# and need no API key. If those pass, the install is good.

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

function Step($n, $msg) { Write-Host "`n[$n] $msg" -ForegroundColor Cyan }
function Ok($msg)        { Write-Host "      $msg" -ForegroundColor Green }
function Die($msg)       { Write-Host "`nSTOPPED: $msg" -ForegroundColor Red; exit 1 }

Step 1 "Checking prerequisites"

$node = Get-Command node -ErrorAction SilentlyContinue
if (-not $node) { Die "Node.js is not installed. Install Node 18 or newer from nodejs.org, reopen the terminal and re-run." }
Ok "node $(node --version)"

$py = $null
foreach ($c in @("python", "py")) {
    $found = Get-Command $c -ErrorAction SilentlyContinue
    if ($found) { $py = $c; break }
}
if (-not $py) { Die "Python is not installed. Install Python 3.11 or newer from python.org, tick 'Add to PATH', reopen the terminal and re-run." }
Ok "python $(& $py --version 2>&1)"

Step 2 "Installing the measurement harness (axe-core, Playwright, Chromium)"
Write-Host "      This downloads a browser and takes a few minutes the first time."
npm install --no-audit --no-fund
if ($LASTEXITCODE -ne 0) { Die "npm install failed. Check your network connection and re-run." }
Ok "harness installed"

Step 3 "Creating the Python environment"
if (-not (Test-Path ".venv")) { & $py -m venv .venv }
$venvPy = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $venvPy)) { Die "Could not create the virtual environment at .venv" }
& $venvPy -m pip install --quiet --upgrade pip
& $venvPy -m pip install --quiet -e ".[web]"
if ($LASTEXITCODE -ne 0) { Die "Installing the Python package failed." }
Ok "curbcut installed (with the web extra)"

Step 4 "Installing the web interface"
Set-Location frontend
npm install --no-audit --no-fund
if ($LASTEXITCODE -ne 0) { Die "Installing the frontend failed." }
Set-Location $PSScriptRoot
Ok "frontend installed"

Step 5 "Verifying the install — no API key needed, nothing is charged"
& $venvPy -m curbcut cases
if ($LASTEXITCODE -ne 0) { Die "The corpus could not be listed." }

Write-Host "`n      Proving the harm gates reject deliberately bad fixes..." -ForegroundColor Gray
& $venvPy -m curbcut selftest
if ($LASTEXITCODE -ne 0) { Die "The self-test failed. The scoring harness is not working correctly." }

Write-Host "`n=======================================================" -ForegroundColor Green
Write-Host " Setup complete." -ForegroundColor Green
Write-Host "=======================================================" -ForegroundColor Green
Write-Host @"

Everything below is free and needs no API key:

  .venv\Scripts\python.exe -m curbcut beyond --originals   proves no check is vacuous
  .venv\Scripts\python.exe -m curbcut rescore              re-score every run from stored results
  .venv\Scripts\python.exe -m curbcut compare              the comparison table
  .venv\Scripts\python.exe -m curbcut report v3            writes results\v3\report.html

To open the web interface, use two terminals:

  1)  .venv\Scripts\python.exe -m curbcut serve
  2)  cd frontend ; npm run dev          then open http://localhost:3000

To run the agent yourself you need your own credentials (never included here):

  `$env:ANTHROPIC_API_KEY = "sk-ant-..."      or:  claude login
  .venv\Scripts\python.exe -m curbcut run v3

See REPRODUCTION.md for the full guide.
"@

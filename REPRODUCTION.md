# Reproduction guide

Written for someone starting from an empty machine. Every command below was run
on the machine that produced the results in `results/`.

## 1. What you need

| Component | Version used | Notes |
|---|---|---|
| Node.js | 22.14.0 | 18+ works; needed for axe-core and Playwright |
| npm | 11.6.0 | ships with Node |
| Python | 3.13.7 | 3.11+ works |
| uv | 0.12.5 | optional, `pip` works too |
| Claude Code CLI | 2.1.218 | the SDK drives this binary |
| claude-agent-sdk | 0.2.147 | pinned by `pyproject.toml` |
| axe-core | 4.10.2 | pinned by `package.json` |
| Playwright | 1.49.1 | pinned by `package.json` |
| Model | `claude-sonnet-5` | same model for baselines and agent |

Disk: about 400 MB, most of it the Chromium build Playwright downloads.
Network: needed for installation and for the model. The agent itself has no
network access.

## 2. What you can verify with no credentials at all

**Start here.** Every result this project claims is committed to the repository —
the repaired pages, the axe reports, the screenshots, the gate verdicts and the
full agent trajectories. So most of the submission can be checked without an API
key, without an account, and without spending anything:

```bash
python -m curbcut selftest            # the harm gates reject deliberate vandalism
python -m curbcut beyond --originals  # none of the 16 extra checks is vacuous
python -m curbcut beyond b1           # score a committed run on the second axis
python -m curbcut rescore             # re-score every run from stored artefacts
python -m curbcut report v3           # rebuild the developer-facing report
python -m curbcut trajectory v3       # render what the agent actually did
python -m curbcut compare             # the comparison table
```

Those commands re-derive the numbers in the README from the committed evidence,
using the same scoring code, on your machine. The web app's **scan** feature is
free in the same way.

Credentials are needed for exactly one thing: **generating a new remediation**
(`curbcut run …`, or the Repair button in the web app).

## 3. Authentication, when you want to run the agent yourself

The agent runs through the Claude Agent SDK. **No credential is stored in this
repository**, and you do not need the author's account — any of these works:

```bash
# Option A - an API key (pay as you go). The SDK reads it from the environment.
export ANTHROPIC_API_KEY=sk-ant-...        # PowerShell: $env:ANTHROPIC_API_KEY="sk-ant-..."

# Option B - an existing Claude subscription
claude login
```

### You probably do not need to install the CLI separately

The SDK drives the `claude` binary, but the `claude-agent-sdk` wheel **bundles
it** on supported platforms — verified here on Windows x64, where
`uv pip install -e .` alone was sufficient and no separate install was performed.

If your platform's wheel does not bundle it, the SDK raises `CLINotFoundError`
with the fix printed. For reference:

| Platform | Install |
|---|---|
| macOS / Linux | `npm install -g @anthropic-ai/claude-code` |
| Windows | run the native installer from claude.ai (the SDK refuses npm's `claude.cmd` shim) |
| Any | point at an existing binary: `ClaudeAgentOptions(cli_path=...)` |

Check it resolves before spending anything:

```bash
python -c "import shutil; print(shutil.which('claude') or 'using the SDK bundled binary')"
```

## 4. Setup

### One command

From the unzipped folder (or a fresh clone):

```bash
bash setup.sh          # macOS / Linux
```
```powershell
powershell -ExecutionPolicy Bypass -File setup.ps1    # Windows
```

That installs the harness, the Python package, and the web interface, then runs
the free verification so you know immediately whether the install worked. It
needs no API key and charges nothing.

### Or step by step

```bash
git clone <this-repo> curbcut
cd curbcut

npm install                 # axe-core, Playwright, pixelmatch (~2 min, downloads Chromium)

uv venv --python 3.13       # or: python -m venv .venv
uv pip install -e .         # or: .venv/bin/pip install -e .
```

On Windows the Python interpreter is `.venv/Scripts/python.exe`; on macOS and
Linux it is `.venv/bin/python`. Every command below is written with a plain
`python`, assuming you activated the venv:

```bash
source .venv/bin/activate          # Windows: .venv\Scripts\activate
```

## 5. Check the harness before spending anything

These run no model and cost nothing. They confirm Chromium, axe-core and the
scoring pipeline all work:

```bash
python -m curbcut cases                     # lists the 12 pages in the corpus
node harness/scan.mjs --html cases/01-saas-landing/input.html | head -30
```

Expected: a JSON report with `"ruleCount": 6` and `"nodeCount": 23` for that
page. If the numbers differ, your axe-core version is not 4.10.2.

Then verify that the scoring is not vacuous. This feeds the scorer four
deliberately bad "fixes" and checks it rejects the destructive ones:

```bash
python -m curbcut selftest                  # ~30s, no model calls
```

Expected: four `[PASS]` lines. Deleting the media and deleting the text are both
rejected; the `aria-hidden` concealment scenario is accepted and labelled as a
known gap; the legitimate repair scores 100%. Exit code 0.

## 6. Data

No external data and no personal data. The corpus is twelve HTML pages in
`cases/`, written for this project. They are synthetic but built to mirror the
defects that occur in real production pages; each `case.json` records the
persona, the seeded defects and why that pattern is realistic. Nothing in the
repository needs to be downloaded or licensed.

## 7. Run the baseline

```bash
python -m curbcut run b1 --workers 3
```

`b1` is the fair baseline: the same model and the same axe-core report as the
agent, in a single prompt, with no ability to check its own work.

## 8. Run the agent

`v3` is the **advanced solution** — the agent with the scanner as a tool, the
WCAG remediation skill, and verification behind the four harm gates:

```bash
python -m curbcut run v3 --workers 3
```

`final` is `v3` plus cross-case memory and a reviewer subagent. It was measured
and it scored **worse** (11/16 beyond-scanner defects against `v3`'s 13/16, at
56% more cost), so it is reported in the changelog rather than presented as the
solution. Memory is sequential by design, so it ignores `--workers`:

```bash
python -m curbcut run final
```

## 9. Reproduce the whole changelog

```bash
bash scripts/run_eval.sh
```

This runs all eight configurations in ladder order and prints the comparison
table at the end. It is the command that produced everything in `results/`.

### If a run stops early

Provider usage limits are the most likely reason a long run does not finish. The
runner detects them, stops launching new pages, and marks that configuration
`incomplete` in its `summary.json` so its numbers are never quoted as if they
covered the whole corpus. `compare` flags incomplete rows with `*`.

Re-run exactly the same command once the limit resets. Pages that finished are
reused, so nothing is paid for twice:

```bash
python -m curbcut run v3               # picks up where it stopped
python -m curbcut run v3 --force       # ignore finished pages and redo everything
```

This is not only a convenience: it is how the run in `results/` was produced,
across two limit windows.

## 10. Read the results

```bash
python -m curbcut compare              # the summary table
python -m curbcut report v3            # writes results/v3/report.html
python -m curbcut trajectory v3        # renders trajectories/v3/*.md
python -m curbcut prompts              # regenerates docs/agent-instructions.md
python scripts/make_results.py         # regenerates the README evidence tables
```

Every number in the README is written by that last command from the files in
`results/`, so nothing in the report is transcribed by hand.

### Re-scoring without re-running

Scores are computed from stored artefacts, so a change to the scoring rules can
be applied to results that already exist:

```bash
python -m curbcut rescore              # every config, no model calls
```

This re-scans each page and rewrites `score.json` and `summary.json` with the
current scoring code. It is how the three harm-gate corrections described in the
README's changelog were evaluated over the same model runs, and it is worth
running once after cloning so every configuration is scored by identical code.

Open `results/v3/report.html` in a browser. That file is the deliverable a
developer would actually receive: per-page verification, before and after
screenshots, a rule-by-rule table mapped to WCAG success criteria, and the
reviewable diff.

Per-page artefacts live in `results/<config>/<case-id>/`:

| File | What it is |
|---|---|
| `output.html` | the repaired page |
| `before.axe.json`, `after.axe.json` | raw axe-core reports |
| `before.png`, `after.png`, `diff.png` | full-page screenshots and the pixel diff |
| `score.json` | the gate results and metrics for that page |
| `trajectory.jsonl` | every tool call, tool result and retry |
| `meta.json` | cost, turns, wall time, the agent's own summary |

## 11. Runtime and cost

Measured on the run recorded in `results/`, model `claude-sonnet-5`:

| Configuration | Wall clock (12 pages) | Cost |
|---|---|---|
| `b0`, `b1`, `b2` baselines | 6-9 min each at `--workers 3` | ~$0.13-0.18 per page |
| `v1`, `v2`, `v3` | 12-18 min each at `--workers 3` | ~$0.30-0.45 per page |
| `v4`, `final` | 45-60 min each, sequential | ~$0.45-0.55 per page |
| Full ladder | about 2.5-3 hours | about $30-35 |

Running only `b1` and `final` reproduces the headline comparison for roughly
$9 and about an hour.

Costs come from `total_cost_usd` reported by the SDK and are recorded per page
in `meta.json`, so they can be audited rather than taken on trust.

## 12. Expected output

`python -m curbcut compare` prints one row per configuration. The two rows that
matter are `b1` and `final`; the headline numbers are in the README's
Improvement Changelog. Run-to-run variation of a few percentage points on the
resolution rate is normal because the model is sampled, but the direction and
size of the gap between `b1` and `final` has been stable across runs.

If a run is interrupted, re-running the same configuration overwrites that
configuration's directory cleanly. Results for other configurations are not
touched.

## 13. The web app

The CLI runs the evaluation. The web app is the product surface: pick or paste a
page, scan it for free, watch the agent repair it live, and read the verdict.

It is two processes — a Python API and a Next.js frontend.

```bash
# terminal 1: the API (FastAPI + uvicorn)
uv pip install -e ".[web]"
python -m curbcut serve                 # http://127.0.0.1:8000

# terminal 2: the frontend (Next.js 16, React 19, TypeScript, Tailwind 4)
cd frontend
npm install
npm run dev                             # http://localhost:3000
```

Open <http://localhost:3000>. Scanning costs nothing and calls no model, so the
whole interface can be explored before spending anything; only the **Repair with
the agent** button starts a paid run (~$0.50, 3-7 minutes), and it streams every
tool call and gate verdict as it happens.

For a production build instead of dev mode:

```bash
cd frontend && npm run build && npm start
```

The frontend talks to the API directly rather than through a proxy, because a
proxy hop buffers server-sent events and the live run stream is the point. If you
host the API elsewhere, set `NEXT_PUBLIC_API_BASE`.

### The UI is checked with the same scanner it exposes

An accessibility tool with an inaccessible interface is an argument, not a tool,
so the app is audited by its own harness:

```bash
node harness/scan.mjs --url http://127.0.0.1:3000/          # 0 violations
node harness/scan.mjs --url http://127.0.0.1:3000/evidence  # 0 violations
node harness/uiflow.mjs                                     # drives select -> scan -> results
```

`uiflow.mjs` clicks through a real scan and then re-runs axe on the *populated*
page, which has far more markup to get wrong than the empty state. It found three
real defects during development, all of them mine: `opacity` used to dim text
(twice) and a status colour used as text rather than as a mark. Both patterns
drop contrast below 4.5:1.

## 14. Troubleshooting

**`browserType.launch: spawn EBUSY`** - Playwright is still downloading
Chromium. Wait for `npm install` to finish and retry.

**`Please use browser.newContext()`** - you are on a modified `harness/scan.mjs`;
the shipped version already does this.

**`node was not found on PATH`** - the Python harness shells out to Node. Install
Node and reopen your shell.

**A page scores 0% with `made_progress` failing** - the model returned prose
instead of a document, which is a genuine baseline failure mode. It is recorded,
not retried. See `trajectory.jsonl` for that page.

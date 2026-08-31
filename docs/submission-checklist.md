# Submission checklist

A map from every stated requirement to the evidence that satisfies it, so the
qualification gate (eligibility, completeness, integrity, trace, reproducibility)
can be cleared without hunting through the repository.

Status is recorded honestly, including what is not done.

---

## The four required deliverables

| # | Deliverable | Where | Status |
|---|---|---|---|
| 1 | Complete solution code and improvement changelog | the whole repository; [README.md](../README.md) § *Improvement changelog* | done |
| 2 | Reproduction guide | [REPRODUCTION.md](../REPRODUCTION.md) | done |
| 3 | Solution video, up to 5 minutes | recorded by the author; shot list and script in [docs/video-script.md](video-script.md) | done |
| 4 | Agent trajectories | [`trajectories/v3/`](../trajectories/v3/) (advanced solution) and [`trajectories/final/`](../trajectories/final/), rendered by `curbcut trajectory` | done — 12 pages per configuration, both agents attributed |

### Deliverable 1 in detail

- **Intended user and their bottleneck** — README § *Who has this problem* and
  § *The bottleneck*.
- **Why solving it is valuable** — same sections; European Accessibility Act,
  DOJ Title II, and the concrete cost of a scanner report nobody can act on.
- **Instructions that shape each agent** — [docs/agent-instructions.md](agent-instructions.md),
  generated from source by `python -m curbcut prompts` so it cannot drift from
  what the agents were actually given. Covers the remediator system prompt, the
  per-page task prompt, the reviewer subagent prompt and all four tool
  definitions.
- **Improvement Changelog** — README, clearly labelled, one entry per meaningful
  iteration, each tied to the evidence that drove the next decision. Includes the
  experiment that was removed and why.
- **Main failure mode and hot take** — README § *Main failure mode* and § *Hot take*.

### Deliverable 4 in detail

Each trajectory runs from the instructions the agent was given, through every
tool call and the tool's response, the retries after a gate rejected its work,
the reviewer subagent's findings, and the independently measured outcome.

Regenerate with `python -m curbcut trajectory <config>`.

---

## Baseline and advanced solution

The rules require both, with a meaningful improvement rather than a cosmetic
variation.

| | Configuration | What it is |
|---|---|---|
| Baseline | `b1` | One prompt: the page plus its axe report. Same model, same scorer. `b0` is a second baseline variant that never sees the report. |
| Advanced | `v3` | Agent with the scanner as a tool, the WCAG skill, and verification behind four harm gates. |
| Also run | `final` | `v3` plus cross-case memory and a reviewer subagent — measured, and **worse**: 11/16 beyond-scanner defects against `v3`'s 13/16, at 56% more cost. Reported rather than buried. |

The improvement is in **coverage, reliability and engineering quality**, not in the
primary score — the baseline saturates that measure at 100%, and the README says so
plainly rather than manufacturing a gain. Given identical information the agent
repairs 13/16 beyond-scanner defects against the baseline's 9/16. See README
§ *The baseline solution and the advanced solution* and § *Reading those two tables
honestly*.

---

## Rule book

| # | Rule | How this project satisfies it |
|---|---|---|
| 1 | Build with tools you already know | Python, TypeScript, FastAPI, Next.js, Playwright, axe-core — all within the stated technology policy |
| 2 | Make clear what existed before and what you added | README § *What existed before this hackathon, and what I added*. Everything except the named third-party libraries was written for this competition |
| 3 | Use every component per its licence | axe-core is MPL-2.0; Playwright, pixelmatch, FastAPI, Next.js and the Claude Agent SDK are MIT/Apache-2.0. Nothing is vendored or modified |
| 4 | Consequential actions sandboxed, human approval first | The agent has no shell, no network, and one writable file inside a per-run directory. It **never edits the user's page**: it works on a copy and produces a diff. Nothing is deployed, committed or published — a human reviews and merges |
| 5 | Qualified human reviewer in the loop | The report names captions, keyboard interaction and screen-reader behaviour as requiring a human pass, and states that automated checks catch a minority of real barriers. The deliverable is a reviewable diff, not a deployment |
| 6 | Legal and ethical use case | Accessibility remediation. The people affected are the beneficiaries |
| 7 | Data you are allowed to share | All twelve corpus pages are synthetic, written for this project. No scraped, personal or third-party content |
| 8 | Credentials outside the submission | No credential has ever been in the repository. Auth is the reader's own `ANTHROPIC_API_KEY` or `claude login`. `.gitignore` excludes environments and transient job output |
| 9 | Every claim connected to evidence | Every figure in the README is written by `scripts/make_results.py` from the JSON in `results/`; none is typed by hand. Incomplete runs are excluded rather than averaged. Raw axe reports, screenshots and trajectories are committed |
| 10 | Judges can run it and reproduce the main result | REPRODUCTION.md §2 lists what can be verified with **no credentials and no spend**, because all results are committed. §3 covers running the agent with the judge's own key |

---

## Integrity and trace notes

- **Nothing is scored by the agent itself.** `verify_fix` returns gate results
  computed in `scoring.py` from a fresh axe scan and a pixel diff. The agent sees
  the same verdict the final score uses and cannot argue with it.
- **The measurement is itself tested.** `curbcut selftest` feeds the scorer four
  deliberately bad fixes and checks it rejects the destructive ones;
  `curbcut beyond --originals` proves none of the 16 extra checks passes on an
  unfixed page. Both are free and take under a minute.
- **Provider usage limits are recorded, not hidden.** A configuration stopped
  early is marked `incomplete` in its `summary.json`, excluded from the README
  tables, and flagged with `*` by `curbcut compare`. Re-running resumes and
  reuses finished pages.
- **A metric revision is auditable.** `curbcut rescore` re-scores every stored run
  with current code, so all configurations are always compared on identical
  footing. The three harm-gate corrections in the changelog were evaluated this
  way, over the same model runs, at no additional cost.

---

## Known gaps

Stated here rather than left for a judge to find:

1. **`aria-hidden` concealment defeats the harm gates.** Documented in the README's
   hot take and demonstrated by `curbcut selftest`, which scores that scenario as
   accepted and labels it a real gap. The skill forbids it and the reviewer
   subagent looks for it, but both are probabilistic.
2. **The corpus is synthetic.** Necessary for redistribution, and each `case.json`
   records why the defect pattern is realistic — but it is not scraped production
   HTML.
3. **axe-core is a floor.** It reports roughly a third of real barriers. The
   second measurement axis exists precisely because of this, and neither axis
   should be read as a compliance guarantee.
4. **Four ladder rungs were never completed.** `v1`, `v2`, `v4` and `b2` were
   stopped by provider usage limits before finishing a single page, so their
   directories held no evidence and were removed rather than shipped as empty
   results. The four configurations that did complete — `b0`, `b1`, `v3`, `final` —
   are enough to attribute every claim made, and each isolates a distinct
   capability.
5. **The `v3` vs `final` gap is two checks.** The direction agrees with the much
   larger `b0` vs `b1` effect and with the cost and latency figures, but the size
   should not be treated as precise on a 16-check corpus.

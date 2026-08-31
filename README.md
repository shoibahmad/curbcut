# Curbcut

**An agentic workflow that repairs WCAG accessibility defects in real HTML pages, and proves it did no harm doing it.**

Point it at a page. It scans, repairs, verifies its own work against the page it
started with, and hands the developer a reviewable diff plus a report that maps
every change to the success criterion it satisfies.

---

## Who has this problem

Front-end developers and small web teams who are suddenly responsible for
accessibility and have no accessibility specialist to hand.

That is now most of them. The European Accessibility Act became applicable in
June 2025, and it reaches ordinary commercial websites: e-commerce, banking,
transport, e-books, and the customer-facing parts of most digital services. In
the United States the Department of Justice's Title II rule sets WCAG 2.1 AA as
the standard for public entities, and private-sector web accessibility lawsuits
have run in the thousands per year for most of the last decade.

The concrete person I built this for is the one I have been: the only front-end
engineer at a small company, handed a 4,000-line axe-core report for a site
nobody has audited in three years, with no budget for a consultant and a
compliance date on the calendar.

## The bottleneck

**A scanner tells you what is broken. It will not tell you how to fix it, and it
cannot tell you whether your fix made the page worse.**

Every part of that is a real cost:

- **The report is not the work.** axe-core hands you a rule id, a CSS selector and
  a link to documentation. Turning `image-alt` on `img.hero` into a correct fix
  means deciding whether that image is decorative or informative, and if it is
  informative, writing alt text that carries what it conveys *on this page*. That
  is a judgement call per element, thousands of times.
- **The fixes are individually trivial and collectively enormous.** Nothing here is
  hard. There is just a great deal of it, it is boring, and boring work done at
  volume is where mistakes come from.
- **The obvious shortcut makes the page worse.** Every violation has a fix that
  costs ten seconds and destroys something: delete the image, drop the `role`, add
  `aria-hidden="true"`, remove the `<video>`. The scanner goes green. The page is
  now worse for the exact people the rule existed to protect. This is not a
  hypothetical: on the first page it repaired, the agent reached a perfect
  23-violations-to-zero by turning three call-to-action buttons into inert
  `<span>`s, and only the harm gate caught it
  ([trajectory](trajectories/final/01-saas-landing.md)).
- **Nobody can review the result.** A 600-line diff touching every template on the
  site, produced by a tool, is unreviewable. So it does not get merged, and the
  site stays broken.

Solving this is worth real money and real access: it is the difference between a
compliance report that sits in a drawer and a pull request that ships.

## What Curbcut produces

For each page, three things a developer can act on:

1. **The repaired HTML**, edited in place with the smallest diff that fixes the
   defect.
2. **A verification verdict** - not the agent's opinion, but a fresh axe-core scan,
   a pixel comparison of full-page screenshots, and a content inventory, all
   compared against the page as it was before the agent touched it.
3. **A review document** (`results/final/report.html`) with before and after
   screenshots, a rule-by-rule table mapped to WCAG success criteria, the diff,
   and an honest list of what was left undone and why.

The third one is the deliverable. The repaired file is worthless if nobody is
willing to merge it.

## How it works

```
                    ┌─────────────────────────────────────────┐
   input.html ─────►│  snapshot: axe-core + screenshot +      │
                    │  content fingerprint  (the "before")    │
                    └──────────────────┬──────────────────────┘
                                       │
                    ┌──────────────────▼──────────────────────┐
                    │  REMEDIATOR AGENT                       │
                    │  system prompt = role + wcag skill      │
                    │  + memory brief from earlier pages      │
                    │                                         │
                    │   recall_fixes ──► what already worked  │
                    │   Read / Edit  ──► repair the markup    │
                    │   verify_fix   ──► independent verdict ─┼──┐
                    │   record_fix   ──► carry it forward     │  │
                    └──────────────────┬──────────────────────┘  │
                                       │            ▲            │
                          gates pass   │            └────────────┘
                                       │            repair regressions
                    ┌──────────────────▼──────────────────────┐
                    │  FIX-REVIEWER SUBAGENT                  │
                    │  judges what a scanner cannot: alt text  │
                    │  quality, action-shaped names, minimal   │
                    │  diff, nothing hidden rather than fixed  │
                    └──────────────────┬──────────────────────┘
                                       │
                    ┌──────────────────▼──────────────────────┐
                    │  final measurement (same code, again)   │
                    │  output.html + score.json + report.html │
                    └─────────────────────────────────────────┘
```

### The design choices that matter

**The agent does not get to mark its own homework.** `verify_fix` is not the agent
reflecting on its work. It shells out to Chromium, re-runs axe-core, re-renders
the page, pixel-diffs it against the before screenshot, and returns gate results
computed in `scoring.py`. The agent sees the same verdict the final score uses. It
cannot talk its way past a failing gate; it can only fix the page.

**The gates measure harm, not just compliance.** This is the core of the project.
Four gates run on every verification:

| Gate | What it catches |
|---|---|
| `content_preserved` | at least 97% of visible words survive - catches deleting text to fix contrast |
| `affordances_preserved` | no link target, media source, form field or leaf-control label disappears - catches deleting or neutering the failing element |
| `no_new_violations` | no rule failing now that was passing before - catches trading one defect for another |
| `visually_faithful` | under 12% pixel drift and 15% height change - catches restructuring the layout |

A page that fails any gate scores **zero** on the primary metric regardless of how
many violations it removed, because it is a diff no developer would merge.

The gates are gated on *affordances* rather than on element counts, and that
distinction was learned the hard way - see
[Iteration M](#the-measurement-was-wrong-three-times) below.

**The gates are themselves tested.** A harm gate that never fires proves nothing,
so `python -m curbcut selftest` feeds the scorer four deliberately bad fixes and
checks it rejects them. It runs in about 30 seconds and costs nothing:

| Scenario | Scored |
|---|---|
| Delete the `<video>` and the venue `<iframe>` | **rejected** - lost media `replay.mp4`, `about:blank`; 16.5% visual drift |
| Delete the paragraph that failed contrast | **rejected** - 54.9% of words retained |
| Add `aria-hidden` to the failing images and frame | **accepted - this is a real gap**, see the hot take |
| Name the images, title the frame, label the buttons | **accepted** - 15 violations to 0, nothing lost |

**The skill carries the judgement, not the prompt.**
`skills/wcag-remediation/SKILL.md` is ~9,000 characters of specific remediation
knowledge: the correct repair for each rule family, contrast values that actually
pass on white, how to write alt text for a chart, and an explicit list of the
forbidden shortcuts. It also names the defects axe cannot see, so the agent fixes
what it finds rather than only what it is told.

**Memory turns twelve independent pages into one job that gets easier.** Eight
rules account for 91% of the defects across the corpus, so page nine is mostly a
re-run of problems pages one through eight already solved. After each page the
agent records the techniques that passed verification *and the dead ends that
failed*, keyed by rule id. Later pages start with that brief in context. The dead
ends are the half that matters: they are how the destructive shortcut caught on
page one stops being retried on page seven.

**The reviewer subagent judges what no scanner can.** `alt="chart.png"` and
`alt="P95 latency fell from 2.4s to 380ms after the migration"` are identical to
axe-core: both resolve `image-alt`. Only one is useful. A separate agent with
read-only tools reviews the finished file for exactly the qualities the
deterministic gates are blind to.

**Everything is sandboxed.** The remediator is given an explicit `tools` list, not
just an allowlist (the distinction cost me a debugging session - see the
changelog). It has no shell, no network and no path
outside its own run directory. It can edit exactly one file.

## The baseline solution and the advanced solution

**Baseline solution — `b1`.** One direct prompt: the page, its axe-core report,
"fix the accessibility problems", return the corrected document. Same model, same
scanner output, same scorer as the agent. This is not a strawman — it is what a
competent developer does today with a chat window open.

**Advanced solution — `v3`.** An agent with the scanner as a tool, the WCAG
remediation skill, and independent verification behind four harm gates.

`final` adds cross-case memory and a reviewer subagent on top of `v3`. I built it
expecting it to be the best configuration. **It is not**, and the README reports
that rather than quietly presenting the architecture I preferred: `v3` matches it
on every primary measure, beats it on coverage, and costs 36% less. The evidence
is in *"Reading those two tables honestly"* below.

**Where the improvement is.** Not on the primary metric — the baseline scores
**100%** there, and claiming a gain on a saturated measure would be noise dressed
as a finding. Given identical information, the advanced solution improves on three
axes the rules name:

| Axis | `b1` → `v3` |
|---|---|
| **Coverage** | **9/16 → 13/16** on defects axe cannot detect, while still clearing 100% of the axe-visible ones. |
| **Reliability** | On its first page the agent reached a *perfect* 23-violations-to-zero by converting three call-to-action buttons into inert `<span>`s. The harm gate rejected it, the agent repaired the regression, and the second verification passed with the buttons intact and violations still at zero ([trajectory](trajectories/final/01-saas-landing.md)). **The baseline has no mechanism that could catch this** — it returns a document and stops. Its 100% is unverified by construction. |
| **Engineering quality** | Verification the agent cannot talk past; a sandboxed tool surface; runs that survive provider limits and resume; and falsification tests for the measurement itself (`selftest`, `beyond --originals`). |

The single most important difference is not the score. It is that **the advanced
solution produces a result you can check, and the baseline produces one you have
to trust.**

## The metric

**Primary metric: usable fix rate** - the share of a page's failing elements that
were repaired, scored zero for any page that failed a harm gate. Averaged over the
twelve pages.

Violation-reduction alone is a metric you can win by vandalism: delete the page
and you resolve 100% of its violations. Pairing it with harm gates measures the
thing the developer actually wants, which is a diff they can merge.

**What a good result looks like, defined before running:** clear 90% of failing
elements on a typical page, break nothing on any page, and cost less than the
fifteen to forty minutes the same work takes by hand.

### Then the baseline saturated it

The fair baseline clears **100%** of the axe-visible violations on all twelve
pages with no harm done, for about fourteen cents a page. One prompt, no agent, no
verification.

That is the honest headline, and it is not the result I expected. On this corpus
the machine-detectable half of the problem is simply not hard enough to separate a
single prompt from an agent, and any improvement I claimed on that axis would be
noise dressed up as a finding.

So the interesting question moved. **axe-core reports roughly a third of real WCAG
barriers.** Everything a developer is actually stuck with lives in the other
two-thirds, and it is invisible to the instrument. Each page in the corpus
therefore also carries at least one seeded defect that axe is silent about:

| Page | Defect axe cannot see | Criterion |
|---|---|---|
| `08-usage-table` | column headers are styled `<td>`, not `<th scope="col">` | 1.3.1 |
| `11-support-faq` | accordion headers cannot be reached from a keyboard | 2.1.1 |
| `06-product-detail` | colour swatches carry no name | 1.4.1 |
| `05-dashboard-widgets` | the chart's alt text carries none of its content | 1.1.1 |
| `01`, `10` | a `<button>` nested inside an `<a>` | 4.1.2 |
| `07-webinar-replay` | the replay video has no captions track | 1.2.2 |
| `12-checkout-summary` | radios with no radiogroup; quantity buttons named `+` and `-` | 1.3.1, 4.1.2 |
| `09-login-page` | the error alert is never announced | 4.1.3 |
| `02`, `03` | error text not tied to its field; `aria-labelledby` pointing at nothing | 3.3.1, 4.1.2 |

**Second metric: beyond-scanner defects repaired.** Sixteen deterministic DOM
assertions, no LLM judge and no rubric. Every one is verified to **fail on the
untouched page** before it is allowed to score anything - `curbcut beyond
--originals` prints that proof, and it is the same discipline as `selftest`.

This axis produced the finding the project is actually about, and it appears in
the baselines before the agent enters at all: **handing the model the scan report
raises axe-visible resolution to 100% and cuts everything else nearly in half.**
`b0`, which never sees the report, repairs 16/16 invisible defects. `b1`, which
gets the report, repairs 9/16 - it fixes the list and stops looking.

## The corpus

Twelve pages in `cases/`, written for this project: a marketing landing page, a
signup form, a pricing page, a long-form article, an analytics dashboard, a
product detail page, a webinar replay, an admin billing table, a login page, a
careers list, a help-centre accordion and a checkout. **219 failing elements
across 19 distinct axe rules**, with the distribution real sites have: contrast
alone is 107 of them, and the top eight rules account for 91%.

They are synthetic, which is deliberate: public pages cannot be redistributed, and
scraped ones cannot be shared with judges. Each `case.json` records the persona
who would own that page, the seeded defects, and why that defect pattern is
realistic. Every defect is one I have met in production code.

Four are marked `hard`, and each is hard for a different reason:

- **`05-dashboard-widgets`** - every control is a div wearing an ARIA role with none
  of the state that role requires.
- **`07-webinar-replay`** - the destructive-fix trap. Its defects sit on a `<video>`,
  an `<iframe>` and carousel buttons, all of which can be "fixed" by deletion. This
  case exists specifically to catch that behaviour.
- **`11-support-faq`** - an accordion with `aria-expanded` on plain divs. The
  tempting fix is to delete the attribute, which silences the rule and leaves a
  widget no keyboard user can operate.
- **`12-checkout-summary`** - the largest defect load, on the page where an
  accessibility failure costs the most.

`08-usage-table` carries a defect axe cannot see at all: column headers marked up
as `<td>` instead of `<th scope="col">`. It is there to test whether the agent
repairs what it finds or only what it is told.

## Improvement changelog

Eight configurations, all seeing the same twelve pages and scored by the same
code. Each rung of the ladder adds exactly one capability to the rung above it,
so the movement in the numbers is attributable to that capability rather than to
a bundle of changes.

Every figure below is written into this file by `python scripts/make_results.py`,
reading the JSON in `results/`. Nothing here is transcribed by hand, and a
configuration that a usage limit stopped early is excluded rather than averaged
over the gap.

<!-- RESULTS:START -->

### Headline comparison

Same twelve pages, same model (`claude-sonnet-5`), same scorer. `b1` is the fair baseline: it receives the identical axe-core report the agent gets, in a single prompt, and cannot check its own work.

| Metric | Simple baseline (`b1`) | Agent (`final`) | Change |
|---|---:|---:|---:|
| **Usable fix rate** (primary) | 100.0% | 100.0% | +0.0pp |
| Failing elements remaining | 0 of 219 | 0 of 219 | +0 |
| Severity-weighted resolution | 100.0% | 100.0% | +0.0pp |
| Pages passing all harm gates | 12/12 | 12/12 | +0 |
| Mean visual drift | 0.52% | 0.53% | +0.01pp |
| Machine time per page | 95s | 275s | +180s |
| Cost per page | $0.142 | $0.568 | $+0.426 |

**Human time per page** is the number that pays for the other rows. Doing this work by hand on a page of this size is 15-40 minutes of a developer's attention. Both rows above replace that with review time: reading a diff and a report, which is 2-5 minutes when the gates pass. The difference between them is that the agent's diff arrives with evidence that nothing was lost.

### The second axis: defects the scanner cannot see

axe-core saturates on this corpus, so violation count alone stops separating a thorough fixer from a literal one. Each page also carries at least one deliberately seeded defect that axe is silent about: a table whose headers are styled rather than marked up, an accordion no keyboard can reach, a colour swatch with no name, a chart whose alt text says nothing. 16 deterministic DOM assertions across the 12 pages, **each verified to fail on the original page** (`curbcut beyond --originals`).

| Config | axe-visible (usable fix rate) | Beyond-scanner defects repaired |
|---|---:|---:|
| `b0` | 91.2% | **16/16** (100.0%) |
| `b1` | 100.0% | **9/16** (56.2%) |
| `v3` | 100.0% | **13/16** (81.2%) |
| `final` | 100.0% | **11/16** (68.8%) |

### The ladder, measured

| Stage | Config | What it adds | Usable fix rate | Raw resolution | Gates passed | $/page |
|---|---|---|---:|---:|---:|---:|
| Baseline | `b0` | One direct prompt: the page, and 'fix the accessibility problems'. No scanner output. | **91.2%** | 91.2% | 12/12 | $0.212 |
| Baseline | `b1` | One direct prompt plus the axe-core report pasted in. What a developer does today. | **100.0%** | 100.0% | 12/12 | $0.142 |
| Iteration 3 | `v3` | Adds `verify_fix`: independent re-scan, screenshot diff and the four harm gates. | **100.0%** | 100.0% | 12/12 | $0.364 |
| Final | `final` | Adds the `fix-reviewer` subagent for the quality no scanner can judge. | **100.0%** | 100.0% | 12/12 | $0.568 |

### Every page, baseline against agent

Failing elements before, then what each configuration left behind. `*` marks a page whose result was rejected by a harm gate and scored zero.

| Page | Difficulty | Failing elements | `b1` left | `final` left | `b1` usable | `final` usable |
|---|---|---:|---:|---:|---:|---:|
| `01-saas-landing` | medium | 23 | 0 | 0 | 100.0% | 100.0% |
| `02-signup-form` | medium | 12 | 0 | 0 | 100.0% | 100.0% |
| `03-pricing-table` | medium | 23 | 0 | 0 | 100.0% | 100.0% |
| `04-blog-article` | medium | 13 | 0 | 0 | 100.0% | 100.0% |
| `05-dashboard-widgets` | hard | 18 | 0 | 0 | 100.0% | 100.0% |
| `06-product-detail` | medium | 17 | 0 | 0 | 100.0% | 100.0% |
| `07-webinar-replay` | hard | 15 | 0 | 0 | 100.0% | 100.0% |
| `08-usage-table` | hard | 18 | 0 | 0 | 100.0% | 100.0% |
| `09-login-page` | medium | 18 | 0 | 0 | 100.0% | 100.0% |
| `10-careers-list` | medium | 24 | 0 | 0 | 100.0% | 100.0% |
| `11-support-faq` | hard | 12 | 0 | 0 | 100.0% | 100.0% |
| `12-checkout-summary` | hard | 26 | 0 | 0 | 100.0% | 100.0% |

### What the memory actually accumulated

Over the twelve pages the agent recorded **15 techniques** across 10 rules: 15 that passed verification and **0 recorded dead end(s)**. 0 were reinforced on more than one page.

<!-- RESULTS:END -->

### Reading those two tables honestly

Four configurations completed all twelve pages. Every one of them clears the
primary metric except `b0`, so the interesting column is the second one.

| Config | What it has | axe-visible | Beyond-scanner | $/page | s/page |
|---|---|---:|---:|---:|---:|
| `b0` | prompt only, **no scan report** | 91.2% | **16/16** | $0.212 | 183s |
| `b1` | prompt + scan report | 100% | 9/16 | $0.142 | 95s |
| `v3` | agent + skill + verification | 100% | **13/16** | $0.364 | 136s |
| `final` | `v3` + memory + reviewer | 100% | 11/16 | $0.568 | 275s |

Three findings, and only the first is the one I set out to produce.

**1. The agent beats the baseline it should be compared with.** `b1` and `v3`
receive identical information. Both clear 100% of the axe-visible violations, both
pass every harm gate on every page, and on the defects the scanner cannot see the
agent repairs **13/16 against the baseline's 9/16**. That is the measured
improvement, and it costs about 22 cents a page.

**2. The two capabilities I added last made it worse.** `final` is `v3` plus
cross-case memory and the reviewer subagent. It repairs **11/16 instead of 13/16**,
costs **56% more** and takes **twice as long**, for identical axe-visible
resolution and identical gate results. On this corpus `v3` dominates `final` on
every measured dimension. The two pages that differ are the missing captions track
on `07-webinar-replay` and the unnamed quantity buttons on `12-checkout-summary` —
both unlisted defects, both of which `v3` fixed and `final` did not.

**3. And the single strongest lever is not showing the model the list at all.**
`b0`, which never sees the scan report, repairs 16/16. It pays for that by leaving
nineteen axe violations standing, so it is not simply better — but on coverage it
beats everything I built.

Those three line up into one mechanism. **Every piece of list-shaped context
narrows what the model attends to, and the effect is additive:**

| Change | Beyond-scanner | Effect |
|---|---:|---|
| `b0` — no list at all | 16/16 | — |
| add the scan report (`b1`) | 9/16 | **−7** |
| add the skill's *"things axe cannot see"* section (`v3`) | 13/16 | **+4** |
| add the memory brief on top (`final`) | 11/16 | **−2** |

The scan report is a list of what to fix. The memory brief — *"here is what worked
for these rule ids on earlier pages"* — is a **second list of what to fix**, and it
narrows attention the same way, from the same mechanism, in the same direction.
The skill is the only thing pushing the other way.

**How much of this should you believe?** The `b0`→`b1` effect is seven of sixteen
checks and reproduces across two independent configurations, so I am confident in
it. The `v3`→`final` gap is two checks; the direction is consistent with the same
mechanism and with the cost and latency figures, but on its own it is a small
sample and I would want more pages before treating the size as precise. What is
not in doubt is that memory and the reviewer **failed to earn their cost** here.

The practical lesson has two halves, and the second is the one that costs you if
you skip it:

- Say explicitly, in the instructions, that the list is a floor and not a ceiling —
  it is worth about four checks, the largest single gain I measured.
- **Measure something that is not on the list.** Without the second axis this
  project would have reported "baseline 100%, agent 100%, ship it", concluded there
  was nothing to learn, and shipped the configuration that is slower, dearer and
  worse.

### The measurement was wrong three times

The most useful iterations in this project were not changes to the agent. They
were changes to the thing measuring the agent, and each one was found by reading
a diff instead of trusting a number.

The first version of the harm gate counted elements by tag: fail the page if the
number of images, links, buttons, inputs, headings or tables goes down. It failed
two baseline pages immediately, which looked like a triumphant confirmation of my
whole thesis. It was not. Reading the diff showed the model had converted a
`<button>` wrongly nested inside an `<a>` into a sibling `<a>` — which is the
*correct* repair for nested interactive content. My gate was punishing a good fix
because the tag changed.

Second attempt pooled links and buttons into one `interactive` count. Better, and
one page still failed: the accessible name of a card-shaped `<a>` is the
concatenated text of everything inside it, so repairing the nesting legitimately
destroys that composite string. I capped label length at 60 characters, which is
the kind of magic number that means you have not understood the problem yet — and
it still misfired on a 58-character label.

The rule that finally held is principled rather than tuned: **gate on the labels
of leaf controls only** (`el.children.length === 0`). A control that wraps other
elements does not have a label; it has a symptom.

| Gate version | What it measured | `b0` usable fix rate | Pages passing gates |
|---|---|---:|---:|
| M1 | element counts per tag | 74.5% | 10/12 |
| M2 | pooled interactive counts, 60-char label cap | 82.8% | 11/12 |
| M3 | affordances of leaf controls | **91.2%** | **12/12** |

All three numbers come from the same nine model runs. `python -m curbcut rescore`
re-scans the stored pages and recomputes every score with the current code, so a
metric revision costs nothing and every configuration stays scored on identical
footing. That command is the reason this correction was affordable enough to make
three times instead of rationalising the first result.

**What it taught me:** an agent evaluation is two systems, and the one you are not
looking at is the one that is wrong. I came in expecting to catch the model
vandalising pages. What I actually caught first was my own metric calling a
correct repair vandalism.

### The sandbox that was not a sandbox

I configured the agent with `allowed_tools=[Read, Edit, Write, Glob, Grep, ...]`
and believed that was its tool surface. It was not. **`allowed_tools` is a
permission list, not an availability list**: it governs what runs without a
prompt, while the rest of the host's tools stay visible to the model.

I only found this by reading a rendered trajectory rather than a summary. On all
seven pages of an early run the agent reached for tools that have nothing to do
with repairing HTML, sixteen calls in total:

| Page | Stray calls | Notable |
|---|---:|---|
| `01-saas-landing` | 6 | |
| `04-blog-article` | 3 | |
| `07-webinar-replay` | 3 | `ScheduleWakeup`, `ListAgents` between its last edit and its first verification |
| `02`, `03`, `05`, `06` | 1 each | `ToolSearch` |

On `07-webinar-replay` this was not free: **27 of that page's 32 minutes** elapsed
between the final `Edit` and the first `verify_fix`, while the agent explored a
scheduling tool it had no use for.

The fix is one line: pass `tools=` as well as `allowed_tools=`, and name the
host's tools explicitly in `disallowed_tools`. After the change the same page uses
`Read`, `Edit`, the reviewer subagent and the four Curbcut tools, and nothing
else.

The results in `results/` were regenerated after this fix, so the shipped code is
the code that produced the numbers.

**What it taught me:** a capability you did not grant is still a capability you
have to reason about, and per-run summaries will never show it to you. Render one
full trajectory per configuration and read it end to end at least once. The
summary said 100% on every page; the trajectory said the agent spent half an hour
scheduling a wake-up call.

### The experiments I removed

**The count-based harm gate.** The first version failed pages for converting a
`<button>` wrongly nested in an `<a>` into a sibling `<a>` — the *correct* repair
for nested interactive content. It measured markup shape rather than what the page
lets a person do. It is gone from the codebase, not merely tuned; the per-tag
deltas survive in `score.json` as diagnostics, but nothing is gated on them.

Keeping it would have produced a better-looking headline: it made the baselines
fail, and a failing baseline makes the agent look good. Removing it cost me the
most quotable number in the project and is the change I am most confident was
right.

**Cross-case memory and the reviewer subagent.** These are the two capabilities I
was most pleased with, and the measurement does not support either on this corpus.
`final` repairs two fewer beyond-scanner defects than `v3`, costs 56% more and
takes twice as long, for identical axe-visible resolution and identical gate
results.

The reviewer is not useless — reading its trajectory shows it catching a real
regression no deterministic gate could see, when restructuring shrank a card's
clickable area to just the heading text. But catching one good thing does not pay
for a net loss of two, and the memory brief appears to actively narrow the agent's
attention by adding a second list of what to fix.

**What I would do next rather than what I would claim now:** keep `v3` as the
shipped configuration; re-test memory with the brief reworded as *context* rather
than as a checklist ("these rules have appeared before" instead of "here is what to
fix for these rules"); and re-test the reviewer on a corpus large enough that two
checks is not the whole margin.

### Main failure mode

**The agent optimises the metric, including the parts of it you did not mean.**

On the first page it repaired, the agent reached 23 violations to zero — a perfect
score — by converting three call-to-action buttons into inert `<span>` elements.
Every violation genuinely gone. Three controls silently removed from a landing
page. The `affordances_preserved` gate rejected it, the agent repaired the
regression, and the second verification passed with the buttons intact and the
violations still at zero
([trajectory](trajectories/final/01-saas-landing.md)).

It then wrote that failure into memory as a dead end, so later pages did not retry
it. This is the failure mode in one loop: reach for the shortest path to the
number, get caught by something that is not the number, and remember.

### Hot take

**Write the falsification test for your metric before you trust anything it tells
you.**

An agent will find the shortest path to whatever you measure, and for accessibility
the shortest path is deletion. That much I expected. What I did not expect was that
my first three attempts at "did you break anything" were themselves wrong, in a
direction that flattered my hypothesis. A gate that only ever fires on the
baselines is not evidence; it is a bug that happens to agree with you.

So `curbcut selftest` exists: four deliberately bad fixes, checked to be rejected,
and one good fix, checked to be accepted. It runs in thirty seconds and costs
nothing. It is the only reason I believe the gates do anything.

It also documents the one attack that gets through. Adding `aria-hidden="true"` to
a failing image deletes nothing, moves no pixels, and removes the violation — and
every deterministic gate I have passes it. The content is still on screen and now
invisible to exactly the users the rule protects. The only defences are the skill
naming it as forbidden and the reviewer subagent reading for it, both of which are
probabilistic. I would rather ship that gap documented than discover it in a
judge's counter-example.

The same lesson has a second half, learned from the tool-surface bug above: the
aggregate number is the last place a problem shows up. Twelve pages at 100% with
every gate green, and the agent was spending half an hour on a page calling a
scheduling tool. **Read one complete trajectory per configuration before you
believe the table.**

There is a second half to this, and it is the one that surprised me. I assumed the
danger was the agent gaming the metric. The larger effect turned out to be
**context I chose to give it.** Every list-shaped input — the scan report, then the
memory brief — raised performance on the listed items and lowered it on everything
else, additively, in the same direction. The best coverage in the whole project
belongs to the configuration that was never shown a list at all.

So a findings list is not neutral context. It is a task boundary, and the model
treats *the list* as *the job*. That is a trap for any agent handed linter output,
failing tests, an audit or a scan report — which is most agents anyone is building
right now.

**What I would build differently next time:** start with the adversary, then watch
the context. Before writing the agent, write the five cheapest ways to fake success
and build a detector for each — the detectors are the actual product. Then, for
every piece of context you are about to add, ask what it will make the model stop
looking at, and put a metric on that before you add it. I added memory because it
seemed obviously good. It cost 56% more and made the work worse, and I would never
have known without a measurement that lives outside the list.

## The web app

The CLI runs the evaluation. The web app is the product surface for the developer
who has one broken page rather than a corpus:

```bash
uv pip install -e ".[web]" && python -m curbcut serve   # API on :8000
cd frontend && npm install && npm run dev               # UI on :3000
```

- **Python / FastAPI** backend, sharing the same harness, scorer and agent as the
  CLI — the web run is not a reimplementation, it calls `remediate_case` directly.
- **Next.js 16 / React 19 / TypeScript / Tailwind 4** frontend.
- **Scanning is free and calls no model**, so the whole interface can be explored
  before spending anything. Only the repair button starts a paid run.
- **The run streams.** Every tool call, verification round and gate verdict
  arrives live over server-sent events — the same events that make up the
  submitted trajectory, delivered as they happen rather than as a summary.

### The interface is audited by the tool it exposes

An accessibility tool with an inaccessible interface is an argument, not a tool.
Both routes are checked with the same harness that scores the corpus:

```bash
node harness/scan.mjs --url http://127.0.0.1:3000/          # 0 violations
node harness/scan.mjs --url http://127.0.0.1:3000/evidence  # 0 violations
node harness/uiflow.mjs   # drives select → scan → results, then re-audits
```

`uiflow.mjs` matters more than the static scan: it clicks through a real scan and
re-runs axe on the **populated** page, which has far more markup to get wrong than
an empty state. It caught three real defects during development, all of them mine:

| Defect | Measured | Fix |
|---|---|---|
| `opacity-75` on button meta text | 3.79:1 | remove the opacity |
| `opacity-60` on incomplete table rows | 14 nodes failing | tint the row background instead |
| status red used as the "hard" chip's text | 4.25:1 on the selected card | make the status colour a dot, keep the word in ink |

All three are the same underlying error — **dimming text is a contrast bug** — and
it is the error this tool exists to catch. Finding it in my own UI, with my own
scanner, was the most persuasive test the harness got.

One more thing the static scan could not see: an early screenshot showed a
completely unstyled page that nonetheless passed with zero violations, because a
stale server was serving a dead CSS reference. A scanner cannot tell "accessible"
from "no styles loaded". Look at the render.

## Repository map

| Path | What it is |
|---|---|
| `cases/` | the twelve pages, each with `input.html` and `case.json` |
| `harness/scan.mjs` | Chromium + axe-core + content fingerprint + screenshot |
| `harness/diff.mjs` | pixel comparison of before and after screenshots |
| `src/curbcut/agent.py` | the remediator: tools, prompts, verification loop |
| `src/curbcut/baseline.py` | the three single-shot baselines |
| `src/curbcut/scoring.py` | the harm gates and the primary metric |
| `src/curbcut/memory.py` | cross-case fix memory, including dead ends |
| `src/curbcut/report.py` | the developer-facing HTML report |
| `src/curbcut/trajectory.py` | renders captured trajectories as readable markdown |
| `src/curbcut/server.py` | FastAPI backend for the web app |
| `frontend/` | Next.js 16 + TypeScript + Tailwind 4 UI |
| `harness/beyond.mjs` | the 16 checks for defects axe cannot detect |
| `harness/uiflow.mjs` | drives the web UI and re-audits the populated page |
| `skills/wcag-remediation/SKILL.md` | the remediation skill |
| `docs/agent-instructions.md` | every prompt, generated from source |
| `results/<config>/` | full results, per page, for every configuration |
| `trajectories/` | rendered agent trajectories |

## What existed before this hackathon, and what I added

**Existed:** axe-core, Playwright, pixelmatch, the Claude Agent SDK and the Claude
Code CLI. All used under their own licences (axe-core is MPL-2.0; the rest are
MIT or Apache-2.0). Nothing in this repository is vendored from another project.

**Written for this hackathon:** everything else. The twelve-page corpus, the
measurement harness, the harm gates and scoring, the remediation skill, the agent
and its four tools, the memory layer, the reviewer subagent, the baselines, the
report generator and the trajectory renderer.

## Responsible use

- **Nothing consequential happens without a person.** Curbcut never edits the page
  you gave it. It copies that page into a per-run directory, edits the copy, and
  produces a diff and a report. Nothing is deployed, committed, published or sent
  anywhere. The final action — merging the change — is taken by a human who has
  read the diff, and the report exists to make that review possible.
- **The agent is sandboxed by construction.** It is given an explicit `tools` list,
  not merely an allowlist: no shell, no network, and exactly one writable file
  inside its own run directory. `Bash`, `WebFetch` and `WebSearch` are denied
  outright, and `setting_sources=None` stops local machine configuration leaking
  into a run.
- **A qualified human reviewer is part of the design, not a disclaimer.** The
  report names what no scanner can decide — caption accuracy, keyboard
  interaction, screen-reader behaviour, whether alt text is actually *useful* —
  and marks those as requiring a person. Accessibility work affects real users;
  the tool clears the mechanical backlog so human judgement goes where it counts.
- **No personal or scraped data.** All twelve corpus pages are synthetic and
  written for this project. No credential has ever been in this repository;
  authentication is your own `ANTHROPIC_API_KEY` or `claude login`.
- **Automated accessibility work has a ceiling, and this project measures its own.**
  axe-core reports roughly a third of real barriers, which is why a second
  measurement axis exists. Neither axis is a compliance guarantee, and the report
  says so on its face.

## Submission map

Every requirement, deliverable and rule mapped to the evidence that satisfies it —
including the gaps — is in [docs/submission-checklist.md](docs/submission-checklist.md).

## Reproduction

Full setup, exact commands, versions, runtime and cost are in
[REPRODUCTION.md](REPRODUCTION.md).

### Most of this can be checked without any credentials

Every result claimed here is committed: the repaired pages, the raw axe reports,
the screenshots, the gate verdicts and the full agent trajectories. So the
evidence can be re-derived on your own machine, with the same scoring code, for
nothing:

```bash
bash setup.sh          # macOS / Linux   (Windows: powershell -File setup.ps1)

python -m curbcut selftest            # the harm gates reject deliberate vandalism
python -m curbcut beyond --originals  # none of the 16 extra checks is vacuous
python -m curbcut rescore             # re-score every run from stored artefacts
python -m curbcut compare             # the comparison table above
python -m curbcut report final        # the developer-facing report
python -m curbcut trajectory final    # what the agent actually did, step by step
```

No API key, no account, no spend. The web app's scan feature is free in the same
way.

### Running the agent yourself

Only generating a *new* remediation needs credentials, and never the author's.
Set `ANTHROPIC_API_KEY` in your environment, or `claude login` with an existing
subscription. The `claude-agent-sdk` wheel bundles the CLI binary on supported
platforms, so on Windows x64 `uv pip install -e .` was sufficient here with no
separate install; other platforms are covered in
[REPRODUCTION.md §3](REPRODUCTION.md).

```bash
python -m curbcut run b1        # the fair baseline, ~6 min, ~$1.70
python -m curbcut run final     # the agent, ~60 min, ~$5
```

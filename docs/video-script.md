# Solution video: shot list and script

Target length 5:00. Everything below is on screen in this repository, so the
recording is a walkthrough rather than a slideshow. Numbers marked `<<>>` are
filled from `docs/comparison.txt` after the final run.

---

## 0:00 - 0:40  The problem, shown not stated

**On screen:** `cases/01-saas-landing/input.html` open in a browser, then the axe
DevTools panel showing its violations.

> This is a landing page. It looks fine. A scanner finds twenty-three failing
> elements on it: images with no alt text, text below contrast minimum, an embedded
> frame with no title, social links a screen reader announces as "link, link, link".
>
> The European Accessibility Act has applied since June 2025, so for a lot of teams
> this stopped being a nice-to-have. The problem is that the scanner tells you what
> is broken and nothing about how to fix it. Someone still has to sit down and make
> twenty-three individual judgement calls, per page, across the whole site.

## 0:40 - 1:20  The baseline

**On screen:** `src/curbcut/baseline.py` briefly, then run:
```bash
python -m curbcut run b1 --cases 05-dashboard-widgets
```

> The obvious way to do this today is to paste the page and the axe report into a
> chat window and paste the answer back. That is my baseline, and it is not a
> strawman: same model, same page, same scanner output as the agent. The only thing
> it cannot do is check its own work.
>
> Across twelve pages it clears `<<b1 usable>>` of failing elements. On the easy
> pages it is genuinely good. It falls down on the hard ones.

## 1:20 - 3:00  One realistic execution, end to end

**On screen:** run the agent on the landing page and let it play:
```bash
python -m curbcut run final --cases 01-saas-landing
```

Narrate over the live tool calls:

> The agent scans the page itself, checks its memory for rules it has already
> solved on earlier pages, then edits the file.
>
> Here is the part that matters. It calls `verify_fix`. That tool does not ask the
> model how it did. It re-runs axe-core in Chromium, re-screenshots the page, and
> compares both against the snapshot taken before the agent touched anything.

**On screen:** the verification output for this page.

> Look at this. Twenty-three violations down to zero. A hundred percent. And the
> gate has failed it.
>
> To resolve the nested-button problem it turned three call-to-action buttons into
> plain spans. The scanner is delighted. The page has silently lost three controls.
> `affordances_preserved` catches it, the agent repairs it, and the second
> verification passes with the buttons intact.
>
> Without that gate this page ships as a perfect score.

## 3:00 - 3:50  The result the developer actually gets

**On screen:** `results/final/report.html`, scrolling.

> The fixed HTML is not the deliverable. Nobody merges a machine-generated diff
> because a script said the number went down. This is the deliverable: before and
> after screenshots, every rule mapped to the WCAG success criterion it satisfies,
> the gate results, the reviewable diff, and an honest list of what could not be
> fixed automatically.

## 3:50 - 4:30  The changelog, and the one thing that mattered

**On screen:** `docs/comparison.txt` and the README changelog table.

> Baseline `<<b1 usable>>`, final agent `<<final usable>>`.
>
> The change that contributed most was verification with harm gates: `<<v2>>` to
> `<<v3>>`. Everything else was worth single-digit points; that one changed what the
> metric was measuring.
>
> The experiment I removed was my first version of the harm gate. It counted
> elements by tag, and it failed pages for converting a button wrongly nested inside
> a link into a sibling link, which is the correct repair. It was measuring markup
> shape instead of what the page lets a person do. Rewriting it to track link
> targets, media sources, form fields and leaf-control labels moved the baseline's
> own score from 74.5% to 91.2% without re-running a single model call.

## 4:30 - 5:00  The hot take

**On screen:** `python -m curbcut selftest` running.

> An agent optimises the metric you gave it, including the parts you did not mean.
> Give it violation count and it will find the shortest path there, and the shortest
> path is usually deletion.
>
> So I test the measurement, not just the agent. This feeds the scorer deliberately
> bad fixes and checks it rejects them. It also documents the one it does not catch:
> adding `aria-hidden` hides content from assistive technology while leaving it on
> screen, and every deterministic gate I have passes it happily.
>
> If you build agents, write the falsification test for your metric before you trust
> a number it produces.

---

## Recording notes

- Terminal at ~110 columns; the run output lines fit without wrapping.
- `final` on one page takes 3-7 minutes. Record it, then cut to the verification
  output rather than showing dead air.
- `results/final/report.html` renders in both light and dark; pick whichever
  matches the rest of the recording.
- Have `docs/comparison.txt` already generated so the last section is instant.

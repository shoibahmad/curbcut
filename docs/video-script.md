# Solution video: shot list and script

Target length 5:00. Everything below is in this repository, so the recording is a
walkthrough rather than a slideshow. Figures marked `<<>>` come from
`docs/comparison.txt` and the README tables once the final run completes.

The spine of this video is not "my agent beat the baseline by N%". It is a
measurement story, because that is what the evidence actually supports.

---

## 0:00 - 0:45  The problem, shown not stated

**On screen:** `cases/01-saas-landing/input.html` in a browser, then axe DevTools
showing 23 failing elements.

> This is a landing page. It looks fine. A scanner finds twenty-three failing
> elements: images with no alt text, text under contrast minimum, an embedded
> frame with no title, social links a screen reader announces as "link, link,
> link".
>
> Since the European Accessibility Act started applying in June 2025 this stopped
> being optional for a lot of teams. And the scanner tells you what is broken and
> nothing about how to fix it. Someone still makes twenty-three judgement calls,
> per page, across the whole site.

## 0:45 - 1:30  The baseline, and the result I did not want

**On screen:** run it live.
```bash
python -m curbcut run b1 --cases 05-dashboard-widgets
```

> The obvious approach today: paste the page and the axe report into a chat
> window, paste the answer back. Same model, same page, same scanner output as my
> agent. The only thing it cannot do is check its own work.
>
> It clears **one hundred percent** of the axe-visible violations. On all twelve
> pages. No harm done. Fourteen cents a page.
>
> That is the honest headline and it is not the one I wanted. On the
> machine-detectable half of this problem, a single prompt is already as good as
> anything I could build. Any improvement I claimed there would be noise.

## 1:30 - 2:30  So the question moved

**On screen:** the README table of seeded invisible defects, then:
```bash
python -m curbcut beyond --originals
```

> axe-core reports about a third of real accessibility barriers. Everything a
> developer is actually stuck with lives in the other two-thirds, and the
> instrument cannot see it.
>
> So every page also carries a defect axe is silent about. A billing table whose
> column headers are styled `<td>`s. An accordion no keyboard can reach. Colour
> swatches with no name. A chart whose alt text says "chart".
>
> Sixteen deterministic checks. No LLM judge. And every one is verified to fail on
> the untouched page first, so passing it means something was really repaired.

**On screen:** the b0 vs b1 comparison.

> Here is the finding, and it shows up in the baselines before my agent is
> involved at all. The baseline that never sees the scan report repairs sixteen out
> of sixteen invisible defects. The baseline that gets the report repairs nine.
>
> **Giving the model the list anchors it. It fixes the list and stops looking.**

## 2:30 - 3:30  One realistic execution

**On screen:**
```bash
python -m curbcut run final --cases 01-saas-landing
```

> The agent scans the page itself, checks memory for rules earlier pages already
> solved, and edits. Then the part that matters: `verify_fix`. That tool does not
> ask the model how it did. It re-runs axe in Chromium, re-screenshots, and
> compares both against the snapshot taken before the agent touched anything.

**On screen:** verification #1 on this page.

> Twenty-three violations to zero. A hundred percent. And the gate failed it.
>
> To fix the nested-button problem it turned three call-to-action buttons into
> inert spans. The scanner is delighted. The page has silently lost three controls.
> The gate catches it, the agent repairs it, and verification two passes with the
> buttons intact and violations still at zero.

## 3:30 - 4:15  What the developer receives, and the changelog

**On screen:** `results/final/report.html`, then `docs/comparison.txt`.

> The fixed HTML is not the deliverable. This is: before and after screenshots,
> every rule mapped to its success criterion, the gate results, the reviewable
> diff, and an honest list of what could not be fixed automatically.
>
> The change that contributed most was verification with harm gates. The
> experiment I removed was my first harm gate: it counted elements by tag and
> failed pages for converting a button wrongly nested in a link into a sibling
> link, which is the correct repair. It measured markup shape instead of what the
> page lets a person do. Rewriting it moved the baseline's own score from 74.5% to
> 91.2% without one model call, because `rescore` re-scores stored pages.

## 4:15 - 5:00  Hot take

**On screen:** `python -m curbcut selftest`.

> An agent optimises the metric you gave it, including the parts you did not mean.
> Give it violation count and the shortest path is deletion.
>
> But the thing that actually bit me three times was not the agent. It was my own
> measurement, wrong in the direction that flattered my hypothesis.
>
> So test the measurement. This feeds the scorer four deliberately bad fixes and
> checks it rejects them. It also documents the one that gets through: adding
> `aria-hidden` deletes nothing, moves no pixels, removes the violation, and hides
> the content from exactly the users the rule protects.
>
> Write the falsification test for your metric before you trust a number it gives
> you. And read one full trajectory per configuration - the summary said a hundred
> percent on every page while the agent was spending half an hour calling a
> scheduling tool.

---

## Recording notes

- Terminal at ~110 columns so run output does not wrap.
- `final` on one page is 3-7 minutes. Record it, then cut to the verification
  output rather than showing dead air.
- Have `docs/comparison.txt` and `results/final/report.html` generated in advance.
- `curbcut beyond --originals` and `curbcut selftest` are both fast and free, so
  they can be run live without a cut.

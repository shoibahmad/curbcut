# Video script

Target: 5 minutes. Written to be read out loud.

Short sentences on purpose. **SHOW** is what is on screen. **SAY** is what you say.
Every number here matches the README. If you change a number, change it in both
places.

Total speaking time is about 4 minutes 40 seconds, which leaves room to breathe.

---

## 0:00 – 0:35 · The problem

**SHOW:** `cases/01-saas-landing/input.html` open in a browser. Then open axe
DevTools and run it, so the violation list appears.

**SAY:**

> This is a landing page. It looks fine.
>
> A scanner finds twenty-three broken things on it. Images with no alt text. Text
> too faint to read. Links that a screen reader just calls "link".
>
> Since June 2025 the European Accessibility Act applies, so for a lot of teams
> this stopped being optional.
>
> Here is the problem. The scanner tells you what is broken. It does not tell you
> how to fix it. Someone still has to sit down and make twenty-three decisions, by
> hand, on every page of the site.

---

## 0:35 – 1:15 · The baseline

**SHOW:** Run this and let it play:

```bash
python -m curbcut run b1 --cases 05-dashboard-widgets
```

**SAY:**

> So here is the obvious way to do it today. Copy the page. Copy the scanner
> report. Paste both into a chat window. Paste the answer back.
>
> That is my baseline. It is not a weak one. It gets the same model, the same page,
> and the same scanner report as my agent. The only thing it cannot do is check its
> own work.
>
> I ran it on twelve pages.

---

## 1:15 – 1:50 · The result I did not want

**SHOW:** The README table. Point at the `b1` row: 100%.

**SAY:**

> It fixed everything. One hundred percent. All twelve pages. Nothing broken.
> Fourteen cents a page.
>
> That is the honest headline, and it is not the one I wanted.
>
> On the part a scanner can see, a single prompt is already as good as anything I
> could build. If I claimed my agent beat that, I would be making it up.
>
> So I had to ask a better question.

---

## 1:50 – 2:20 · The better question

**SHOW:** The README table listing the hidden defects. Then run:

```bash
python -m curbcut beyond --originals
```

**SAY:**

> A scanner only catches about a third of real accessibility problems. The rest are
> invisible to it.
>
> So I hid one of those in every page. A table where the headers only look like
> headers. A menu you cannot open with a keyboard. Colour swatches with no name. A
> chart whose alt text says nothing useful.
>
> Sixteen checks. No AI judging. And every single one is proven to fail on the
> broken page first. If a check passed before the fix, it would prove nothing.

---

## 2:20 – 3:20 · One real run

**SHOW:** Run the agent on the landing page and let the live steps play:

```bash
python -m curbcut run v3 --cases 01-saas-landing
```

**SAY:**

> Now the agent. It scans the page itself. It edits the file. Then it calls a tool
> called verify.
>
> Verify does not ask the model how it did. It opens a real browser, runs the
> scanner again, takes a fresh screenshot, and compares everything to the page from
> before the agent touched it.

**SHOW:** The verification output. Pause here. This is the most important moment in
the video.

**SAY:**

> Look at this.
>
> Twenty-three problems down to zero. A perfect score. And it failed.
>
> To fix one problem, the agent turned three buttons into plain text. The scanner
> is delighted. The page just quietly lost three buttons.
>
> The gate caught it. The agent put the buttons back. It checked again, and this
> time it passed properly. Still zero problems, and the buttons still work.
>
> Without that gate, this page ships as a perfect score.

---

## 3:20 – 4:00 · The comparison and the changelog

**SHOW:** `docs/comparison.txt`, then the README results table.

**SAY:**

> Here are all four versions on the same twelve pages.
>
> The baseline fixes nine of the sixteen hidden problems. My agent fixes thirteen.
> That is the improvement, and it costs about twenty-two cents a page.
>
> But look at the top row. That is the baseline that never saw the scanner report
> at all. It fixes all sixteen.
>
> Giving the model the list makes it fix the list. And it stops looking at anything
> else.

---

## 4:00 – 4:30 · What helped most, and what I threw away

**SHOW:** `skills/wcag-remediation/SKILL.md`, scrolled to the "things axe cannot
see" section. Then the `v3` and `final` rows in the table.

**SAY:**

> The thing that helped most was one section in the agent's instructions. It simply
> says: the scanner is a floor, not a ceiling, and here are the things it cannot
> see. That one section is worth four extra fixes.
>
> And here is the experiment I threw away.
>
> I added memory, so the agent could remember what worked on earlier pages. I added
> a second agent to review the work. I was proud of both.
>
> They made it worse. Two fewer fixes. Fifty-six percent more money. Twice as slow.
>
> The memory note is just another list of what to fix. So it narrowed the agent's
> attention, exactly like the scanner report did. I cut both from the final answer.

---

## 4:30 – 5:00 · The hot take

**SHOW:** Run this. It finishes in about thirty seconds.

```bash
python -m curbcut selftest
```

**SAY:**

> An agent will find the shortest path to whatever you measure. For accessibility,
> the shortest path is deleting things.
>
> So I test the test. This feeds my scorer four deliberately terrible fixes and
> checks that it rejects them. It also shows the one trick that still gets past me,
> instead of hiding it.
>
> But the thing that actually caught me out was not the agent. It was the
> information I chose to give it. Every list I handed the model made it better at
> the list and worse at everything else.
>
> So my advice is this. Before you trust a number your agent produced, write the
> test that tries to prove that number is fake. And then measure one thing that is
> not on the list you gave it.

---

## Recording notes

- Terminal at about 110 columns. The output lines fit without wrapping.
- One page takes 3 to 7 minutes to run. Record it, then cut straight to the
  verification output. Do not leave dead air on screen.
- Generate these before you record so nothing loads slowly on camera:
  ```bash
  python -m curbcut compare
  python -m curbcut report v3
  ```
- `beyond --originals` and `selftest` are fast and free, so you can run those live.
- If you want a visual instead of a terminal for the last third, the web app has
  everything: start the API and the frontend, then use **How it works** and
  **Evidence**.

## Numbers used in this script

Check these against the README before recording. If the README says something
different, the README is right.

| Claim in the script | Value |
|---|---|
| Violations on the landing page | 23 |
| Baseline `b1`, scanner-visible | 100%, twelve pages |
| Baseline `b1`, cost per page | about 14 cents |
| Hidden checks in total | 16 |
| Baseline `b1`, hidden problems fixed | 9 of 16 |
| Agent `v3`, hidden problems fixed | 13 of 16 |
| Agent `v3`, cost per page | about 36 cents |
| `b0`, never shown the report | 16 of 16 |
| The skill section is worth | 4 extra fixes |
| Memory and reviewer (`final`) | 11 of 16, 56% dearer, twice as slow |

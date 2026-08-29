# Trajectory: 04-blog-article

**Configuration:** `final [skill, verification, memory, reviewer]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **13 failing elements** across 6 rules: `aria-hidden-focus`, `color-contrast`, `frame-title`, `html-lang-valid`, `image-alt`, `link-in-text-block`

## Instructions given to the agent

System prompt: 10678 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Long-form engineering blog post

Owner: Developer advocate publishing through a static site generator
File: `output.html` (in your working directory)

## What the scanner found

13 failing elements across 6 rules (severity score 86):

### image-alt  [critical]  2 element(s)
Images must have alternative text. WCAG: wcag2a, wcag111
  - selector: img[src$="query-latency.png"]
    html: <img src="query-latency.png" width="672" height="300">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="architecture.png"]
    html: <img src="architecture.png" width="672" height="280">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element

### aria-hidden-focus  [serious]  1 element(s)
ARIA hidden element must not be focusable or contain focusable elements. WCAG: wcag2a, wcag412
  - selector: .share
    html: <div class="share" aria-hidden="true">     <span>Share this article</span>     <a href="#share-x">Post</a>     <a href="#share-in">LinkedIn</a>     <a href="#copy">Copy link</a>...
    why: Fix all of the following:   Focusable content should have tabindex="-1" or be removed from the DOM

### color-contrast  [serious]  5 element(s)
Elements must meet minimum color contrast ratio thresholds. WCAG: wcag2aa, wcag143
  - selector: .kicker
    html: <p class="kicker">Engineering</p>
    why: Fix any of the following:   Element has insufficient color contrast of 2.16 (foreground color: #b0b0b0, background color: #ffffff, font size: 9.0pt (12px), font weight: normal). Expected contrast ratio of 4.5:1
  - selector: .byline
    html: <p class="byline">Priya Raman · 12 March 2026 · 9 min read</p>
    why: Fix any of the following:   Element has insufficient color contrast of 2.32 (foreground color: #aaaaaa, background color: #ffffff, font size: 10.5pt (14px), font weight: normal). Expected contr
... [3617 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+10s

Reads `output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="english">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>What we learned migrating 400 dashboards - Northwind Blog</title>
7	<style>
8	  *{box-sizing:border-box}
9	  body{margin:0;font-family:Georgia,'Times New Roman',ser
... [3680 more characters]
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+11s

```json
{
  "rules": "image-alt, aria-hidden-focus, color-contrast, frame-title, html-lang-valid, link-in-text-block"
}
```

**Tool responded:**

```
## What earlier pages in this run already taught you

Techniques that passed verification on earlier pages:
- **image-alt**: Payment-method brand logos (Visa/Mastercard/Amex/Stripe) in a footer strip with no surrounding text: alt is just the brand name ("Visa", "Mastercard", "American Express", "Stripe"), not "X logo" or "image of X". Convention for brand-mark images. (held up on 1 page)
- **color-contrast**: Muted grey body/caption text #a0a0a0 on white (2.62:1) -> #717171 (4.88:1), same hue, one property, fixes every element sharing the class. Colored CTA button background #2f7ed8 with white text (4.12:1) -> darken bg to #286ebe (5.17:1), keep white text and hue; left a sibling darker variant (#1a5fa8, already 6.47:1) untouched rather than overwriting it. Badge with white text on light gold bg #ffd166 (near 1:1) -> keep bg, change text to dark same-hue #5c3d00 (6.85:1) instead of darkening the brand-colored background. (held up on 1 page)

Treat these as a starting point, not gospel. This page may differ; verification still decides.
```

### Step 3 &middot; `Edit` &middot; t+43s

```diff
- <html lang="english">
+ <html lang="en">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 4 &middot; `Edit` &middot; t+48s

```diff
-   .kicker{font-family:-apple-system,Segoe UI,sans-serif;font-size:12px;letter-spacing:.1em;
          text-transform:uppercase;color:#b0b0b0;margin:0 0 12px}
  h1{font-size:38px;line-height:1.2;margin:0 0 14px;letter-spa
+   .kicker{font-family:-apple-system,Segoe UI,sans-serif;font-size:12px;letter-spacing:.1em;
          text-transform:uppercase;color:#717171;margin:0 0 12px}
  h1{font-size:38px;line-height:1.2;margin:0 0 14px;letter-spa
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+49s

```diff
-          margin-top:44px;padding-top:22px;border-top:1px solid #e6e8eb;font-size:14px;color:#aaaaaa}
+          margin-top:44px;padding-top:22px;border-top:1px solid #e6e8eb;font-size:14px;color:#717171}
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+51s

```diff
-     <img src="query-latency.png" width="672" height="300">
+     <img src="query-latency.png" width="672" height="300" alt="P95 latency falls sharply after the migration, with most of the gain from the long tail of small queries rather than the slow outliers rewritten first">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+52s

```diff
-     <img src="architecture.png" width="672" height="280">
+     <img src="architecture.png" width="672" height="280" alt="Diagram of the dual-write layer: the old and new query engines both receive writes, with shared reference tables kept in sync between them during cutover">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+53s

```diff
-     <iframe src="about:blank" width="100%" height="220" style="border:1px solid #e6e8eb;border-radius:8px"></iframe>
+     <iframe src="about:blank" width="100%" height="220" style="border:1px solid #e6e8eb;border-radius:8px" title="Rollback drill timeline"></iframe>
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+53s

```diff
-   <div class="share" aria-hidden="true">
+   <div class="share">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify.

### Step 10 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+56s

**Tool responded:**

```
VERIFICATION #1

Violations: 13 -> 0 (13 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (374 of 374)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.34% pixels changed, height +0.0%
  [PASS] made_progress: 13 of 13 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates pass on the first attempt. Now let's have the fix-reviewer subagent review the semantic quality of the fixes.

### Step 11 &middot; `Task (fix-reviewer subagent)` &middot; t+72s

Please review the accessibility remediation just applied to output.html (in the current working directory). This is a long-form engineering blog post about migrating 400 dashboards to a new query engine.

Fixes applied, for context:
1. `<html lang="english">` -> `<html lang="en">`
2. Two `<img>` elements (query-latency.png, architecture.png) that had no alt attribute got descriptive alt text based on the surrounding article copy (the migration's latency findings, and the dual-write architecture description).
3. Color contrast: `.kicker`, `.byline`, `figcaption`, and `.share` classes had grey t

**Tool responded:**

```
Async agent launched successfully. (This tool result is internal metadata — never quote or paste any part of it, including the agentId below, into a user-facing reply.)
agentId: a50c971698dc3543a (internal ID - do not mention to user. Use SendMessage with to: 'a50c971698dc3543a', summary: '<5-10 word recap>' to continue this agent.)
The agent is working in the background. You will be notified automatically when it completes. You know nothing about its results until that notification arrives — do not report, assume, or predict them; continue other work or respond to the user in the meantime.
Do not duplicate this agent's work — avoid working with the same files or topics it is using.
output_file: C:\Users\shoai\AppData\Local\Temp\claude\D--Micro1-hackathon-results-final-04-blog-article\00dd8a32-383d-4049-a0e0-848b7f5a4ccf\tasks\a50c971698dc3543a.output
Do NOT Read or tail this file via the shell tool — it is the full subagent JSONL transcript and reading it will overflow your context. If the user asks for progress, say the agent is still running; you'll get a completion notification.
```

### Step 12 &middot; `Read` &middot; t+74s

Reads `D:\Micro1 hackathon\results\final\04-blog-article\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>What we learned migrating 400 dashboards - Northwind Blog</title>
7	<style>
8	  *{box-sizing:border-box}
9	  body{margin:0;font-family:Georgia,'Times New Roman',serif;co
... [3680 more characters]
```

> I've launched the fix-reviewer subagent to review the changes. I'll wait for its findings before finalizing the summary and recording fixes.

## Session result

- Turns: 12
- Cost: $0.1914
- Reported an error: False

> I reviewed `D:\Micro1 hackathon\results\final\04-blog-article\output.html` against the six described fixes.
> 
> ## Verdict: Mostly solid. One moderate content-accuracy concern on the first alt text; two minor/non-blocking notes; everything else checks out.
> 
> ### Verified as correct and minimal
> 
> - **`lang="en"` (line 2)** — correct.
> - **Contrast fix (lines 11-12, 14, 20, 26)** — I recalculated `#717171` on white manually: relative luminance ≈0.1652, contrast ratio ≈4.88:1. Matches the claim, clears 4.5:1 for normal text. Good that `.share a` (`#5b6672`, line 27) and `blockquote` (`#5b6672`, line 23) were left untouched — I checked those too (≈5.85:1), so they didn't need changing. This is genuinely minimal: only the four failing selectors were touched, hue preserved.
> - **Underline fix (`p a{text-decoration:underline}`, line 17)** — correctly scoped. It only catches the three prose links (lines 48, 56, 64) and does not affect `.share a` (lines 87-89), which live in a `<div>`, not a `<p>`. No unintended styling changes elsewhere.
> - **`aria-hidden` removal from `.share` (line 85)** — this was the right call, not `tabindex="-1"` on the children. The div had `aria-hidden="true"` on a set of real, non-duplicated, keyboard-focusable links — a classic "focusable content inside aria-hidden" failure. Adding `tabindex="-1"` instead would have made those the *same* links unreachable by keyboard
> ... [3037 more characters]

### Step 13 &middot; `Edit` &middot; t+185s

```diff
-     <img src="query-latency.png" width="672" height="300" alt="P95 latency falls sharply after the migration, with most of the gain from the long tail of small queries rather than the slow outliers rewritten first">
+     <img src="query-latency.png" width="672" height="300" alt="P95 query latency drops sharply after the migration, measured across all tenants">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 14 &middot; `Edit` &middot; t+186s

```diff
-     <img src="architecture.png" width="672" height="280" alt="Diagram of the dual-write layer: the old and new query engines both receive writes, with shared reference tables kept in sync between them during cutover">
+     <img src="architecture.png" width="672" height="280" alt="The old and new query engines both receive writes, with shared reference tables kept in sync between them during cutover">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's re-verify after these adjustments.

### Step 15 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+189s

**Tool responded:**

```
VERIFICATION #2

Violations: 13 -> 0 (13 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (374 of 374)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.30% pixels changed, height +0.0%
  [PASS] made_progress: 13 of 13 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates still pass after the reviewer-driven adjustments. Now recording the techniques used.

### Step 16 &middot; `record_fix (cross-case memory)` &middot; t+196s

```json
{
  "rule": "html-lang-valid",
  "technique": "lang=\"english\" is not a valid BCP 47 subtag -> changed to lang=\"en\"",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for html-lang-valid
```

### Step 17 &middot; `record_fix (cross-case memory)` &middot; t+199s

```json
{
  "rule": "image-alt",
  "technique": "Informative inline chart/diagram images with an adjacent figcaption already stating the topic (e.g. \"P95 query latency before and after the migration\"): write alt text that states only the verifiable visual finding (e.g. direction of the trend), not analytical conclusions drawn from later prose that",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for image-alt
```

### Step 18 &middot; `record_fix (cross-case memory)` &middot; t+201s

```json
{
  "rule": "color-contrast",
  "technique": "Multiple unrelated grey text classes (.kicker #b0b0b0, .byline #aaaaaa, figcaption #adadad, .share #aaaaaa) all on white, all normal-weight small/medium text -> unified all to #717171 (4.88:1), same neutral hue, one property change per selector. Left a visually similar but already-compliant color (#",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

### Step 19 &middot; `record_fix (cross-case memory)` &middot; t+203s

```json
{
  "rule": "link-in-text-block",
  "technique": "Inline prose links styled color-only (link #4a4a4a vs body text #333333, ~1.4:1 separation) -> added a single scoped rule `p a{text-decoration:underline}` instead of touching the global `a{}` rule, so links outside prose (e.g. a button-styled .share div) keep their own treatment.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for link-in-text-block
```

### Step 20 &middot; `record_fix (cross-case memory)` &middot; t+206s

```json
{
  "rule": "frame-title",
  "technique": "Placeholder iframe (src=\"about:blank\") with no other markup/context clue about its real content -> inferred a plausible, specific title from the immediately preceding paragraph's topic (title=\"Rollback drill timeline\") rather than a generic \"Embedded content\". Reviewer flagged this as a reasonable b",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for frame-title
```

### Step 21 &middot; `record_fix (cross-case memory)` &middot; t+207s

```json
{
  "rule": "aria-hidden-focus",
  "technique": "A div with aria-hidden=\"true\" wrapping real, non-duplicated focusable links (share-to-social row) -> removed aria-hidden entirely rather than adding tabindex=\"-1\" to the children, since the content wasn't duplicated elsewhere and hiding it via tabindex would have removed keyboard access for all user",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for aria-hidden-focus
```

> ## Summary
> 
> Fixed all 13 violations across 6 rules in `output.html`. Verification passed clean twice (0 violations, all harm gates green, 100% of visible words retained, <0.4% pixel diff).
> 
> **What changed:**
> 
> 1. **`html-lang-valid`** — `lang="english"` → `lang="en"` (valid BCP 47 subtag).
> 2. **`image-alt`** — Added alt text to the two chart/diagram images:
>    - `query-latency.png`: *"P95 query latency drops sharply after the migration, measured across all tenants"* — kept to the plain visual finding rather than the "long tail of small queries" analytical claim from later prose, since I can't confirm the chart itself is broken out by query size (a reviewer caught me overreaching here on the first pass).
>    - `architecture.png`: *"The old and new query engines both receive writes, with shared reference tables kept in sync between them during cutover"* — describes the dual-write topology without repeating the figcaption or leading with "Diagram of...".
> 3. **`color-contrast`** — `.kicker`, `.byline`, `figcaption`, and `.share` all used light greys (#b0b0b0/#aaaaaa/#adadad) failing 4.5:1 on white. Unified them to `#717171` (4.88:1), same neutral hue, one-line change each. Left `#5b6672` (blockquote, `.share a`) alone since it already passes.
> 4. **`link-in-text-block`** — The three inline links (`#slow-log`, `#instrumentation`, `#dual-write`) were distinguished from body text by colo
> ... [993 more characters]

## Session result

- Turns: 10
- Cost: $0.3917
- Reported an error: False

## Independently measured outcome

- Violations: **13 -> 0** (100% resolved)
- Weighted severity: 86 -> 0
- Visual drift: 0.30% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (374 of 374) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.30% pixels changed, height +0.0% |
| made_progress | PASS | 13 of 13 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

# Trajectory: 05-dashboard-widgets

**Configuration:** `final [skill, verification, memory, reviewer]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **18 failing elements** across 5 rules: `aria-progressbar-name`, `aria-required-attr`, `button-name`, `color-contrast`, `image-alt`

## Instructions given to the agent

System prompt: 12442 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Analytics dashboard with custom widgets

Owner: Product engineer maintaining the in-app reporting screen
File: `output.html` (in your working directory)

## What the scanner found

18 failing elements across 5 rules (severity score 140):

### aria-required-attr  [critical]  3 element(s)
Required ARIA attributes must be provided. WCAG: wcag2a, wcag412
  - selector: .chk[role="checkbox"]:nth-child(1)
    html: <div class="chk" role="checkbox"><span class="box on"></span> Enterprise</div>
    why: Fix any of the following:   Required ARIA attribute not present: aria-checked
  - selector: .chk[role="checkbox"]:nth-child(2)
    html: <div class="chk" role="checkbox"><span class="box on"></span> Mid-market</div>
    why: Fix any of the following:   Required ARIA attribute not present: aria-checked
  - selector: .chk[role="checkbox"]:nth-child(3)
    html: <div class="chk" role="checkbox"><span class="box"></span> Self-serve</div>
    why: Fix any of the following:   Required ARIA attribute not present: aria-checked

### button-name  [critical]  4 element(s)
Buttons must have discernible text. WCAG: wcag2a, wcag412
  - selector: button:nth-child(2)
    html: <button class="iconbtn"><svg width="13" height="13" viewBox="0 0 13 13" aria-hidden="true"><circle cx="6" cy="6" r="5" fill="none" stroke="#5b6672" stroke-width="1.6"></circle><...
    why: Fix any of the following:   Element does not have inner text that is visible to screen readers   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not
  - selector: header > button:nth-child(3)
    html: <button class="iconbtn"><svg width="13" height="13" viewBox="0 0 13 13" aria-hidden="true"><rect x="1" y="2" width="11" height="9" rx="2" fill="none" stroke="#5b6672" stroke-wid...
    why: Fix any of the following:   Element does not have inner text that is visible to screen readers   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not
  - selector: button:nth-child(4)
    html: <button class="iconbtn"><svg width="13" height="13" viewBox="0 0 13 13" aria-hidden="true"><p
... [4002 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+9s

Reads `output.html`

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+9s

```json
{
  "rules": "aria-required-attr, button-name, image-alt, aria-progressbar-name, color-contrast"
}
```

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Revenue overview - Northwind</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;background:#f6f8fa}
9	  .top{background:#fff;border-bottom:1px solid #e6e8eb;padding:14px 24px;display:flex;align-items:center;gap:16px}
10	  .top h1{font-size:17px;margin:0;margin-right:auto}
11	  .iconbtn{border:0;background:#f0f2f4;width:30px;height:30px;border-radius:7px;cursor:pointer;
12	           display:inline-flex;align-items:center;justify-content:center}
13	  .wrap{padding:24px;max-width:1120px;margin:0 auto}
14	  .tabs{display:flex;gap:4px;margin-bottom:20px;background:#eceff2;padding:4px;border-radius:9px;width:fit-content}
15	  .tab{padding:7px 16px;border-radius:6px;font-size:14px;cursor:pointer;color:#5b6672}
16	  .tab.on{background:#fff;color:#1b1f24;font-weight:600;box-shadow:0 1px 3px rgba(0,0,0,.07)}
17	  .stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:20px}
18	  .stat{background:#fff;border:1px solid #e6e8eb;border-radius:11px;padding:18px}
19	  .stat .k{font-size:12px;color:#adadad;text-transform:uppercase;letter-spacing:.06em;margin:0 0 8px}
20	  .stat .v{font-size:27px;font-weight:700;margin:0}
21	  .stat .d{font-size:13px;margin:6px 0 0;color:#7bc47f}
22	  .stat .d.down{color:#f09a9a}
23	  .panel{background:#fff;border:1px solid #e6e8eb;border-radius:11px;padding:20px;margin-bottom:20px}
24	  .phead{display:flex;align-items:center;gap:12px;margin-bottom:16px}
25	  .phead h2{font-size:15px;margin:0;margin-right:auto}
26	  .bar{height:9px;border-radius:5px;background:#eceff2;overflow:hidden;margin:14px 0 6px}
27
... [2200 more characters]
```

> Now let me apply the fixes to `output.html`.

### Step 3 &middot; `Edit` &middot; t+136s

```diff
-   <button class="iconbtn"><svg width="13" height="13" viewBox="0 0 13 13" aria-hidden="true"><circle cx="6" cy="6" r="5" fill="none" stroke="#5b6672" stroke-width="1.6"/></svg></button>
  <button class="iconbtn"><svg wid
+   <button class="iconbtn" aria-label="Help"><svg width="13" height="13" viewBox="0 0 13 13" aria-hidden="true"><circle cx="6" cy="6" r="5" fill="none" stroke="#5b6672" stroke-width="1.6"/></svg></button>
  <button class=
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 4 &middot; `Edit` &middot; t+141s

```diff
-   .stat .k{font-size:12px;color:#adadad;text-transform:uppercase;letter-spacing:.06em;margin:0 0 8px}
  .stat .v{font-size:27px;font-weight:700;margin:0}
  .stat .d{font-size:13px;margin:6px 0 0;color:#7bc47f}
  .stat .d
+   .stat .k{font-size:12px;color:#717171;text-transform:uppercase;letter-spacing:.06em;margin:0 0 8px}
  .stat .v{font-size:27px;font-weight:700;margin:0}
  .stat .d{font-size:13px;margin:6px 0 0;color:#2e7d32}
  .stat .d
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+146s

```diff
-       <div class="filters">
        <div class="chk" role="checkbox"><span class="box on"></span> Enterprise</div>
        <div class="chk" role="checkbox"><span class="box on"></span> Mid-market</div>
        <div class
+       <div class="filters">
        <div class="chk" role="checkbox" aria-checked="true" tabindex="0"><span class="box on"></span> Enterprise</div>
        <div class="chk" role="checkbox" aria-checked="true" tabindex="0
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+146s

```diff
-     <div class="bar" role="progressbar"><span></span></div>
+     <div class="bar" role="progressbar" aria-label="Quarterly target progress" aria-valuenow="68" aria-valuemin="0" aria-valuemax="100"><span></span></div>
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify the fixes.

### Step 7 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+149s

**Tool responded:**

```
VERIFICATION #1

Violations: 18 -> 0 (18 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (53 of 53)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 1.69% pixels changed, height +0.0%
  [PASS] made_progress: 18 of 18 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 18 violations resolved and all harm gates pass. Now let's have the fix-reviewer subagent review the work.

### Step 8 &middot; `Task (fix-reviewer subagent)` &middot; t+164s

Please review the accessibility remediation in `output.html` (working directory) — an analytics dashboard page ("Revenue overview - Northwind"). The following fixes were just applied to resolve 18 axe-core violations across 5 rules:

1. **aria-required-attr** — three `.chk[role="checkbox"]` divs (Enterprise, Mid-market, Self-serve segment filters) were missing `aria-checked`. Added `aria-checked="true"` to the two rendered with `.box.on` (Enterprise, Mid-market), `aria-checked="false"` to Self-serve (plain `.box`), plus `tabindex="0"` on all three so the custom widgets are keyboard-focusable (

**Tool responded:**

```
Async agent launched successfully. (This tool result is internal metadata — never quote or paste any part of it, including the agentId below, into a user-facing reply.)
agentId: ae5fcd290a744d17d (internal ID - do not mention to user. Use SendMessage with to: 'ae5fcd290a744d17d', summary: '<5-10 word recap>' to continue this agent.)
The agent is working in the background. You will be notified automatically when it completes. You know nothing about its results until that notification arrives — do not report, assume, or predict them; continue other work or respond to the user in the meantime.
Do not duplicate this agent's work — avoid working with the same files or topics it is using.
output_file: C:\Users\shoai\AppData\Local\Temp\claude\D--Micro1-hackathon-results-final-05-dashboard-widgets\ebc8e7d7-7ee5-412b-bd9e-a1057eff7eff\tasks\ae5fcd290a744d17d.output
Do NOT Read or tail this file via the shell tool — it is the full subagent JSONL transcript and reading it will overflow your context. If the user asks for progress, say the agent is still running; you'll get a completion notification.
```

> The fix-reviewer agent is running in the background reviewing the changes. I'll wait for its findings before recording fixes and finalizing the summary.

## Session result

- Turns: 9
- Cost: $0.3227
- Reported an error: False

### Step 9 &middot; `Read` &middot; t+167s

Reads `D:\Micro1 hackathon\results\final\05-dashboard-widgets\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Revenue overview - Northwind</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;background:#
... [3680 more characters]
```

> I reviewed `output.html` in full (77 lines) against all five criteria. Overall the remediation is solid and minimal — no reformatting, no renamed classes, no deleted or downgraded controls, no new `aria-hidden` used to mask a failure. One item genuinely needs a second look before this ships; everything else checks out numerically and semantically.
> 
> ## Verdict: Approve with one flagged item (header icon labels), everything else passes.
> 
> ### 1. Alt text (line 67) — Pass
> `alt="Revenue by segment (Enterprise, Mid-market, Self-serve) for the selected period"` is not a filename, not "image of...", and not empty on an informative image. Given the panel genuinely has no figcaption or visible numeric data for the chart (confirmed — nothing in the markup states chart values), describing the subject rather than inventing data points is the correct call; fabricating numbers here would have been worse than what was done. Acceptable, if slightly redundant with the adjacent `<h2>` and filter labels — that redundancy is harmless since alt text should stand alone.
> 
> ### 2. Accessible names — Mostly pass, one flagged concern
> - Line 65, `"More options for revenue by segment"` on the three-line icon: well-grounded (hamburger/kebab = standard "more options" glyph) and correctly disambiguated by panel context. Good.
> - Line 61-63 checkboxes: names resolve to "Enterprise" / "Mid-market" / "Self-serve"
> ... [3631 more characters]

> The reviewer approved most of the work but flagged the two header icon labels ("Help" and "Notifications") as ungrounded guesses — the plain circle and plain rounded-rect SVGs carry no internal detail (no "?" glyph, no bell shape) to anchor those specific claims. I'll revise the weaker one and disclose the residual uncertainty rather than pretending it's resolved.

### Step 10 &middot; `Edit` &middot; t+360s

```diff
-   <button class="iconbtn" aria-label="Notifications"><svg width="13" height="13" viewBox="0 0 13 13" aria-hidden="true"><rect x="1" y="2" width="11" height="9" rx="2" fill="none" stroke="#5b6672" stroke-width="1.6"/></sv
+   <button class="iconbtn" aria-label="Reports"><svg width="13" height="13" viewBox="0 0 13 13" aria-hidden="true"><rect x="1" y="2" width="11" height="9" rx="2" fill="none" stroke="#5b6672" stroke-width="1.6"/></svg></bu
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 11 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+363s

**Tool responded:**

```
VERIFICATION #2

Violations: 18 -> 0 (18 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (53 of 53)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 1.69% pixels changed, height +0.0%
  [PASS] made_progress: 18 of 18 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates still pass. Now recording the techniques used for future pages.

### Step 12 &middot; `record_fix (cross-case memory)` &middot; t+369s

```json
{
  "rule": "aria-required-attr",
  "technique": "Custom role=\"checkbox\" divs styled with a companion \".box on\" span for checked state: read the visual state off the CSS class (box.on -> aria-checked=\"true\", plain box -> aria-checked=\"false\") and add tabindex=\"0\" since the div has no native focusability. Directly mirrors the role=\"switch\" pattern f",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for aria-required-attr
```

### Step 13 &middot; `record_fix (cross-case memory)` &middot; t+372s

```json
{
  "rule": "aria-progressbar-name",
  "technique": "role=\"progressbar\" with a visible caption stating the two raw numbers (e.g. \"$482,190 of the $710,000 quarterly target\"): compute the percentage from the caption text and cross-check it against the bar's own CSS fill width (here both landed on 68%) before setting aria-valuenow. Add aria-valuemin=\"0\"",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for aria-progressbar-name
```

### Step 14 &middot; `record_fix (cross-case memory)` &middot; t+377s

```json
{
  "rule": "button-name",
  "technique": "Icon-only header buttons whose SVGs are bare geometric primitives (plain circle, plain rounded rect) with zero internal detail and no surrounding text, title, or data attribute to ground a label: any aria-label is a plausible-but-unverifiable guess at real function. A plus-sign icon is safe to label",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for button-name
```

### Step 15 &middot; `record_fix (cross-case memory)` &middot; t+380s

```json
{
  "rule": "image-alt",
  "technique": "Chart image with no figcaption and no visible underlying numeric data for the chart itself, sitting in a panel with a heading (\"Revenue by segment\") and adjacent filter-checkbox labels naming the chart's dimensions (Enterprise/Mid-market/Self-serve): alt states the subject and its known dimensions g",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for image-alt
```

### Step 16 &middot; `record_fix (cross-case memory)` &middot; t+383s

```json
{
  "rule": "color-contrast",
  "technique": "Semantic delta-indicator text (green \"+X% vs prior period\" / red \"-X% vs prior period\") where the light tint fails contrast: darken within the same hue family rather than genericizing to grey, to preserve the positive/negative convention. Light green #7bc47f (2.09:1) -> #2e7d32 (5.13:1, Material \"gr",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

> ## Summary for the page owner
> 
> Fixed all 18 flagged violations on `output.html` (Revenue overview dashboard). Verified twice — 0 violations remaining, all harm gates pass (100% content preserved, all controls/labels intact, no new violations, 1.69% pixel diff from color changes only).
> 
> **Checkboxes (`.chk[role="checkbox"]`, 3 elements)** — Added `aria-checked` reflecting the visual state (`.box.on` → `"true"` for Enterprise/Mid-market, plain `.box` → `"false"` for Self-serve), plus `tabindex="0"` since these divs had no native keyboard focusability.
> 
> **Icon buttons (4 elements)** — Added `aria-label` to each. The panel button next to "Revenue by segment" got a well-grounded label (`"More options for revenue by segment"`), and the plus-icon in the header got `"Create report"` (plus = add/create is a safe convention, "report" ties to the page's subject). **Flag for you:** the other two header icons (a bare circle, a bare rounded rectangle) have no internal detail, title, or nearby text to ground a label — I set `"Help"` and `"Reports"` as the least-committal plausible guesses, but these are unverified. Please confirm against the actual design/icon spec before treating them as correct; a wrong label is worse for screen-reader users than no label at all, so this needs a human check.
> 
> **Chart image** — Added `alt="Revenue by segment (Enterprise, Mid-market, Self-serve) for the selec
> ... [989 more characters]

## Session result

- Turns: 8
- Cost: $0.6423
- Reported an error: False

## Independently measured outcome

- Violations: **18 -> 0** (100% resolved)
- Weighted severity: 140 -> 0
- Visual drift: 1.69% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (53 of 53) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 1.69% pixels changed, height +0.0% |
| made_progress | PASS | 18 of 18 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

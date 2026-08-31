# Trajectory: 05-dashboard-widgets

**Configuration:** `v3 [skill, verification]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **18 failing elements** across 5 rules: `aria-progressbar-name`, `aria-required-attr`, `button-name`, `color-contrast`, `image-alt`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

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
... [3530 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `recall_fixes (cross-case memory)` &middot; t+25s

```json
{
  "rules": "aria-required-attr, button-name, image-alt, aria-progressbar-name, color-contrast"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

### Step 2 &middot; `Read` &middot; t+25s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\v3\05-dashboard-widgets.
```

### Step 3 &middot; `Read` &middot; t+28s

Reads `D:\Micro1 hackathon\results\v3\05-dashboard-widgets\output.html`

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

### Step 4 &middot; `recall_fixes (cross-case memory)` &middot; t+156s

```json
{
  "rules": "aria-required-attr, button-name, image-alt, aria-progressbar-name, color-contrast"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

> I'll proceed directly with the fixes since the recall tool isn't available in this session.

### Step 5 &middot; `Edit` &middot; t+172s

```diff
-   .stat .k{font-size:12px;color:#adadad;text-transform:uppercase;letter-spacing:.06em;margin:0 0 8px}
  .stat .v{font-size:27px;font-weight:700;margin:0}
  .stat .d{font-size:13px;margin:6px 0 0;color:#7bc47f}
  .stat .d
+   .stat .k{font-size:12px;color:#767676;text-transform:uppercase;letter-spacing:.06em;margin:0 0 8px}
  .stat .v{font-size:27px;font-weight:700;margin:0}
  .stat .d{font-size:13px;margin:6px 0 0;color:#2f6a33}
  .stat .d
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\05-dashboard-widgets\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+176s

```diff
-   <button class="iconbtn"><svg width="13" height="13" viewBox="0 0 13 13" aria-hidden="true"><circle cx="6" cy="6" r="5" fill="none" stroke="#5b6672" stroke-width="1.6"/></svg></button>
  <button class="iconbtn"><svg wid
+   <button class="iconbtn" aria-label="Help"><svg width="13" height="13" viewBox="0 0 13 13" aria-hidden="true"><circle cx="6" cy="6" r="5" fill="none" stroke="#5b6672" stroke-width="1.6"/></svg></button>
  <button class=
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\05-dashboard-widgets\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+180s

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
The file D:\Micro1 hackathon\results\v3\05-dashboard-widgets\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+182s

```diff
-     <div class="phead"><h2>Quarterly target</h2></div>
    <div class="bar" role="progressbar"><span></span></div>
+     <div class="phead"><h2 id="qtr-target-heading">Quarterly target</h2></div>
    <div class="bar" role="progressbar" aria-labelledby="qtr-target-heading" aria-valuenow="482190" aria-valuemin="0" aria-valuemax="710000" 
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\05-dashboard-widgets\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify the fixes.

### Step 9 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+185s

**Tool responded:**

```
VERIFICATION #1

Violations: 18 -> 0 (18 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (53 of 53)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 1.71% pixels changed, height +0.0%
  [PASS] made_progress: 18 of 18 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 18 violations resolved, all harm gates pass, page content and layout preserved.

### Step 10 &middot; `record_fix (cross-case memory)` &middot; t+199s

```json
{
  "rule": "color-contrast",
  "technique": "Darkened foreground while preserving hue via HSL: neutral grey #adadad -> #767676 (4.54:1), light green #7bc47f -> #2f6a33 (~6.5:1), light red/pink #f09a9a -> #b21a1a (~6.9:1). Applied to .stat .k, .stat .d, .stat .d.down, .muted.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 11 &middot; `record_fix (cross-case memory)` &middot; t+200s

```json
{
  "rule": "aria-required-attr",
  "technique": "Added aria-checked (true/false matching .box.on state) plus tabindex=0 for keyboard focusability on custom div[role=checkbox] filter controls.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 12 &middot; `record_fix (cross-case memory)` &middot; t+202s

```json
{
  "rule": "aria-progressbar-name",
  "technique": "Gave the panel h2 an id and referenced it via aria-labelledby on role=progressbar; also added aria-valuenow/min/max and aria-valuetext derived from the already-known $482,190/$710,000 figures for a complete, non-duplicative accessible name.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 13 &middot; `record_fix (cross-case memory)` &middot; t+203s

```json
{
  "rule": "button-name",
  "technique": "Added aria-label describing the action (Help, Settings, Add widget, Chart options) to icon-only buttons; inner svgs already had aria-hidden=true so no double-announcement.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 14 &middot; `record_fix (cross-case memory)` &middot; t+203s

```json
{
  "rule": "image-alt",
  "technique": "Wrote alt text describing the chart's subject and current filter state (segment breakdown, 30-day window, Enterprise/Mid-market active) since no specific data values were available in the surrounding copy.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

> ## Summary
> 
> All 18 reported violations are fixed; `verify_fix` confirms 0 remaining violations and all harm gates pass (content, affordances, visual appearance, and no new regressions).
> 
> **Changes made to `output.html`:**
> 
> 1. **`aria-required-attr`** (3 segment filter checkboxes) — Added `aria-checked="true"`/`"false"` matching each control's visual `.box.on` state (Enterprise: true, Mid-market: true, Self-serve: false). Also added `tabindex="0"` since these are custom `role="checkbox"` widgets that were previously unfocusable — a real keyboard-access gap the scanner didn't separately flag but is part of the same defect.
> 
> 2. **`button-name`** (4 icon-only buttons) — Added `aria-label` describing the action rather than the icon: "Help" (circle), "Settings" (rounded rect), "Add widget" (plus), and "Chart options" (the hamburger-style icon in the segment panel header). The inner `<svg>`s already had `aria-hidden="true"`, so no double-announcement.
> 
> 3. **`image-alt`** (revenue chart) — Added alt text describing the chart's subject and current state: "Monthly revenue trend by customer segment over the last 30 days, filtered to Enterprise and Mid-market." No underlying data values were available in the surrounding markup to cite specifics.
> 
> 4. **`aria-progressbar-name`** (quarterly target bar) — Linked the bar to the existing "Quarterly target" heading via `aria-labelledby` (gave the
> ... [893 more characters]

## Session result

- Turns: 15
- Cost: $0.4989
- Reported an error: False

## Independently measured outcome

- Violations: **18 -> 0** (100% resolved)
- Weighted severity: 140 -> 0
- Visual drift: 1.71% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (53 of 53) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 1.71% pixels changed, height +0.0% |
| made_progress | PASS | 18 of 18 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

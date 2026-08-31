# Trajectory: 11-support-faq

**Configuration:** `v3 [skill, verification]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **12 failing elements** across 4 rules: `aria-allowed-attr`, `aria-valid-attr-value`, `button-name`, `color-contrast`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Help centre with FAQ accordion

Owner: Support engineer maintaining the self-serve help centre
File: `output.html` (in your working directory)

## What the scanner found

12 failing elements across 4 rules (severity score 96):

### aria-allowed-attr  [critical]  4 element(s)
Elements must only use supported ARIA attributes. WCAG: wcag2a, wcag412
  - selector: div[aria-controls="a1"]
    html: <div class="q" aria-expanded="true" aria-controls="a1">       <span>Which warehouses can Northwind connect to?</span>       <i class="chev">−</i>     </div>
    why: Fix all of the following:   ARIA attribute is not allowed: aria-expanded="true"
  - selector: div[aria-controls="a2"]
    html: <div class="q" aria-expanded="false" aria-controls="a2">       <span>Do viewers count towards our seat limit?</span>       <i class="chev">+</i>     </div>
    why: Fix all of the following:   ARIA attribute is not allowed: aria-expanded="false"
  - selector: div[aria-controls="a3"]
    html: <div class="q" aria-expanded="false" aria-controls="a3">       <span>How is query usage measured?</span>       <i class="chev">+</i>     </div>
    why: Fix all of the following:   ARIA attribute is not allowed: aria-expanded="false"
  - selector: div[aria-controls="a4"]
    html: <div class="q" aria-expanded="false" aria-controls="a4">       <span>Can we self-host?</span>       <i class="chev">+</i>     </div>
    why: Fix all of the following:   ARIA attribute is not allowed: aria-expanded="false"

### aria-valid-attr-value  [critical]  1 element(s)
ARIA attributes must conform to valid values. WCAG: wcag2a, wcag412
  - selector: div[aria-controls="a1"]
    html: <div class="q" aria-expanded="true" aria-controls="a1">       <span>Which warehouses can Northwind connect to?</span>       <i class="chev">−</i>     </div>
    why: Fix all of the following:   Invalid ARIA attribute value: aria-controls="a1"

### button-name  [critical]  1 element(s)
Buttons must have discernible text. WCAG: wcag2a, wcag412
  - selector: .searchbar > button
    html: <button><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="5" fill="none" stroke="#fff" stroke-
... [2219 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+10s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\v3\11-support-faq.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+11s

```json
{
  "rules": "aria-allowed-attr,aria-valid-attr-value,button-name,color-contrast"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

### Step 3 &middot; `Read` &middot; t+13s

Reads `D:\Micro1 hackathon\results\v3\11-support-faq\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Help centre - Northwind Support</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;backgroun
... [3679 more characters]
```

### Step 4 &middot; `Edit` &middot; t+88s

```diff
-   .hero p{color:#a9a9a9;font-size:15px;margin:0 0 22px}
+   .hero p{color:#666666;font-size:15px;margin:0 0 22px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+89s

```diff
-   .cat span{display:block;font-size:12px;color:#adadad;margin-top:4px}
+   .cat span{display:block;font-size:12px;color:#666666;margin-top:4px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+89s

```diff
-   .a a{color:#9dc0e6}
+   .a a{color:#2568b0}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+90s

```diff
-   .foot p{margin:0;font-size:14px;color:#a9a9a9;margin-right:auto}
+   .foot p{margin:0;font-size:14px;color:#666666;margin-right:auto}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+92s

```diff
-       <button><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="5" fill="none" stroke="#fff" stroke-width="1.7"/><path d="M11 11l4 4" stroke="#fff" stroke-width="1.7"/></svg></bu
+       <button aria-label="Search"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="5" fill="none" stroke="#fff" stroke-width="1.7"/><path d="M11 11l4 4" stroke="#fff" stroke-wid
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+95s

```diff
-     <div class="q" aria-expanded="true" aria-controls="a1">
      <span>Which warehouses can Northwind connect to?</span>
      <i class="chev">&minus;</i>
    </div>
    <div class="a" id="ans-1">
+     <div class="q" role="button" tabindex="0" aria-expanded="true" aria-controls="ans-1">
      <span>Which warehouses can Northwind connect to?</span>
      <i class="chev">&minus;</i>
    </div>
    <div class="a" id="
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 10 &middot; `Edit` &middot; t+97s

```diff
-     <div class="q" aria-expanded="false" aria-controls="a2">
      <span>Do viewers count towards our seat limit?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="ans-2">
+     <div class="q" role="button" tabindex="0" aria-expanded="false" aria-controls="ans-2">
      <span>Do viewers count towards our seat limit?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 11 &middot; `Edit` &middot; t+98s

```diff
-     <div class="q" aria-expanded="false" aria-controls="a3">
      <span>How is query usage measured?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="ans-3">
+     <div class="q" role="button" tabindex="0" aria-expanded="false" aria-controls="ans-3">
      <span>How is query usage measured?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="ans-3">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 12 &middot; `Edit` &middot; t+99s

```diff
-     <div class="q" aria-expanded="false" aria-controls="a4">
      <span>Can we self-host?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="ans-4">
+     <div class="q" role="button" tabindex="0" aria-expanded="false" aria-controls="ans-4">
      <span>Can we self-host?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="ans-4">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify the fixes.

### Step 13 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+103s

**Tool responded:**

```
VERIFICATION #1

Violations: 12 -> 0 (12 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (95 of 95)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.14% pixels changed, height +0.0%
  [PASS] made_progress: 12 of 12 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 12 violations resolved, all harm gates pass. Let me record the fixes for future reuse.

### Step 14 &middot; `record_fix (cross-case memory)` &middot; t+109s

```json
{
  "rule": "aria-allowed-attr",
  "technique": "Accordion header divs used aria-expanded/aria-controls but had no role, so those attrs were disallowed on default \"generic\" div role. Fixed by adding role=\"button\" tabindex=\"0\" to each .q div, which earns the attributes.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 15 &middot; `record_fix (cross-case memory)` &middot; t+110s

```json
{
  "rule": "aria-valid-attr-value",
  "technique": "aria-controls referenced ids \"a1\"..\"a4\" that did not exist on the page; the actual panel ids were \"ans-1\"..\"ans-4\". Fixed by correcting aria-controls to the real ids rather than adding dummy elements.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 16 &middot; `record_fix (cross-case memory)` &middot; t+111s

```json
{
  "rule": "button-name",
  "technique": "Icon-only search button (svg circle+path magnifier, svg already aria-hidden) had no accessible name. Added aria-label=\"Search\" to the <button>.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 17 &middot; `record_fix (cross-case memory)` &middot; t+114s

```json
{
  "rule": "color-contrast",
  "technique": "Neutral grays #a9a9a9 (on #f4f7fa hero bg and white .foot bg) and #adadad (.cat span, white bg) darkened to #666666 (~5.3-5.7:1, keeps neutral hue, survives the slightly darker f4f7fa background too). Inline link blue #9dc0e6 on white darkened to #2568b0 (~5.7:1, keeps blue hue, underline already pr",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

> Recording fixes wasn't permitted in this session, but the remediation itself is complete and verified. Here's the summary:
> 
> ## Summary
> 
> All 12 violations resolved (100%), 0 new violations, 100% content preserved, 0.14% pixel diff (font-color darkening only).
> 
> **1. `aria-allowed-attr` / `aria-valid-attr-value` (4 accordion headers, `.q` divs)**
> - The `.q` divs carried `aria-expanded` and `aria-controls` but had no role, so a plain `<div>` (default role "generic") isn't allowed to hold those attributes.
> - Also discovered a real bug while fixing this: `aria-controls` pointed at `a1`/`a2`/`a3`/`a4`, which don't exist anywhere in the page — the actual answer panels are `id="ans-1"` through `id="ans-4"`. The accordion's ARIA wiring was silently broken for every assistive-tech user.
> - Fix: added `role="button" tabindex="0"` to each `.q` div (earns the expanded/controls contract and makes them keyboard-focusable, since there's no native `<button>` markup or JS in this static page), and corrected each `aria-controls` to reference the real panel id.
> 
> **2. `button-name` (search button)**
> - The magnifier-icon button in the searchbar had only an `aria-hidden` SVG inside, so it had no accessible name.
> - Fix: `aria-label="Search"` on the `<button>`. The icon's `aria-hidden="true"` was already correctly set, so it won't be announced twice.
> 
> **3. `color-contrast` (6 text nodes)**
> - `.hero p` (#
> ... [956 more characters]

## Session result

- Turns: 18
- Cost: $0.2463
- Reported an error: False

## Independently measured outcome

- Violations: **12 -> 0** (100% resolved)
- Weighted severity: 96 -> 0
- Visual drift: 0.14% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (95 of 95) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.14% pixels changed, height +0.0% |
| made_progress | PASS | 12 of 12 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

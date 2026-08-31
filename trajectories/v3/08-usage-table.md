# Trajectory: 08-usage-table

**Configuration:** `v3 [skill, verification]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **18 failing elements** across 5 rules: `aria-allowed-attr`, `button-name`, `color-contrast`, `label`, `select-name`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Usage and billing table

Owner: Engineer maintaining the account admin area
File: `output.html` (in your working directory)

## What the scanner found

18 failing elements across 5 rules (severity score 140):

### aria-allowed-attr  [critical]  3 element(s)
Elements must only use supported ARIA attributes. WCAG: wcag2a, wcag412
  - selector: td[aria-sort="none"]:nth-child(1)
    html: <td aria-sort="none">Workspace             <button class="sort"><svg width="9" height="9" viewBox="0 0 9 9" aria-hidden="true"><path d="M4.5 1v7M2 5.5l2.5 2.5L7 5.5" stroke="#8a...
    why: Fix all of the following:   ARIA attribute is not allowed: aria-sort="none"
  - selector: .num[aria-sort="none"]:nth-child(4)
    html: <td class="num" aria-sort="none">Queries             <button class="sort"><svg width="9" height="9" viewBox="0 0 9 9" aria-hidden="true"><path d="M4.5 1v7M2 5.5l2.5 2.5L7 5.5" s...
    why: Fix all of the following:   ARIA attribute is not allowed: aria-sort="none"
  - selector: .num[aria-sort="none"]:nth-child(6)
    html: <td class="num" aria-sort="none">Amount             <button class="sort"><svg width="9" height="9" viewBox="0 0 9 9" aria-hidden="true"><path d="M4.5 1v7M2 5.5l2.5 2.5L7 5.5" st...
    why: Fix all of the following:   ARIA attribute is not allowed: aria-sort="none"

### button-name  [critical]  3 element(s)
Buttons must have discernible text. WCAG: wcag2a, wcag412
  - selector: td[aria-sort="none"]:nth-child(1) > .sort
    html: <button class="sort"><svg width="9" height="9" viewBox="0 0 9 9" aria-hidden="true"><path d="M4.5 1v7M2 5.5l2.5 2.5L7 5.5" stroke="#8a949e" stroke-width="1.3" fill="none"></path...
    why: Fix any of the following:   Element does not have inner text that is visible to screen readers   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not
  - selector: .num[aria-sort="none"]:nth-child(4) > .sort
    html: <button class="sort"><svg width="9" height="9" viewBox="0 0 9 9" aria-hidden="true"><path d="M4.5 1v7M2 5.5l2.5 2.5L7 5.5" stroke="#8a949e" stroke-width="1.3" fill="none"></path...
    why: Fix any of the following:   Element does
... [3493 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+12s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\v3\08-usage-table.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+12s

```json
{
  "rules": "aria-allowed-attr,button-name,label,select-name,color-contrast"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

### Step 3 &middot; `Read` &middot; t+14s

Reads `D:\Micro1 hackathon\results\v3\08-usage-table\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Usage and billing - Northwind</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;background:
... [3680 more characters]
```

### Step 4 &middot; `Edit` &middot; t+103s

```diff
-   .lede{color:#a8a8a8;font-size:14px;margin:0 0 24px}
+   .lede{color:#6a6a6a;font-size:14px;margin:0 0 24px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\08-usage-table\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+104s

```diff
-   .export{margin-left:auto;padding:9px 16px;background:#2f7ed8;color:#fff;border:0;border-radius:8px;
+   .export{margin-left:auto;padding:9px 16px;background:#1f66b8;color:#fff;border:0;border-radius:8px;
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\08-usage-table\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+106s

```diff
-   thead td{font-weight:700;color:#3c4650;border-bottom:2px solid #e6e8eb;background:#fbfcfd}
+   thead th{font-weight:700;color:#3c4650;border-bottom:2px solid #e6e8eb;background:#fbfcfd}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\08-usage-table\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+108s

```diff
-   .sub{color:#b0b0b0;font-size:12px;display:block;margin-top:2px}
  .tag{font-size:12px;padding:2px 8px;border-radius:20px;background:#eef6ff;color:#8ab6e8}
  .tag.over{background:#fff2f2;color:#eda2a2}
  tfoot td{font-w
+   .sub{color:#6e6e6e;font-size:12px;display:block;margin-top:2px}
  .tag{font-size:12px;padding:2px 8px;border-radius:20px;background:#eef6ff;color:#2568b3}
  .tag.over{background:#fff2f2;color:#b23b3b}
  tfoot td{font-w
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\08-usage-table\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now the structural/markup fixes: labeling the search input and select, header cells, and sort buttons.

### Step 8 &middot; `Edit` &middot; t+112s

```diff
-       <span style="font-size:13px;font-weight:600;color:#3c4650">Filter by workspace</span><input type="text" class="search" name="q">
      <select name="period">
        <option>March 2026</option>
        <option>Febr
+       <label for="workspace-search" style="font-size:13px;font-weight:600;color:#3c4650">Filter by workspace</label><input type="text" id="workspace-search" class="search" name="q">
      <select name="period" aria-label
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\08-usage-table\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+121s

```diff
-         <tr>
          <td aria-sort="none">Workspace
            <button class="sort"><svg width="9" height="9" viewBox="0 0 9 9" aria-hidden="true"><path d="M4.5 1v7M2 5.5l2.5 2.5L7 5.5" stroke="#8a949e" stroke-width="
+         <tr>
          <th scope="col" aria-sort="none">Workspace
            <button class="sort" aria-label="Sort by workspace"><svg width="9" height="9" viewBox="0 0 9 9" aria-hidden="true" focusable="false"><path d="
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\08-usage-table\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify the fix.

### Step 10 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+122s

**Tool responded:**

```
VERIFICATION #1

Violations: 18 -> 0 (18 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (97 of 97)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.16% pixels changed, height +0.0%
  [PASS] made_progress: 18 of 18 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 18 violations resolved, all harm gates pass. Let me record the useful techniques and give the summary.

### Step 11 &middot; `record_fix (cross-case memory)` &middot; t+131s

```json
{
  "rule": "aria-allowed-attr",
  "technique": "td[aria-sort] in a table header row: convert the header td elements to th scope=\"col\" (aria-sort is valid on th, not td). This also fixes the underlying semantic defect of headers marked up as td.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 12 &middot; `record_fix (cross-case memory)` &middot; t+133s

```json
{
  "rule": "button-name",
  "technique": "Icon-only sort button (svg aria-hidden inside): add aria-label=\"Sort by {column}\" to the button, and add focusable=\"false\" to the inner svg to prevent double announcement.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 13 &middot; `record_fix (cross-case memory)` &middot; t+134s

```json
{
  "rule": "label",
  "technique": "Existing visible <span> sitting before the input already said \"Filter by workspace\" - converted it to <label for=\"workspace-search\"> and added matching id to the input instead of adding aria-label.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 14 &middot; `record_fix (cross-case memory)` &middot; t+135s

```json
{
  "rule": "select-name",
  "technique": "No visible label text existed for the period select (nearby text belonged to a different field) - used aria-label=\"Billing period\" describing its purpose.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 15 &middot; `record_fix (cross-case memory)` &middot; t+137s

```json
{
  "rule": "color-contrast",
  "technique": "Darkened foreground only, keeping hue: .lede #a8a8a8->#6a6a6a on #f6f8fa; .sub/.note #b0b0b0->#6e6e6e on white; .tag text #8ab6e8->#2568b3 on #eef6ff; .tag.over text #eda2a2->#b23b3b on #fff2f2; .export button darkened background #2f7ed8->#1f66b8 keeping white text. All computed to land 5:1+ for mar",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

> Recording tool isn't granted permission — no matter, the fixes are already applied and verified. Here's the summary.
> 
> ## Summary
> 
> All 18 violations fixed; verification shows 0 violations remaining, 100% content preserved, all affordances preserved, no new violations, and only 0.16% pixel diff (from the darkened colors).
> 
> **aria-allowed-attr / table semantics (3 elements)**
> The three sortable column headers were markup as `<td aria-sort="none">`, but `aria-sort` isn't a valid attribute on `<td>`. Converted the entire header row from `<td>` to `<th scope="col">` (all six header cells, not just the three with `aria-sort`, so the row is structurally consistent). This is also the correct semantic fix per WCAG — table column headers belong in `<th>`. Updated the `thead td { ... }` CSS rule to `thead th { ... }` so the visual style is unchanged.
> 
> **button-name (3 elements)**
> The sort buttons contain only an `aria-hidden` SVG arrow, giving no accessible name. Added `aria-label="Sort by workspace"`, `"Sort by queries"`, `"Sort by amount"` to each button (naming the action, not the icon), and added `focusable="false"` to the inner SVGs to avoid double announcement in older browsers.
> 
> **label (1 element)**
> The search input's visible caption ("Filter by workspace") was a plain `<span>`, not programmatically associated. Converted it to `<label for="workspace-search">` and added `id="workspa
> ... [1006 more characters]

## Session result

- Turns: 16
- Cost: $0.3065
- Reported an error: False

## Independently measured outcome

- Violations: **18 -> 0** (100% resolved)
- Weighted severity: 140 -> 0
- Visual drift: 0.16% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (97 of 97) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.16% pixels changed, height +0.0% |
| made_progress | PASS | 18 of 18 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

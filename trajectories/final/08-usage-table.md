# Trajectory: 08-usage-table

**Configuration:** `final [skill, verification, memory, reviewer]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **18 failing elements** across 5 rules: `aria-allowed-attr`, `button-name`, `color-contrast`, `label`, `select-name`

## Instructions given to the agent

System prompt: 15065 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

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
... [3965 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+9s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\final\08-usage-table.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+10s

```json
{
  "rules": "aria-allowed-attr, button-name, label, select-name, color-contrast"
}
```

**Tool responded:**

```
## What earlier pages in this run already taught you

Techniques that passed verification on earlier pages:
- **button-name**: Icon-only "info" buttons next to feature list items: aria-label="More information about &lt;the specific feature text this button sits beside&gt;" for each one individually (not a generic "info" or "more details" repeated 5x) — disambiguates identical-looking buttons and is action-shaped. (held up on 1 page)
- **color-contrast**: Muted grey body/caption text #a0a0a0 on white (2.62:1) -> #717171 (4.88:1), same hue, one property, fixes every element sharing the class. Colored CTA button background #2f7ed8 with white text (4.12:1) -> darken bg to #286ebe (5.17:1), keep white text and hue; left a sibling darker variant (#1a5fa8, already 6.47:1) untouched rather than overwriting it. Badge with white text on light gold bg #ffd166 (near 1:1) -> keep bg, change text to dark same-hue #5c3d00 (6.85:1) instead of darkening the brand-colored background. (held up on 1 page)
- **color-contrast**: Multiple unrelated grey text classes (.kicker #b0b0b0, .byline #aaaaaa, figcaption #adadad, .share #aaaaaa) all on white, all normal-weight small/medium text -> unified all to #717171 (4.88:1), same neutral hue, one property change per selector. Left a visually similar but already-compliant color (#5b6672 used by blockquote and .share a, ~5.85:1) untouched. (held up on 1 page)
- **button-name**: Icon-only header buttons whose SVGs are bare geometric primitives (plain circle, plain rounded rect) with zero internal detail and no surrounding text, title, or data attribute to ground a label: any aria-label is a plausible-but-unverifiable guess at real function. A plus-sign icon is safe to label confidently ("Create report" — plus is a near-universal add/create convention
... [2200 more characters]
```

### Step 3 &middot; `Glob` &middot; t+11s

```json
{
  "pattern": "output.html"
}
```

**Tool responded:**

```
output.html
```

### Step 4 &middot; `Read` &middot; t+13s

Reads `output.html`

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

### Step 5 &middot; `Edit` &middot; t+91s

```diff
-   .lede{color:#a8a8a8;font-size:14px;margin:0 0 24px}
+   .lede{color:#595959;font-size:14px;margin:0 0 24px}
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+92s

```diff
-   .export{margin-left:auto;padding:9px 16px;background:#2f7ed8;color:#fff;border:0;border-radius:8px;
          font-size:14px;font-weight:600;font-family:inherit;cursor:pointer}
+   .export{margin-left:auto;padding:9px 16px;background:#286ebe;color:#fff;border:0;border-radius:8px;
          font-size:14px;font-weight:600;font-family:inherit;cursor:pointer}
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+93s

```diff
-   thead td{font-weight:700;color:#3c4650;border-bottom:2px solid #e6e8eb;background:#fbfcfd}
+   thead th{font-weight:700;color:#3c4650;border-bottom:2px solid #e6e8eb;background:#fbfcfd}
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+96s

```diff
-   .sub{color:#b0b0b0;font-size:12px;display:block;margin-top:2px}
  .tag{font-size:12px;padding:2px 8px;border-radius:20px;background:#eef6ff;color:#8ab6e8}
  .tag.over{background:#fff2f2;color:#eda2a2}
  tfoot td{font-w
+   .sub{color:#717171;font-size:12px;display:block;margin-top:2px}
  .tag{font-size:12px;padding:2px 8px;border-radius:20px;background:#eef6ff;color:#1a5fa8}
  .tag.over{background:#fff2f2;color:#b23b3b}
  tfoot td{font-w
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+98s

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
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 10 &middot; `Edit` &middot; t+104s

```diff
-           <td aria-sort="none">Workspace
            <button class="sort"><svg width="9" height="9" viewBox="0 0 9 9" aria-hidden="true"><path d="M4.5 1v7M2 5.5l2.5 2.5L7 5.5" stroke="#8a949e" stroke-width="1.3" fill="no
+           <th scope="col" aria-sort="none">Workspace
            <button class="sort" aria-label="Sort by Workspace"><svg width="9" height="9" viewBox="0 0 9 9" aria-hidden="true"><path d="M4.5 1v7M2 5.5l2.5 2.5L7 5.5" s
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> All edits applied. Now let's verify.

### Step 11 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+106s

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

> All gates pass on the first attempt. Now let's have the fix-reviewer subagent review the page.

### Step 12 &middot; `Task (fix-reviewer subagent)` &middot; t+125s

Review the accessibility remediation work in output.html (a "Usage and billing" admin table page, working directory: D:\Micro1 hackathon\results\final\08-usage-table).

Context: this page had 18 axe-core violations across 5 rules, now fixed:
1. aria-allowed-attr (3x): The thead row cells had aria-sort="none" on <td> elements, which is invalid since aria-sort is only allowed on elements with role columnheader/rowheader. Fix: converted all 6 header cells in the thead from <td> to <th scope="col">, keeping aria-sort="none" on the 3 sortable ones (Workspace, Queries, Amount). Updated the CSS selec

### Step 13 &middot; `Read` &middot; t+127s

Reads `D:\Micro1 hackathon\results\final\08-usage-table\output.html`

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
... [3671 more characters]
```

### Step 14 &middot; `Grep` &middot; t+178s

```json
{
  "pattern": "aria-hidden|role=|tabindex|<img|alt=",
  "path": "D:\\Micro1 hackathon\\results\\final\\08-usage-table\\output.html",
  "output_mode": "content",
  "-n": true
}
```

**Tool responded:**

```
51:            <button class="sort" aria-label="Sort by Workspace"><svg width="9" height="9" viewBox="0 0 9 9" aria-hidden="true"><path d="M4.5 1v7M2 5.5l2.5 2.5L7 5.5" stroke="#8a949e" stroke-width="1.3" fill="none"/></svg></button>
56:            <button class="sort" aria-label="Sort by Queries"><svg width="9" height
... [376 more characters]
```

> The reviewer found no issues. Let's run a final verification to confirm everything still holds, then record the fixes.

### Step 15 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+195s

**Tool responded:**

```
VERIFICATION #2

Violations: 18 -> 0 (18 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (97 of 97)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.16% pixels changed, height +0.0%
  [PASS] made_progress: 18 of 18 violation nodes resolved

Clean: no violations left and no harm done.
```

> All clean. Now recording the techniques used.

### Step 16 &middot; `record_fix (cross-case memory)` &middot; t+202s

```json
{
  "rule": "aria-allowed-attr",
  "technique": "Sortable table header cells were plain <td aria-sort=\"none\"> \u2014 aria-sort is only valid on elements with role columnheader/rowheader, which <td> lacks. Converted all 6 cells in the thead row (not just the 3 sortable ones) from <td> to <th scope=\"col\">, keeping aria-sort=\"none\" only on the 3 that had ",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for aria-allowed-attr
```

### Step 17 &middot; `record_fix (cross-case memory)` &middot; t+204s

```json
{
  "rule": "button-name",
  "technique": "Icon-only sort buttons (chevron SVG, aria-hidden already on svg) sitting directly after each sortable table header's text: aria-label=\"Sort by <column name>\" (Workspace/Queries/Amount) \u2014 grounded by the header text the button is physically inside/next to, action-shaped, disambiguated per column. Sam",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for button-name
```

### Step 18 &middot; `record_fix (cross-case memory)` &middot; t+206s

```json
{
  "rule": "label",
  "technique": "Filter-by-workspace text input had a sibling <span style=\"...\">Filter by workspace</span> already visually styled as a label. Converted to <label for=\"workspace-search\" style=\"...\">, added matching id=\"workspace-search\" to the input. Zero visual change, reuses existing visible text instead of adding",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for label
```

### Step 19 &middot; `record_fix (cross-case memory)` &middot; t+208s

```json
{
  "rule": "select-name",
  "technique": "Billing-period <select> sat between an unrelated labeled search input and an \"Export CSV\" button with no adjacent visible label text of its own to connect. Fell back to aria-label=\"Billing period\" directly on the select, grounded by the page's own <p class=\"lede\">\"Billing period 1 - 31 March 2026...",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for select-name
```

### Step 20 &middot; `record_fix (cross-case memory)` &middot; t+213s

```json
{
  "rule": "color-contrast",
  "technique": "On a page with body/page background #f6f8fa (not pure white), muted lede text #a8a8a8 (2.23:1) -> #595959 (~6.58:1 on f6f8fa) rather than the usual #717171 anchor, deliberately going one step darker than the on-white anchor to keep margin since the slightly darker background eats into the ratio (#71",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

> ## Summary
> 
> Fixed all 18 violations on the usage/billing table. Verified clean on the first pass (18/18 resolved, 0 new violations, 100% content and affordances preserved, 0.16% pixel diff), and confirmed again by an independent fix-reviewer pass with no findings.
> 
> **What changed:**
> 
> 1. **`aria-allowed-attr` (3)** — The `<thead>` row was built from `<td>` elements carrying `aria-sort="none"`, which isn't a valid attribute on `<td>` (it requires role columnheader/rowheader). Converted all 6 header cells to `<th scope="col">`, keeping `aria-sort="none"` on the 3 sortable ones. Updated the `thead td` CSS rule to `thead th` so styling is unchanged. This also happens to be the correct general fix for "headers marked up as td" — not just a patch for the ARIA error.
> 
> 2. **`button-name` (3)** — The icon-only sort buttons (chevron SVGs, already `aria-hidden`) got `aria-label="Sort by Workspace"`, `"Sort by Queries"`, `"Sort by Amount"`, grounded by the header text each sits beside.
> 
> 3. **`label` (1)** — The workspace filter input had a styled `<span>` acting as a visual label but never wired up. Converted it to `<label for="workspace-search">` and added `id="workspace-search"` to the input — no visual change.
> 
> 4. **`select-name` (1)** — The billing-period `<select>` had no adjacent label text of its own (it sits between the search box and Export CSV). Added `aria-label="Billing period"`
> ... [815 more characters]

## Session result

- Turns: 19
- Cost: $0.4738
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

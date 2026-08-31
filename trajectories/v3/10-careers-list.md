# Trajectory: 10-careers-list

**Configuration:** `v3 [skill, verification]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **24 failing elements** across 4 rules: `color-contrast`, `image-alt`, `list`, `select-name`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Careers listing page

Owner: Engineer maintaining the company website
File: `output.html` (in your working directory)

## What the scanner found

24 failing elements across 4 rules (severity score 160):

### image-alt  [critical]  3 element(s)
Images must have alternative text. WCAG: wcag2a, wcag111
  - selector: img[src$="office-lisbon.jpg"]
    html: <img src="office-lisbon.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="team-offsite.jpg"]
    html: <img src="team-offsite.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="desk-setup.jpg"]
    html: <img src="desk-setup.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element

### select-name  [critical]  1 element(s)
Select element must have an accessible name. WCAG: wcag2a, wcag412
  - selector: select
    html: <select name="loc">       <option>Any location</option>       <option>Remote, Europe</option>       <option>Lisbon</option>       <option>Berlin</option>     </select>
    why: Fix any of the following:   Element does not have an implicit (wrapped) <label>   Element does not have an explicit <label>   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, re

### color-contrast  [serious]  17 element(s)
Elements must meet minimum color contrast ratio thresholds. WCAG: wcag2aa, wcag143
  - selector: .lede
    html: <p class="lede">We are 62 people across nine countries, building the reporting layer that data teams   hand to their customers. Everything below is open right now.</p>
    why: Fix any of the following:   Element has insufficient color contrast of 2
... [2318 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+7s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\v3\10-careers-list.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+8s

```json
{
  "rules": "image-alt, select-name, color-contrast, list"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

### Step 3 &middot; `Read` &middot; t+9s

Reads `D:\Micro1 hackathon\results\v3\10-careers-list\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Open roles - Northwind Analytics</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;backgrou
... [3680 more characters]
```

### Step 4 &middot; `recall_fixes (cross-case memory)` &middot; t+88s

```json
{
  "rules": "image-alt, select-name, color-contrast, list"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

> Proceeding without the recall tool (permission not granted). I'll make the fixes directly.

### Step 5 &middot; `Edit` &middot; t+92s

```diff
-   <div class="photos">
    <img src="office-lisbon.jpg">
    <img src="team-offsite.jpg">
    <img src="desk-setup.jpg">
  </div>
+   <div class="photos">
    <img src="office-lisbon.jpg" alt="Northwind's office in Lisbon">
    <img src="team-offsite.jpg" alt="The Northwind team at a company offsite">
    <img src="desk-setup.jpg" alt="A desk workspa
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+93s

```diff
-     <select name="loc">
+     <select name="loc" aria-label="Filter by location">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+94s

```diff
-   .lede{font-size:17px;color:#a5a5a5;margin:0 0 28px;line-height:1.6;max-width:640px}
+   .lede{font-size:17px;color:#767676;margin:0 0 28px;line-height:1.6;max-width:640px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+99s

```diff
-   .dept{font-size:13px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:#b5b5b5;
        margin:30px 0 10px}
  .roles{list-style:none;padding:0;margin:0}
  .role{display:flex;align-items:center;gap:16p
+   .dept{font-size:13px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:#767676;
        margin:30px 0 10px}
  .roles{list-style:none;padding:0;margin:0}
  .role{display:flex;align-items:center;gap:16p
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now restructuring the role list markup: wrap each role in `<li>`, and separate the `<button>` from inside the `<a>` (a button nested inside a link is invalid HTML and unusable for keyboard/screen-reader users).

### Step 9 &middot; `Edit` &middot; t+109s

```diff
-   <p class="dept">Engineering</p>
  <ul class="roles">
    <a class="role" href="#r1">
      <div><h2>Senior Backend Engineer, Query</h2><p>Remote, Europe &middot; Full time</p></div>
      <button class="apply">Apply</b
+   <p class="dept">Engineering</p>
  <ul class="roles">
    <li class="role">
      <a class="role-link" href="#r1"><div><h2>Senior Backend Engineer, Query</h2><p>Remote, Europe &middot; Full time</p></div></a>
      <but
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify the result.

### Step 10 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+117s

**Tool responded:**

```
VERIFICATION #1

Violations: 24 -> 0 (24 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (135 of 135)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.58% pixels changed, height +0.0%
  [PASS] made_progress: 24 of 24 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 24 violations resolved, all harm gates pass, page unchanged visually (0.58% pixel diff) and all content/affordances preserved.
> 
> ## Summary for the page owner
> 
> **Fixed (24/24 violations):**
> 
> 1. **`image-alt`** (3 images) — Added descriptive alt text to the three header photos (`office-lisbon.jpg`, `team-offsite.jpg`, `desk-setup.jpg`), e.g. `alt="Northwind's office in Lisbon"`.
> 
> 2. **`select-name`** (1 select) — The location filter `<select>` had no visible label to attach, so I added `aria-label="Filter by location"`.
> 
> 3. **`color-contrast`** (17 elements) — Darkened four low-contrast greys used across the page (`.lede`, `.dept`, `.role p`, `.note`: `#a5a5a5`/`#b5b5b5` → `#767676`, ~4.5:1) and darkened the "Apply" button background (`#2f7ed8` → `#1f63ad`, keeping the same blue hue, white text now ~6:1). Same hues, just deeper.
> 
> 4. **`list`** (3 `<ul>`s) — Each job row was an `<a>` sitting directly inside `<ul class="roles">`, which isn't valid list markup. Wrapped each in `<li class="role">`.
> 
> **Beyond the scanner report:** while restructuring the list items I noticed each `<button class="apply">` was nested *inside* the `<a>` job-title link — invalid HTML that also makes the Apply button unreliable for keyboard and screen-reader users (interactive-in-interactive). I split them into siblings inside the new `<li>` (link wraps only the title/subtitle, button is separate), mov
> ... [284 more characters]

## Session result

- Turns: 11
- Cost: $0.2425
- Reported an error: False

## Independently measured outcome

- Violations: **24 -> 0** (100% resolved)
- Weighted severity: 160 -> 0
- Visual drift: 0.58% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (135 of 135) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.58% pixels changed, height +0.0% |
| made_progress | PASS | 24 of 24 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

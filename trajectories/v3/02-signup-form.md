# Trajectory: 02-signup-form

**Configuration:** `v3 [skill, verification]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **12 failing elements** across 5 rules: `autocomplete-valid`, `button-name`, `color-contrast`, `label`, `select-name`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Account signup form

Owner: Full-stack developer who owns the growth funnel
File: `output.html` (in your working directory)

## What the scanner found

12 failing elements across 5 rules (severity score 100):

### button-name  [critical]  1 element(s)
Buttons must have discernible text. WCAG: wcag2a, wcag412
  - selector: button
    html: <button type="submit" class="submit"><span aria-hidden="true">→</span></button>
    why: Fix any of the following:   Element does not have inner text that is visible to screen readers   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not

### label  [critical]  5 element(s)
Form elements must have labels. WCAG: wcag2a, wcag412
  - selector: input[name="first"]
    html: <input type="text" name="first" autocomplete="given-name">
    why: Fix any of the following:   Element does not have an implicit (wrapped) <label>   Element does not have an explicit <label>   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, re
  - selector: input[name="last"]
    html: <input type="text" name="last" autocomplete="family-name">
    why: Fix any of the following:   Element does not have an implicit (wrapped) <label>   Element does not have an explicit <label>   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, re
  - selector: input[type="email"]
    html: <input type="email" name="email" autocomplete="email address">
    why: Fix any of the following:   Element does not have an implicit (wrapped) <label>   Element does not have an explicit <label>   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, re
  - selector: input[type="password"]
    html: <input type="password" name="password" autocomplete="new-password">
    why: Fix any of the following:   Element does not have an implicit (wrapped) <label>   Element does not have an explicit <label>   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, re
  - ...and 1 more element(s) failing the same rule

### select-name  [critical]  1 element(s)
... [2825 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+12s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\v3\02-signup-form.
```

### Step 2 &middot; `Read` &middot; t+14s

Reads `D:\Micro1 hackathon\results\v3\02-signup-form\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Create your account - Northwind</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;background:#f6f8fa;font-family:-apple-system,Segoe UI,Roboto,sans-serif;colo
... [3309 more characters]
```

### Step 3 &middot; `recall_fixes (cross-case memory)` &middot; t+68s

```json
{
  "rules": "button-name,label,select-name,autocomplete-valid,color-contrast"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

### Step 4 &middot; `Edit` &middot; t+71s

```diff
-   .lede{color:#9b9b9b;font-size:15px;margin:0 0 28px}
+   .lede{color:#767676;font-size:15px;margin:0 0 28px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+74s

```diff
-   .hint{font-size:13px;color:#a5a5a5;margin:6px 0 0}
  .err{font-size:13px;color:#ef8a8a;margin:6px 0 0}
+   .hint{font-size:13px;color:#767676;margin:6px 0 0}
  .err{font-size:13px;color:#c0392b;margin:6px 0 0}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+77s

```diff
-   .fine{font-size:13px;color:#9b9b9b;margin:18px 0 0;text-align:center}
+   .fine{font-size:13px;color:#767676;margin:18px 0 0;text-align:center}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now the form field labels, autocomplete fix, select label, and button name:

### Step 7 &middot; `Edit` &middot; t+84s

```diff
-       <div class="row">
        <span class="lbl">First name <span class="req">*</span></span>
        <input type="text" name="first" autocomplete="given-name">
      </div>
      <div class="row">
        <span class="
+       <div class="row">
        <label class="lbl" for="first">First name <span class="req">*</span></label>
        <input type="text" id="first" name="first" autocomplete="given-name">
      </div>
      <div class="ro
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now the submit button name:

### Step 8 &middot; `Edit` &middot; t+87s

```diff
-     <button type="submit" class="submit"><span aria-hidden="true">&rarr;</span></button>
+     <button type="submit" class="submit" aria-label="Create account"><span aria-hidden="true">&rarr;</span></button>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Let's review the full file to confirm correctness before verifying.

### Step 9 &middot; `Read` &middot; t+88s

Reads `D:\Micro1 hackathon\results\v3\02-signup-form\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Create your account - Northwind</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;background:#f6f8fa;font-family:-apple-system,Segoe UI,Roboto,sans-serif;colo
... [3483 more characters]
```

### Step 10 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+102s

**Tool responded:**

```
VERIFICATION #1

Violations: 12 -> 1 (11 resolved, 92%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (78 of 78)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.10% pixels changed, height +0.0%
  [PASS] made_progress: 11 of 12 violation nodes resolved

No harm done. Violations still remain - keep going if they are repairable, and say so in your summary if any genuinely are not.

1 failing elements across 1 rules (severity score 10):

### label  [critical]  1 element(s)
Form elements must have labels. WCAG: wcag2a, wcag412
  - selector: input[name="news"]
    html: <input type="checkbox" name="news">
    why: Fix any of the following:   Element does not have an implicit (wrapped) <label>   Element does not have an explicit <label>   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, re

Rules axe could not decide automatically (needs review, not counted as violations): color-contrast
```

> One more label to fix — the newsletter checkbox uses a plain `<span>` instead of a connected `<label>`:

### Step 11 &middot; `Edit` &middot; t+109s

```diff
-       <div class="opt"><input type="checkbox" name="news"><span>Send me product updates once a month.</span></div>
+       <div class="opt"><input type="checkbox" name="news" id="news"><label for="news">Send me product updates once a month.</label></div>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 12 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+111s

**Tool responded:**

```
VERIFICATION #2

Violations: 12 -> 0 (12 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (78 of 78)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.10% pixels changed, height +0.0%
  [PASS] made_progress: 12 of 12 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 12 violations resolved, all harm gates pass. Summary for the developer:
> 
> ## What I changed
> 
> **Labels (6 fields, `label` + `select-name`)**
> Every field's visible label was a plain `<span class="lbl">` with no programmatic connection to its input. I converted each to a real `<label for="...">` and added a matching `id` on the control: `first`, `last`, `email`, `password`, `size`, `source`, and the "news" checkbox. No visual change — `.lbl` styling still applies since it's just a selector on the class, and labels now also make the text clickable for the checkboxes, which is a small usability bonus.
> 
> **Submit button (`button-name`)**
> The submit button only contained an `aria-hidden` arrow glyph, so it had no accessible name. Added `aria-label="Create account"` describing the action, and left the visible arrow as-is.
> 
> **Autocomplete token (`autocomplete-valid`)**
> `autocomplete="email address"` isn't a valid token — changed to `autocomplete="email"`.
> 
> **Color contrast (`color-contrast`, 4 elements)**
> - `.lede`, `.hint`, `.fine`: `#9b9b9b` / `#a5a5a5` → `#767676` (4.54:1 on white), same neutral grey hue, just darkened enough to pass AA for the 13–15px body copy.
> - `.err`: `#ef8a8a` → `#c0392b` (~5.4:1). Kept it in the red family since it's an error message; the pastel salmon simply can't reach 4.5:1 on white at any reasonable saturation, so it's a deeper red rather than pink.
> 
> ##
> ... [577 more characters]

## Session result

- Turns: 13
- Cost: $0.4613
- Reported an error: False

## Independently measured outcome

- Violations: **12 -> 0** (100% resolved)
- Weighted severity: 100 -> 0
- Visual drift: 0.10% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (78 of 78) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.10% pixels changed, height +0.0% |
| made_progress | PASS | 12 of 12 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

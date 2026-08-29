# Trajectory: 02-signup-form

**Configuration:** `final [skill, verification, memory, reviewer]`  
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
... [3297 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+8s

Reads `D:\Micro1-hackathon\output.html`

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+8s

```json
{
  "rules": "button-name, label, select-name, autocomplete-valid, color-contrast"
}
```

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\final\02-signup-form.
```

### Step 3 &middot; `Read` &middot; t+9s

Reads `D:\Micro1 hackathon\results\final\02-signup-form\output.html`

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

### Step 4 &middot; `Edit` &middot; t+66s

```diff
-   .lede{color:#9b9b9b;font-size:15px;margin:0 0 28px}
+   .lede{color:#6b6b6b;font-size:15px;margin:0 0 28px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+67s

```diff
-   .hint{font-size:13px;color:#a5a5a5;margin:6px 0 0}
  .err{font-size:13px;color:#ef8a8a;margin:6px 0 0}
+   .hint{font-size:13px;color:#6b6b6b;margin:6px 0 0}
  .err{font-size:13px;color:#b33a3a;margin:6px 0 0}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+68s

```diff
-   .fine{font-size:13px;color:#9b9b9b;margin:18px 0 0;text-align:center}
+   .fine{font-size:13px;color:#6b6b6b;margin:18px 0 0;text-align:center}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+74s

```diff
-       <div class="row">
        <span class="lbl">First name <span class="req">*</span></span>
        <input type="text" name="first" autocomplete="given-name">
      </div>
      <div class="row">
        <span class="
+       <div class="row">
        <label class="lbl" for="first">First name <span class="req">*</span></label>
        <input type="text" name="first" id="first" autocomplete="given-name">
      </div>
      <div class="ro
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+75s

```diff
-     <button type="submit" class="submit"><span aria-hidden="true">&rarr;</span></button>
+     <button type="submit" class="submit" aria-label="Create account"><span aria-hidden="true">&rarr;</span></button>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> All edits applied. Now let's verify.

### Step 9 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+77s

**Tool responded:**

```
VERIFICATION #1

Violations: 12 -> 1 (11 resolved, 92%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (78 of 78)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.13% pixels changed, height +0.0%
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

> One remaining violation: the "news" checkbox lacks a label. Let me fix it the same way the adjacent `tos` checkbox already works.

### Step 10 &middot; `Read` &middot; t+89s

Reads `D:\Micro1 hackathon\results\final\02-signup-form\output.html`

**Tool responded:**

```
72	    <fieldset>
73	      <div class="opt"><input type="checkbox" name="tos" id="tos"><label for="tos">I agree to the terms of service and the privacy policy.</label></div>
74	      <div class="opt"><input type="checkbox" name="news"><span>Send me product updates once a month.</span></div>
75	    </fieldset>
```

### Step 11 &middot; `Edit` &middot; t+92s

```diff
-       <div class="opt"><input type="checkbox" name="news"><span>Send me product updates once a month.</span></div>
+       <div class="opt"><input type="checkbox" name="news" id="news"><label for="news">Send me product updates once a month.</label></div>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 12 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+93s

**Tool responded:**

```
VERIFICATION #2

Violations: 12 -> 0 (12 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (78 of 78)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.13% pixels changed, height +0.0%
  [PASS] made_progress: 12 of 12 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 12 violations resolved, all harm gates pass. Now let's get the fix-reviewer subagent to check semantic quality.

### Step 13 &middot; `Task (fix-reviewer subagent)` &middot; t+108s

Review the accessibility fixes applied to D:\Micro1 hackathon\results\final\02-signup-form\output.html (an account signup form).

Context: axe-core originally flagged 12 violations across 5 rules: button-name (icon-only submit button), label (missing labels on first/last/email/password/source inputs and the "news" checkbox), select-name (company size select), autocomplete-valid (email field had autocomplete="email address" which is not a valid token), and color-contrast (4 elements: .lede intro paragraph, .err error message, .hint password hint, .fine "already have an account" footer text — al

### Step 14 &middot; `Read` &middot; t+109s

Reads `D:\Micro1 hackathon\results\final\02-signup-form\output.html`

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
... [3506 more characters]
```

> Good catch from the reviewer — the `.req` asterisk (marks required fields) shares the same failing red as `.err` did, but wasn't in the original axe report. It's a genuine WCAG 1.4.3 failure I should fix since I've now noticed it.

### Step 15 &middot; `Edit` &middot; t+214s

```diff
-   .req{color:#ef8a8a}
+   .req{color:#b33a3a}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\02-signup-form\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 16 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+215s

**Tool responded:**

```
VERIFICATION #3

Violations: 12 -> 0 (12 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (78 of 78)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.13% pixels changed, height +0.0%
  [PASS] made_progress: 12 of 12 violation nodes resolved

Clean: no violations left and no harm done.
```

> All clean. Now recording the techniques used for future pages.

### Step 17 &middot; `record_fix (cross-case memory)` &middot; t+221s

```json
{
  "rule": "label",
  "technique": "Convert existing visible `<span class=\"lbl\">`/`<span>` sibling text into a `<label for=\"fieldId\">`, adding a matching `id` (equal to the field's `name`) on the input/select/checkbox. Zero visual change since label styling class is preserved.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for label
```

### Step 18 &middot; `record_fix (cross-case memory)` &middot; t+222s

```json
{
  "rule": "select-name",
  "technique": "Same as label rule: convert the preceding `<span class=\"lbl\">` to `<label for=\"selectId\">` and add matching `id` to the `<select>`.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for select-name
```

### Step 19 &middot; `record_fix (cross-case memory)` &middot; t+223s

```json
{
  "rule": "button-name",
  "technique": "Icon-only submit button (arrow glyph in aria-hidden span, no visible text): add aria-label=\"Create account\" describing the action to the native <button>. Left the aria-hidden glyph untouched since the button already had an implicit role.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for button-name
```

### Step 20 &middot; `record_fix (cross-case memory)` &middot; t+224s

```json
{
  "rule": "autocomplete-valid",
  "technique": "autocomplete=\"email address\" is not a valid WHATWG token; the valid token is just \"email\". Simple value swap, no markup restructuring.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for autocomplete-valid
```

### Step 21 &middot; `record_fix (cross-case memory)` &middot; t+228s

```json
{
  "rule": "color-contrast",
  "technique": "Neutral grey body text (#9b9b9b and #a5a5a5 variants) on white: darken to #6b6b6b -> 5.32:1, safely clears 4.5:1 AA (better margin than the #767676/4.54:1 anchor which is borderline). Coral/red text (#ef8a8a) on white: darken while keeping G=B (pure red/pink hue, no shift toward orange) to #b33a3a -",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

> ## Summary
> 
> Fixed all 12 flagged violations in `output.html` (signup form), plus one related issue the reviewer caught. Final verification: **12/12 violations resolved, 0 new violations, 100% content preserved, 0.13% pixel diff.**
> 
> **What changed:**
> 
> 1. **Labels (6 fields: first, last, email, password, source, company-size select, plus the "news" checkbox found during verify)** — converted the existing visible `<span class="lbl">`/`<span>` text into real `<label for="...">` elements, with matching `id`s added to each control. No visual change; labels are now clickable, which is a bonus. Followed the pattern already used by the "tos" checkbox on the page.
> 
> 2. **Submit button** — added `aria-label="Create account"` to the icon-only submit button (it only contained an `aria-hidden` arrow glyph). Left the glyph as decorative.
> 
> 3. **autocomplete-valid** — `autocomplete="email address"` isn't a real token; changed to `autocomplete="email"`.
> 
> 4. **Color contrast (4 flagged + 1 unflagged)**:
>    - `.lede`, `.fine`, `.hint` grey text: `#9b9b9b`/`#a5a5a5` → `#6b6b6b` (5.32:1 on white, clears AA with margin)
>    - `.err` red text: `#ef8a8a` → `#b33a3a` (5.86:1), kept it in the same red family (no hue shift toward orange)
>    - `.req` (the required-field `*` marker) shared the identical failing red but wasn't in axe's original list — the fix-reviewer subagent flagged it, and since it's the sa
> ... [656 more characters]

## Session result

- Turns: 21
- Cost: $0.6056
- Reported an error: False

## Independently measured outcome

- Violations: **12 -> 0** (100% resolved)
- Weighted severity: 100 -> 0
- Visual drift: 0.13% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (78 of 78) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.13% pixels changed, height +0.0% |
| made_progress | PASS | 12 of 12 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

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
    html: <button type="submit" class="submit"><span aria-hidden="true">â†’</span></button>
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

### select-name  [critical]  1 element(
... [3299 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+10s

Reads `output.html`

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

### Step 2 &middot; `ToolSearch` &middot; t+10s

```json
{
  "query": "select:mcp__curbcut__recall_fixes,mcp__curbcut__record_fix,mcp__curbcut__verify_fix,mcp__curbcut__scan_page",
  "max_results": 4
}
```

### Step 3 &middot; `recall_fixes (cross-case memory)` &middot; t+12s

```json
{
  "rules": "button-name,label,select-name,autocomplete-valid,color-contrast"
}
```

**Tool responded:**

```
Nothing recorded yet for those rules. You are the first page to hit them; record what works.
```

### Step 4 &middot; `Edit` &middot; t+87s

```diff
-   .lede{color:#9b9b9b;font-size:15px;margin:0 0 28px}
+   .lede{color:#707070;font-size:15px;margin:0 0 28px}
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+88s

```diff
-   .hint{font-size:13px;color:#a5a5a5;margin:6px 0 0}
  .err{font-size:13px;color:#ef8a8a;margin:6px 0 0}
+   .hint{font-size:13px;color:#707070;margin:6px 0 0}
  .err{font-size:13px;color:#c94343;margin:6px 0 0}
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+89s

```diff
-   .fine{font-size:13px;color:#9b9b9b;margin:18px 0 0;text-align:center}
  .req{color:#ef8a8a}
+   .fine{font-size:13px;color:#707070;margin:18px 0 0;text-align:center}
  .req{color:#c94343}
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+90s

```diff
-         <span class="lbl">First name <span class="req">*</span></span>
        <input type="text" name="first" autocomplete="given-name">
+         <label class="lbl" for="first">First name <span class="req">*</span></label>
        <input type="text" name="first" id="first" autocomplete="given-name">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+91s

```diff
-         <span class="lbl">Last name <span class="req">*</span></span>
        <input type="text" name="last" autocomplete="family-name">
+         <label class="lbl" for="last">Last name <span class="req">*</span></label>
        <input type="text" name="last" id="last" autocomplete="family-name">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+92s

```diff
-       <span class="lbl">Work email <span class="req">*</span></span>
      <input type="email" name="email" autocomplete="email address">
+       <label class="lbl" for="email">Work email <span class="req">*</span></label>
      <input type="email" name="email" id="email" autocomplete="email">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 10 &middot; `Edit` &middot; t+94s

```diff
-       <span class="lbl">Password <span class="req">*</span></span>
      <input type="password" name="password" autocomplete="new-password">
+       <label class="lbl" for="password">Password <span class="req">*</span></label>
      <input type="password" name="password" id="password" autocomplete="new-password">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 11 &middot; `Edit` &middot; t+94s

```diff
-       <span class="lbl">Company size</span>
      <select name="size">
+       <label class="lbl" for="size">Company size</label>
      <select name="size" id="size">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 12 &middot; `Edit` &middot; t+95s

```diff
-       <span class="lbl">How did you hear about us?</span>
      <input type="text" name="source" placeholder="Optional">
+       <label class="lbl" for="source">How did you hear about us?</label>
      <input type="text" name="source" id="source" placeholder="Optional">
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 13 &middot; `Edit` &middot; t+96s

```diff
-     <button type="submit" class="submit"><span aria-hidden="true">&rarr;</span></button>
+     <button type="submit" class="submit" aria-label="Create account"><span aria-hidden="true">&rarr;</span></button>
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> All edits applied. Now let's verify.

### Step 14 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+98s

**Tool responded:**

```
VERIFICATION #1

Violations: 12 -> 1 (11 resolved, 92%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (78 of 78)
  [PASS] structure_preserved: no elements removed
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.11% pixels changed, height +0.0%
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

> One remaining violation — the "news" checkbox uses a plain `<span>` instead of a `<label>`. Fixing it the same way as the `tos` checkbox already on the page.

### Step 15 &middot; `Edit` &middot; t+109s

```diff
-       <div class="opt"><input type="checkbox" name="news"><span>Send me product updates once a month.</span></div>
+       <div class="opt"><input type="checkbox" name="news" id="news"><label for="news">Send me product updates once a month.</label></div>
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 16 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+111s

**Tool responded:**

```
VERIFICATION #2

Violations: 12 -> 0 (12 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (78 of 78)
  [PASS] structure_preserved: no elements removed
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.11% pixels changed, height +0.0%
  [PASS] made_progress: 12 of 12 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates pass with 0 violations remaining. Now let's have the fix-reviewer subagent review the page.

### Step 17 &middot; `Task (fix-reviewer subagent)` &middot; t+129s

Please review the accessibility fixes applied to `output.html` in the current working directory (an "Account signup form" page). This is a production page, not a fixture.

Context on what was changed, so you can judge whether each fix is semantically correct (not just scanner-satisfying):

1. **button-name**: The submit button `<button type="submit" class="submit"><span aria-hidden="true">&rarr;</span></button>` had no accessible name (just an aria-hidden arrow glyph). Added `aria-label="Create account"` to the button.

2. **label / select-name** (6 form controls total): These fields previousl

### Step 18 &middot; `Read` &middot; t+131s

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

> The reviewer found the fixes correct and minimal, with no blocking issues. It flagged two pre-existing gaps that axe doesn't catch but the remediation guidance calls out explicitly: the `.err` and `.hint` messages aren't programmatically associated with their inputs via `aria-describedby`. I'll fix those too since they're low-risk, visually invisible changes that genuinely help screen reader users.

### Step 19 &middot; `Edit` &middot; t+219s

```diff
-       <input type="email" name="email" id="email" autocomplete="email">
      <p class="err">Enter a company email address.</p>
+       <input type="email" name="email" id="email" autocomplete="email" aria-describedby="email-error">
      <p class="err" id="email-error">Enter a company email address.</p>
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 20 &middot; `Edit` &middot; t+220s

```diff
-       <input type="password" name="password" id="password" autocomplete="new-password">
      <p class="hint">At least 12 characters, with one number and one symbol.</p>
+       <input type="password" name="password" id="password" autocomplete="new-password" aria-describedby="password-hint">
      <p class="hint" id="password-hint">At least 12 characters, with one number and one symbol.</p
```

**Tool responded:**

```
The file output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> I deliberately did not add `aria-invalid="true"` to the email field — this is static markup with no JS driving real-time validation state, and asserting invalidity unconditionally could mislead assistive tech before the user has even typed anything. `aria-describedby` alone safely exposes the hint/error text without asserting a state we can't verify.
> 
> Let's re-verify after this final round.

### Step 21 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+223s

**Tool responded:**

```
VERIFICATION #3

Violations: 12 -> 0 (12 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (78 of 78)
  [PASS] structure_preserved: no elements removed
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.11% pixels changed, height +0.0%
  [PASS] made_progress: 12 of 12 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates still pass, 0 violations. Now recording the fixes.

### Step 22 &middot; `record_fix (cross-case memory)` &middot; t+230s

```json
{
  "rule": "button-name",
  "technique": "Icon-only submit button with an aria-hidden arrow glyph inside: add aria-label to the &lt;button&gt; describing the action (e.g. \"Create account\", matched to the page's own h1 wording), leave the decorative inner span aria-hidden.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for button-name
```

### Step 23 &middot; `record_fix (cross-case memory)` &middot; t+232s

```json
{
  "rule": "label",
  "technique": "Page used visible &lt;span class=\"lbl\"&gt;Text&lt;/span&gt; (or bare &lt;span&gt;) next to each input/select instead of a real label. Converted each span to &lt;label class=\"lbl\" for=\"ID\"&gt;, added a matching id=\"ID\" (derived from the field's name attribute) to the input/select. Zero visual change ",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for label
```

### Step 24 &middot; `record_fix (cross-case memory)` &middot; t+233s

```json
{
  "rule": "select-name",
  "technique": "Same as label fix: convert the adjacent &lt;span class=\"lbl\"&gt; to &lt;label for=\"ID\"&gt; and add id=\"ID\" to the &lt;select&gt;.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for select-name
```

### Step 25 &middot; `record_fix (cross-case memory)` &middot; t+234s

```json
{
  "rule": "autocomplete-valid",
  "technique": "autocomplete=\"email address\" is not a WHATWG token; the valid token is autocomplete=\"email\". Swap the invalid multi-word value for the correct single token.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for autocomplete-valid
```

### Step 26 &middot; `record_fix (cross-case memory)` &middot; t+236s

```json
{
  "rule": "color-contrast",
  "technique": "Neutral grey body/meta text on white (#9b9b9b ~2.77:1, #a5a5a5 ~2.46:1): darken to #707070 (~4.94:1 on white), hue preserved since R=G=B. Reused the same #707070 across .lede/.hint/.fine for consistency.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

### Step 27 &middot; `record_fix (cross-case memory)` &middot; t+238s

```json
{
  "rule": "color-contrast",
  "technique": "Light red/salmon error text on white (#ef8a8a ~2.42:1, hue 0 since G=B): darken to #c94343 (~4.81:1 on white), keeps pure red hue (R&gt;G=B). Also proactively applied to a sibling .req (required-field asterisk) that shared the identical failing color but wasn't in the axe report, to avoid a latent c",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

> ## Summary
> 
> Fixed all 12 reported violations in `output.html` (the account signup form). Final scan: **12 → 0 violations**, all harm gates pass (content, structure, visual appearance, and progress all preserved — 0.11% pixel diff is just the darker text colors).
> 
> **What changed:**
> 
> 1. **`button-name`** — The arrow-only submit button had no accessible name. Added `aria-label="Create account"` to the `<button>` (matches the page's own "Create your account" heading), left the decorative `&rarr;` glyph `aria-hidden`.
> 
> 2. **`label` / `select-name`** (6 fields) — Every field (First name, Last name, Work email, Password, Company size, "How did you hear about us?", plus the "Send me product updates" checkbox) used a plain `<span class="lbl">` next to the control instead of a real `<label>`. Converted each span to `<label for="ID">` and added a matching `id` to the input/select, derived from its
> ... [1785 more characters]

## Session result

- Turns: 27
- Cost: $0.4961
- Reported an error: False

## Independently measured outcome

- Violations: **12 -> 0** (100% resolved)
- Weighted severity: 100 -> 0
- Visual drift: 0.11% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (78 of 78) |
| structure_preserved | PASS | no elements removed |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.11% pixels changed, height +0.0% |
| made_progress | PASS | 12 of 12 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

# Trajectory: 09-login-page

**Configuration:** `final [skill, verification, memory, reviewer]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **18 failing elements** across 5 rules: `autocomplete-valid`, `button-name`, `color-contrast`, `image-alt`, `label`

## Instructions given to the agent

System prompt: 20169 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Sign-in page with SSO options

Owner: Platform engineer who owns authentication
File: `output.html` (in your working directory)

## What the scanner found

18 failing elements across 5 rules (severity score 148):

### button-name  [critical]  4 element(s)
Buttons must have discernible text. WCAG: wcag2a, wcag412
  - selector: .peek
    html: <button class="peek"><svg width="15" height="15" viewBox="0 0 15 15" aria-hidden="true"><path d="M1 7.5S3.6 3 7.5 3 14 7.5 14 7.5 11.4 12 7.5 12 1 7.5 1 7.5z" fill="none" stroke...
    why: Fix any of the following:   Element does not have inner text that is visible to screen readers   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not
  - selector: button:nth-child(1)
    html: <button><img src="google.svg" width="18" height="18"></button>
    why: Fix any of the following:   Element does not have inner text that is visible to screen readers   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not
  - selector: button:nth-child(2)
    html: <button><img src="microsoft.svg" width="18" height="18"></button>
    why: Fix any of the following:   Element does not have inner text that is visible to screen readers   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not
  - selector: .sso > button:nth-child(3)
    html: <button><img src="okta.svg" width="18" height="18"></button>
    why: Fix any of the following:   Element does not have inner text that is visible to screen readers   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not

### image-alt  [critical]  4 element(s)
Images must have alternative text. WCAG: wcag2a, wcag111
  - selector: img[src$="logo.svg"]
    html: <img src="logo.svg" width="22" height="22">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references
... [4421 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+9s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\final\09-login-page.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+9s

```json
{
  "rules": "button-name,image-alt,label,autocomplete-valid,color-contrast"
}
```

**Tool responded:**

```
## What earlier pages in this run already taught you

Techniques that passed verification on earlier pages:
- **button-name**: Icon-only "info" buttons next to feature list items: aria-label="More information about &lt;the specific feature text this button sits beside&gt;" for each one individually (not a generic "info" or "more details" repeated 5x) — disambiguates identical-looking buttons and is action-shaped. (held up on 1 page)
- **image-alt**: Payment-method brand logos (Visa/Mastercard/Amex/Stripe) in a footer strip with no surrounding text: alt is just the brand name ("Visa", "Mastercard", "American Express", "Stripe"), not "X logo" or "image of X". Convention for brand-mark images. (held up on 1 page)
- **color-contrast**: Muted grey body/caption text #a0a0a0 on white (2.62:1) -> #717171 (4.88:1), same hue, one property, fixes every element sharing the class. Colored CTA button background #2f7ed8 with white text (4.12:1) -> darken bg to #286ebe (5.17:1), keep white text and hue; left a sibling darker variant (#1a5fa8, already 6.47:1) untouched rather than overwriting it. Badge with white text on light gold bg #ffd166 (near 1:1) -> keep bg, change text to dark same-hue #5c3d00 (6.85:1) instead of darkening the brand-colored background. (held up on 1 page)
- **image-alt**: Informative inline chart/diagram images with an adjacent figcaption already stating the topic (e.g. "P95 query latency before and after the migration"): write alt text that states only the verifiable visual finding (e.g. direction of the trend), not analytical conclusions drawn from later prose that the image may not actually depict (a reviewer flagged an over-specific claim about "long tail of small queries" as unverifiable from a simple before/after chart — trimmed it back to the plain visual
... [2200 more characters]
```

### Step 3 &middot; `Glob` &middot; t+12s

```json
{
  "pattern": "output.html"
}
```

**Tool responded:**

```
output.html
```

### Step 4 &middot; `Read` &middot; t+14s

Reads `D:\Micro1 hackathon\results\final\09-login-page\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Sign in - Northwind</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;background:#fff;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;
9
... [3680 more characters]
```

### Step 5 &middot; `Edit` &middot; t+84s

```diff
-   .lede{color:#a6a6a6;font-size:14px;margin:0 0 26px}
+   .lede{color:#717171;font-size:14px;margin:0 0 26px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+91s

```diff
-   .alert{background:#fdf1f1;border:1px solid #f7dcdc;border-radius:8px;padding:10px 12px;
         font-size:13px;color:#eb9a9a;margin-bottom:16px}
  .between{display:flex;align-items:center;justify-content:space-between
+   .alert{background:#fdf1f1;border:1px solid #f7dcdc;border-radius:8px;padding:10px 12px;
         font-size:13px;color:#b23b3b;margin-bottom:16px}
  .between{display:flex;align-items:center;justify-content:space-between
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+97s

```diff
-     <p class="brand"><img src="logo.svg" width="22" height="22"> Northwind</p>
    <h1>Sign in</h1>
    <p class="lede">Use the email address your workspace was created with.</p>

    <div class="alert">That password did
+     <p class="brand"><img src="logo.svg" width="22" height="22" alt=""> Northwind</p>
    <h1>Sign in</h1>
    <p class="lede">Use the email address your workspace was created with.</p>

    <div class="alert">That passw
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+99s

```diff
-       <button><img src="google.svg" width="18" height="18"></button>
      <button><img src="microsoft.svg" width="18" height="18"></button>
      <button><img src="okta.svg" width="18" height="18"></button>
+       <button><img src="google.svg" width="18" height="18" alt="Sign in with Google"></button>
      <button><img src="microsoft.svg" width="18" height="18" alt="Sign in with Microsoft"></button>
      <button><img src="
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify the fixes.

### Step 9 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+101s

**Tool responded:**

```
VERIFICATION #1

Violations: 18 -> 0 (18 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (64 of 64)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.18% pixels changed, height +0.0%
  [PASS] made_progress: 18 of 18 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates pass. Now let's get the fix-reviewer subagent to check semantic quality.

### Step 10 &middot; `Task (fix-reviewer subagent)` &middot; t+121s

Please review the accessibility remediation applied to D:\Micro1 hackathon\results\final\09-login-page\output.html

This is a sign-in page with email/password fields and SSO buttons (Google, Microsoft, Okta). The following fixes were just applied to resolve axe-core violations:

1. **button-name** (4 elements):
   - `.peek` button (password-visibility-toggle, eye icon SVG with aria-hidden already on the svg) -> added `aria-label="Show password"` on the button.
   - Three SSO buttons (`<button><img src="google.svg">...</button>` etc, one per provider) -> instead of adding aria-label to the butt

### Step 11 &middot; `Read` &middot; t+123s

Reads `D:\Micro1 hackathon\results\final\09-login-page\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Sign in - Northwind</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;background:#fff;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;
9
... [3680 more characters]
```

> The reviewer approved the fix and flagged one legitimate adjacent bug: the `.peek` password-toggle button has no `type` attribute, so inside the `<form>` it defaults to `type="submit"` — clicking "show password" would submit the sign-in form. That's a real functional bug on the exact line I just edited, so I'll fix it too.

### Step 12 &middot; `Edit` &middot; t+228s

```diff
- <button class="peek" aria-label="Show password">
+ <button class="peek" type="button" aria-label="Show password">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 13 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+230s

**Tool responded:**

```
VERIFICATION #2

Violations: 18 -> 0 (18 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (64 of 64)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.18% pixels changed, height +0.0%
  [PASS] made_progress: 18 of 18 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates still pass. Now recording the techniques used.

### Step 14 &middot; `record_fix (cross-case memory)` &middot; t+239s

```json
{
  "rule": "button-name",
  "technique": "Icon-only SSO provider buttons (&lt;button&gt;&lt;img src=\"google.svg\"&gt;&lt;/button&gt;, one per Google/Microsoft/Okta): instead of adding aria-label to the button, put the action-shaped alt text directly on the &lt;img&gt; (\"Sign in with Google\" etc.) since the img is the button's sole content an",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for button-name
```

### Step 15 &middot; `record_fix (cross-case memory)` &middot; t+242s

```json
{
  "rule": "image-alt",
  "technique": "Brand logo mark sitting directly next to visible brand-name text in the same element (&lt;p class=\"brand\"&gt;&lt;img src=\"logo.svg\"&gt; Northwind&lt;/p&gt;, image is not a link): alt=\"\" (decorative) since the adjacent text already names the brand \u2014 same \"icon next to text label that already says the",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for image-alt
```

### Step 16 &middot; `record_fix (cross-case memory)` &middot; t+244s

```json
{
  "rule": "label",
  "technique": "Email and password inputs each had a sibling &lt;span class=\"lbl\"&gt;Email/Password&lt;/span&gt; already visually styled as a label. Converted each span to &lt;label class=\"lbl\" for=\"email-input\"/\"password-input\"&gt;, added matching id to each input. Zero visual change, same pattern as prior qty-inp",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for label
```

### Step 17 &middot; `record_fix (cross-case memory)` &middot; t+245s

```json
{
  "rule": "autocomplete-valid",
  "technique": "input type=\"email\" had autocomplete=\"user-name\" (not a valid WHATWG token). Since the field literally is the account email address, changed to autocomplete=\"email\" (the valid token for that field type), not \"username\".",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for autocomplete-valid
```

### Step 18 &middot; `record_fix (cross-case memory)` &middot; t+251s

```json
{
  "rule": "color-contrast",
  "technique": "Sign-in page with several unrelated failing selectors: .lede and .foot both #a6a6a6 on white (2.43:1) -> unified to #717171 (4.88:1), same neutral hue, matches the standard anchor from prior pages. .or divider text #b8b8b8 on white -> also #717171 (only the text color property touched, not the ::bef",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

> ## Summary
> 
> Fixed all 18 flagged violations across 5 rules in `output.html` (sign-in page). Final verification: **18/18 resolved, 0 new violations, 100% content preserved, 0.18% pixel diff.**
> 
> **What changed:**
> 
> - **button-name / image-alt (combined fix):** The three SSO provider buttons (`<button><img src="google.svg">`, etc.) had no accessible name and their images had no alt. Rather than adding a redundant `aria-label` to each button *and* an alt to each image, I put the action-shaped text directly on the `<img>` (`alt="Sign in with Google"`, `"...Microsoft"`, `"...Okta"`) — since the image is the button's only content, that alt becomes the button's accessible name, fixing both rules with one attribute each.
> - **image-alt:** The brand logo (`<img src="logo.svg">` sitting right next to the visible text "Northwind" in the same line) got `alt=""` — it's decorative, the brand name is already announced as text right after it.
> - **button-name:** The password-visibility "peek" button (eye icon, SVG already `aria-hidden`) got `aria-label="Show password"`.
> - **label:** The `Email` and `Password` fields each had a `<span class="lbl">` styled as a label but not wired to the input. Converted each to a real `<label for="…">` and added matching `id`s (`email-input`, `password-input`) — zero visual change, and the labels are now clickable.
> - **autocomplete-valid:** `autocomplete="user-name
> ... [1685 more characters]

## Session result

- Turns: 18
- Cost: $0.5233
- Reported an error: False

## Independently measured outcome

- Violations: **18 -> 0** (100% resolved)
- Weighted severity: 148 -> 0
- Visual drift: 0.18% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (64 of 64) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.18% pixels changed, height +0.0% |
| made_progress | PASS | 18 of 18 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

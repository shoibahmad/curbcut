# Trajectory: 09-login-page

**Configuration:** `v3 [skill, verification]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **18 failing elements** across 5 rules: `autocomplete-valid`, `button-name`, `color-contrast`, `image-alt`, `label`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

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
... [3949 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+8s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\v3\09-login-page.
```

### Step 2 &middot; `Read` &middot; t+9s

Reads `D:\Micro1 hackathon\results\v3\09-login-page\output.html`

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

### Step 3 &middot; `recall_fixes (cross-case memory)` &middot; t+12s

```json
{
  "rules": "button-name, image-alt, label, autocomplete-valid, color-contrast"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

### Step 4 &middot; `Edit` &middot; t+94s

```diff
-   .lede{color:#a6a6a6;font-size:14px;margin:0 0 26px}
+   .lede{color:#6b6b6b;font-size:14px;margin:0 0 26px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+97s

```diff
-   .alert{background:#fdf1f1;border:1px solid #f7dcdc;border-radius:8px;padding:10px 12px;
         font-size:13px;color:#eb9a9a;margin-bottom:16px}
+   .alert{background:#fdf1f1;border:1px solid #f7dcdc;border-radius:8px;padding:10px 12px;
         font-size:13px;color:#b42318;margin-bottom:16px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+101s

```diff
-   .between a{color:#9fbfe4;text-decoration:none}
  .go{width:100%;padding:12px;background:#2f7ed8;color:#fff;border:0;border-radius:8px;font-size:15px;
      font-weight:600;font-family:inherit;cursor:pointer}
  .or{disp
+   .between a{color:#2f6fb0;text-decoration:none}
  .go{width:100%;padding:12px;background:#2a71c4;color:#fff;border:0;border-radius:8px;font-size:15px;
      font-weight:600;font-family:inherit;cursor:pointer}
  .or{disp
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+104s

```diff
-   .foot{font-size:13px;color:#a6a6a6;margin-top:26px;text-align:center}
  blockquote{max-width:340px;margin:0;font-size:19px;line-height:1.5;color:#2b3138}
  .who{font-size:13px;color:#8fa6c0;margin-top:16px}
+   .foot{font-size:13px;color:#6b6b6b;margin-top:26px;text-align:center}
  blockquote{max-width:340px;margin:0;font-size:19px;line-height:1.5;color:#2b3138}
  .who{font-size:13px;color:#4a6a8a;margin-top:16px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now the markup fixes: alt text, labels, autocomplete, and button names.

### Step 8 &middot; `Edit` &middot; t+114s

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
The file D:\Micro1 hackathon\results\v3\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+121s

```diff
-     <div class="sso">
      <button><img src="google.svg" width="18" height="18"></button>
      <button><img src="microsoft.svg" width="18" height="18"></button>
      <button><img src="okta.svg" width="18" height="18">
+     <div class="sso">
      <button><img src="google.svg" width="18" height="18" alt="Continue with Google"></button>
      <button><img src="microsoft.svg" width="18" height="18" alt="Continue with Microsoft"></button>

```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\09-login-page\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify with the harm-gate tool.

### Step 10 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+121s

**Tool responded:**

```
VERIFICATION #1

Violations: 18 -> 0 (18 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (64 of 64)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.19% pixels changed, height +0.0%
  [PASS] made_progress: 18 of 18 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 18 violations resolved, all harm gates pass. Here's the summary.
> 
> ## Summary
> 
> **Fixed all 18 violations across 5 rules, 0 remaining.**
> 
> **`image-alt` / `button-name` (icon buttons):**
> - Brand logo (`logo.svg`): `alt=""` — decorative, since "Northwind" text sits right next to it.
> - SSO provider images (`google.svg`, `microsoft.svg`, `okta.svg`): added `alt="Continue with Google/Microsoft/Okta"` on the `<img>` inside each button. This fixes both the missing alt text and the button's missing accessible name in one move, since the image *is* the button's only content and now conveys the action, not just the logo.
> - Password `.peek` toggle: added `aria-label="Show password"` to the button, and `focusable="false"` alongside the existing `aria-hidden="true"` on its inner SVG so the icon isn't double-announced.
> 
> **`label`:**
> - The `<span class="lbl">Email</span>` and `<span class="lbl">Password</span>` are now real `<label>` elements, connected via `for`/`id` to `#email` and `#password`. Visually identical (same class), but now programmatically associated and click-to-focus works.
> 
> **`autocomplete-valid`:**
> - Email field's `autocomplete="user-name"` (not a valid token) changed to `autocomplete="username"`, which pairs correctly with the password field's existing `autocomplete="current-password"` for sign-in forms.
> 
> **`color-contrast`** (7 elements, all failed against white or their
> ... [864 more characters]

## Session result

- Turns: 11
- Cost: $0.3101
- Reported an error: False

## Independently measured outcome

- Violations: **18 -> 0** (100% resolved)
- Weighted severity: 148 -> 0
- Visual drift: 0.19% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (64 of 64) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.19% pixels changed, height +0.0% |
| made_progress | PASS | 18 of 18 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

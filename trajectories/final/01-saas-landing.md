# Trajectory: 01-saas-landing

**Configuration:** `final [skill, verification, memory, reviewer]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **23 failing elements** across 6 rules: `color-contrast`, `frame-title`, `html-has-lang`, `image-alt`, `link-name`, `meta-viewport`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: SaaS marketing landing page

Owner: Growth engineer at a 20-person B2B SaaS company
File: `output.html` (in your working directory)

## What the scanner found

23 failing elements across 6 rules (severity score 166):

### image-alt  [critical]  6 element(s)
Images must have alternative text. WCAG: wcag2a, wcag111
  - selector: img[src$="logo.svg"]
    html: <img src="logo.svg" width="24" height="24">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: .shot
    html: <img class="shot" src="dashboard.png" width="480" height="320">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="acme.svg"]
    html: <img src="acme.svg" width="88" height="26">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="globex.svg"]
    html: <img src="globex.svg" width="88" height="26">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - ...and 2 more element(s) failing the same rule

### meta-viewport  [critical]  1 element(s)
Zooming and scaling must not be disabled. WCAG: wcag2aa, wcag144
  - selector: meta[name="viewport"]
    html: <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
    why: Fix any of the following:   user-scalable=no on <meta> tag disables zooming on mobile devices

### color-contrast  [serious]  11 element(s)
Elements must meet minimum color contrast ratio thresholds. WCAG: wcag2aa, wcag143
  - selector: .sub
    html: <p class="
... [4312 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+8s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\final\01-saas-landing.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+8s

```json
{
  "rules": "image-alt, meta-viewport, color-contrast, frame-title, html-has-lang, link-name"
}
```

**Tool responded:**

```
Nothing recorded yet for those rules. You are the first page to hit them; record what works.
```

### Step 3 &middot; `Read` &middot; t+10s

Reads `D:\Micro1 hackathon\results\final\01-saas-landing\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html>
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
6	<title>Northwind Analytics - Ship dashboards in minutes</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI
... [3680 more characters]
```

### Step 4 &middot; `Edit` &middot; t+138s

```diff
- <html>
<head>
+ <html lang="en">
<head>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+139s

```diff
- <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
+ <meta name="viewport" content="width=device-width, initial-scale=1">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+147s

```diff
-   .sub{font-size:18px;color:#9a9a9a;margin:0 0 28px;line-height:1.55}
  .cta{display:inline-block;background:#6db3f2;color:#ffffff;padding:13px 26px;border-radius:7px;
       text-decoration:none;font-weight:600;font-siz
+   .sub{font-size:18px;color:#767676;margin:0 0 28px;line-height:1.55}
  .cta{display:inline-block;background:#1b5d98;color:#ffffff;padding:13px 26px;border-radius:7px;
       text-decoration:none;font-weight:600;font-siz
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+148s

```diff
-       <span class="logo"><img src="logo.svg" width="24" height="24"> Northwind</span>
+       <span class="logo"><img src="logo.svg" width="24" height="24" alt=""> Northwind</span>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+149s

```diff
-     <img class="shot" src="dashboard.png" width="480" height="320">
+     <img class="shot" src="dashboard.png" width="480" height="320" alt="Northwind dashboard with warehouse-connected charts and filters, ready to publish as a shareable link">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+151s

```diff
-       <img src="acme.svg" width="88" height="26">
      <img src="globex.svg" width="88" height="26">
      <img src="initech.svg" width="88" height="26">
      <img src="umbrella.svg" width="88" height="26">
+       <img src="acme.svg" width="88" height="26" alt="Acme">
      <img src="globex.svg" width="88" height="26" alt="Globex">
      <img src="initech.svg" width="88" height="26" alt="Initech">
      <img src="umbrella.sv
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 10 &middot; `Edit` &middot; t+155s

```diff
-     <a class="card" href="#connect">
      <h3>Connect in one step</h3>
      <p>Point Northwind at Postgres, Snowflake or BigQuery and we introspect the schema for you.</p>
      <button class="cta">Browse connectors</b
+     <div class="card">
      <a class="card-link" href="#connect"><h3>Connect in one step</h3></a>
      <p>Point Northwind at Postgres, Snowflake or BigQuery and we introspect the schema for you.</p>
      <a class="cta
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 11 &middot; `Edit` &middot; t+157s

```diff
-     <iframe src="about:blank" width="100%" height="240" style="border:1px solid #e6e8eb;border-radius:10px"></iframe>
+     <iframe src="about:blank" width="100%" height="240" style="border:1px solid #e6e8eb;border-radius:10px" title="Live embedded dashboard demo"></iframe>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 12 &middot; `Edit` &middot; t+160s

```diff
-     <a class="soc" href="#twitter"><svg width="14" height="14" viewBox="0 0 14 14"><circle cx="7" cy="7" r="6" fill="#5b6672"/></svg></a>
    <a class="soc" href="#github"><svg width="14" height="14" viewBox="0 0 14 14">
+     <a class="soc" href="#twitter" aria-label="Northwind on Twitter"><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true" focusable="false"><circle cx="7" cy="7" r="6" fill="#5b6672"/></svg></a>
    <a clas
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let me run the accessibility scan and verify the fixes.

### Step 13 &middot; `scan_page (axe-core)` &middot; t+162s

**Tool responded:**

```
No WCAG 2.1 A/AA violations detected.
```

### Step 14 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+165s

**Tool responded:**

```
VERIFICATION #1

Violations: 23 -> 0 (23 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (105 of 105)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 2.12% pixels changed, height +0.3%
  [PASS] made_progress: 23 of 23 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates pass on the first attempt. Now let's have the fix-reviewer subagent review the changes.

### Step 15 &middot; `Task (fix-reviewer subagent)` &middot; t+182s

Please review the accessibility fixes applied to `D:\Micro1 hackathon\results\final\01-saas-landing\output.html` (a SaaS marketing landing page for "Northwind Analytics").

Context: This page originally had 23 failing elements across 6 axe-core rules: image-alt, meta-viewport, color-contrast, frame-title, html-has-lang, and link-name. I just applied fixes and a re-scan shows 0 violations remaining.

Summary of changes made:
1. Added `lang="en"` to `<html>`.
2. Fixed `<meta name="viewport">` by removing `maximum-scale=1, user-scalable=no`.
3. Darkened four grey text colors (`.sub`, `.logos p`,

**Tool responded:**

```
Async agent launched successfully. (This tool result is internal metadata — never quote or paste any part of it, including the agentId below, into a user-facing reply.)
agentId: ad374a86247d96f33 (internal ID - do not mention to user. Use SendMessage with to: 'ad374a86247d96f33', summary: '<5-10 word recap>' to continue this agent.)
The agent is working in the background. You will be notified automatically when it completes. You know nothing about its results until that notification arrives — do not report, assume, or predict them; continue other work or respond to the user in the meantime.
Do not duplicate this agent's work — avoid working with the same files or topics it is using.
output_file: C:\Users\shoai\AppData\Local\Temp\claude\D--Micro1-hackathon-results-final-01-saas-landing\04355a46-106f-47f3-8a22-007198fd9a2e\tasks\ad374a86247d96f33.output
Do NOT Read or tail this file via the shell tool — it is the full subagent JSONL transcript and reading it will overflow your context. If the user asks for progress, say the agent is still running; you'll get a completion notification.
```

### Step 16 &middot; `Read` &middot; t+184s

Reads `D:\Micro1 hackathon\results\final\01-saas-landing\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Northwind Analytics - Ship dashboards in minutes</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:
... [3680 more characters]
```

> The review is running in the background. I'll wait for it to complete before proceeding to record fixes and finalize the summary.

### Step 17 &middot; `recall_fixes (cross-case memory)` &middot; t+185s

```json
{
  "rules": "image-alt, meta-viewport, color-contrast, frame-title, html-has-lang, link-name"
}
```

**Tool responded:**

```
Nothing recorded yet for those rules. You are the first page to hit them; record what works.
```

> I'll wait for the fix-reviewer's findings before recording final techniques and writing the summary.

## Session result

- Turns: 17
- Cost: $0.3875
- Reported an error: False

> ## Verdict: Solid fix overall, with one overstated claim in the card restructuring that should be corrected before this ships.
> 
> **File reviewed:** `D:\Micro1 hackathon\results\final\01-saas-landing\output.html`
> 
> ### What's good
> - **Alt text (lines 42, 59, 65-68):** All six are correct. `logo.svg` `alt=""` is right — decorative and redundant with the adjacent "Northwind" text. `dashboard.png`'s alt (line 59) describes the actual content/function in context, not a filename or "image of...". The four customer logos (`alt="Acme"`, `"Globex"`, `"Initech"`, `"Umbrella"`) are the correct pattern for a "Trusted by" strip.
> - **Contrast fixes (lines 16, 17, 19, 22, 28, 33):** `#767676` on white is the standard 4.5:1 AA grey. `#1b5d98` for both the `.cta` background (white text ≈6.85:1) and the `.cta.ghost` text on white (≈6.85:1) — I checked the luminance math on both, both clear AA comfortably. Hue family preserved from the original blue, no redesign, scope limited to exactly the four classes named. Good, minimal.
> - **Social links (lines 98-100):** `aria-label="Northwind on Twitter/GitHub/LinkedIn"` are destination-specific and mutually distinguishable. `aria-hidden="true" focusable="false"` on the inner `<svg>` is the correct pattern here (the label lives on the focusable `<a>`, so this isn't hiding a failing element — it's suppressing a redundant decorative glyph).
> - **`lang="en"`, vi
> ... [1298 more characters]

> The reviewer flagged a real regression: my card restructuring shrank the clickable area from the whole card to just the heading/button text. That's a functionality narrowing I should fix rather than just disclose — I'll apply the stretched-link technique the reviewer suggested to restore full-card clickability while keeping the button independently focusable.

### Step 18 &middot; `Edit` &middot; t+288s

```diff
-   .card{border:1px solid #e6e8eb;border-radius:11px;padding:22px;display:block}
  .card-link{text-decoration:none;color:inherit;display:block}
  .card h3{margin:0 0 8px;font-size:17px}
  .card p{margin:0 0 16px;color:#76
+   .card{border:1px solid #e6e8eb;border-radius:11px;padding:22px;display:block;position:relative}
  .card-link{text-decoration:none;color:inherit;display:block}
  .card-link::after{content:"";position:absolute;inset:0}
 
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's re-verify to confirm the gates still pass and the click-target regression is resolved.

### Step 19 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+290s

**Tool responded:**

```
VERIFICATION #2

Violations: 23 -> 0 (23 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (105 of 105)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 2.12% pixels changed, height +0.3%
  [PASS] made_progress: 23 of 23 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates pass with the click-target fix applied. Now let me record the techniques used for future pages.

### Step 20 &middot; `record_fix (cross-case memory)` &middot; t+295s

```json
{
  "rule": "html-has-lang",
  "technique": "Add lang=\"en\" attribute directly to the <html> tag.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for html-has-lang
```

### Step 21 &middot; `record_fix (cross-case memory)` &middot; t+296s

```json
{
  "rule": "meta-viewport",
  "technique": "Remove maximum-scale and user-scalable=no from the viewport meta, keep width=device-width, initial-scale=1.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for meta-viewport
```

### Step 22 &middot; `record_fix (cross-case memory)` &middot; t+300s

```json
{
  "rule": "color-contrast",
  "technique": "For neutral greys on white (#9a9a9a/#a3a3a3/#8e8e8e text), converge on #767676 (4.54:1, standard AA grey anchor). For a light brand-blue button (#6db3f2 bg + white text, and the ghost variant's blue text on white), keep the hue (~208\u00b0) but drop lightness to produce #1b5d98 (~6.85:1 either direction)",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

### Step 23 &middot; `record_fix (cross-case memory)` &middot; t+302s

```json
{
  "rule": "image-alt",
  "technique": "Decorative icon adjacent to redundant text label (logo next to brand name text) -> alt=\"\". Informative product screenshot -> alt describing what it shows/does, pulled from surrounding hero copy. Customer/partner logo strip -> alt=company name only (e.g. alt=\"Acme\"), not \"Acme logo\".",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for image-alt
```

### Step 24 &middot; `record_fix (cross-case memory)` &middot; t+303s

```json
{
  "rule": "frame-title",
  "technique": "Add a descriptive title=\"...\" attribute to the iframe based on what section it lives in (e.g. \"Live embedded dashboard demo\" for a demo section iframe pointed at about:blank).",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for frame-title
```

### Step 25 &middot; `record_fix (cross-case memory)` &middot; t+305s

```json
{
  "rule": "link-name",
  "technique": "Icon-only social links wrapping an inline <svg> with no text: add aria-label=\"{Brand} on {Platform}\" to the <a>, and add aria-hidden=\"true\" focusable=\"false\" to the inner <svg> so the icon isn't double-announced. This is safe (not a harm-gate violation) because the accessible name lives on the focus",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for link-name
```

### Step 26 &middot; `record_fix (cross-case memory)` &middot; t+309s

```json
{
  "rule": "nested-interactive (not in axe ruleset used here, proactive fix)",
  "technique": "Card pattern <a class=\"card\"><h3/><p/><button class=\"cta\">Label</button></a> (button nested inside link, invalid HTML + duplicate keyboard stops): split into <div class=\"card\"><a class=\"card-link\"><h3/></a><p/><a class=\"cta\" href=\"same-target\">Label</a></div>, same href on both links. IMPORTANT foll",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for nested-interactive (not in axe ruleset used here, proactive fix)
```

> ## Summary
> 
> Fixed all 23 flagged violations (6 rule families) plus one proactive fix. Verification: **23 → 0 violations, all harm gates pass** (content, affordances, no new violations, visual fidelity, progress).
> 
> **What I changed:**
> 
> 1. **`html-has-lang`** — added `lang="en"` to `<html>`.
> 2. **`meta-viewport`** — dropped `maximum-scale=1, user-scalable=no`, keeping `width=device-width, initial-scale=1` so users can zoom.
> 3. **`image-alt`** (6 images) — header `logo.svg` gets `alt=""` (decorative, "Northwind" text sits right next to it); the `dashboard.png` hero shot gets a description of what it shows; the four customer logos (Acme/Globex/Initech/Umbrella) get their company names as alt text.
> 4. **`color-contrast`** (11 elements, 4 CSS rules) — the four grey text tones (`#9a9a9a`, `#a3a3a3`, `#8e8e8e`) all converge on `#767676` (4.54:1 on white). The `.cta` button background moves from `#6db3f2` to `#1b5d98` — same blue hue, just darker, giving white button text ~6.85:1; the ghost-button variant's text gets the same blue for the same reason. Since these are shared classes, one edit each fixed every instance (buttons, card paragraphs, footer text, logo caption).
> 5. **`frame-title`** — added `title="Live embedded dashboard demo"` to the iframe.
> 6. **`link-name`** — the three icon-only social links get `aria-label="Northwind on Twitter/GitHub/LinkedIn"`; their inner SVGs get `ari
> ... [1082 more characters]

## Session result

- Turns: 10
- Cost: $0.5974
- Reported an error: False

## Independently measured outcome

- Violations: **23 -> 0** (100% resolved)
- Weighted severity: 166 -> 0
- Visual drift: 2.12% of pixels, height +0.3%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (105 of 105) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 2.12% pixels changed, height +0.3% |
| made_progress | PASS | 23 of 23 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

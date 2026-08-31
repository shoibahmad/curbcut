# Trajectory: 01-saas-landing

**Configuration:** `v3 [skill, verification]`  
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
... [3840 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+14s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\v3\01-saas-landing.
```

### Step 2 &middot; `Read` &middot; t+16s

Reads `D:\Micro1 hackathon\results\v3\01-saas-landing\output.html`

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

### Step 3 &middot; `recall_fixes (cross-case memory)` &middot; t+20s

```json
{
  "rules": "image-alt, meta-viewport, color-contrast, frame-title, html-has-lang, link-name"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

### Step 4 &middot; `Edit` &middot; t+123s

```diff
- <html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
+ <html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+133s

```diff
-   .sub{font-size:18px;color:#9a9a9a;margin:0 0 28px;line-height:1.55}
  .cta{display:inline-block;background:#6db3f2;color:#ffffff;padding:13px 26px;border-radius:7px;
       text-decoration:none;font-weight:600;font-siz
+   .sub{font-size:18px;color:#595959;margin:0 0 28px;line-height:1.55}
  .cta{display:inline-block;background:#1971c2;color:#ffffff;padding:13px 26px;border-radius:7px;
       text-decoration:none;font-weight:600;font-siz
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now the image alt text, iframe title, social link names, and the nested-button restructuring:

### Step 6 &middot; `Edit` &middot; t+136s

```diff
-       <span class="logo"><img src="logo.svg" width="24" height="24"> Northwind</span>
+       <span class="logo"><img src="logo.svg" width="24" height="24" alt=""> Northwind</span>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+138s

```diff
-     <img class="shot" src="dashboard.png" width="480" height="320">
+     <img class="shot" src="dashboard.png" width="480" height="320" alt="Northwind dashboard builder showing a revenue line chart and a cohort table embedded in a customer product view">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+141s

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
The file D:\Micro1 hackathon\results\v3\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now the feature cards — fixing invalid nested interactive markup (`<button>` inside `<a>`) while preserving all content and making the CTA actually functional:

### Step 9 &middot; `Edit` &middot; t+147s

```diff
-     <a class="card" href="#connect">
      <h3>Connect in one step</h3>
      <p>Point Northwind at Postgres, Snowflake or BigQuery and we introspect the schema for you.</p>
      <button class="cta">Browse connectors</b
+     <div class="card">
      <h3>Connect in one step</h3>
      <p>Point Northwind at Postgres, Snowflake or BigQuery and we introspect the schema for you.</p>
      <a class="cta" href="#connect">Browse connectors</a>
 
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now the iframe title and the social icon links:

### Step 10 &middot; `Edit` &middot; t+150s

```diff
-     <iframe src="about:blank" width="100%" height="240" style="border:1px solid #e6e8eb;border-radius:10px"></iframe>
+     <iframe src="about:blank" width="100%" height="240" style="border:1px solid #e6e8eb;border-radius:10px" title="Interactive product demo"></iframe>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 11 &middot; `Edit` &middot; t+155s

```diff
-     <a class="soc" href="#twitter"><svg width="14" height="14" viewBox="0 0 14 14"><circle cx="7" cy="7" r="6" fill="#5b6672"/></svg></a>
    <a class="soc" href="#github"><svg width="14" height="14" viewBox="0 0 14 14">
+     <a class="soc" href="#twitter" aria-label="Northwind on Twitter"><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true" focusable="false"><circle cx="7" cy="7" r="6" fill="#5b6672"/></svg></a>
    <a clas
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\01-saas-landing\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Let me review the full file once before verifying:

### Step 12 &middot; `Read` &middot; t+157s

Reads `D:\Micro1 hackathon\results\v3\01-saas-landing\output.html`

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
... [3678 more characters]
```

> This looks good. Now let's verify with the scanner.

### Step 13 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+163s

**Tool responded:**

```
VERIFICATION #1

Violations: 23 -> 0 (23 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (105 of 105)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 2.12% pixels changed, height +0.0%
  [PASS] made_progress: 23 of 23 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 23 violations resolved, all harm gates passed. Let me record the successful techniques for reuse.

### Step 14 &middot; `record_fix (cross-case memory)` &middot; t+171s

```json
{
  "rule": "color-contrast",
  "technique": "Darkened muted grey body text from #9a9a9a/#a3a3a3/#8e8e8e to #595959 (7:1 on white) \u2014 one shared shade across .sub, .logos p, .card p, .frow small. For a light-blue CTA button (#6db3f2 bg + white text, 2.23:1), darkened background to #1971c2 (same hue, ~5:1) rather than changing text to black; reus",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

> No permission for the memory tool — that's fine, verification already confirms the fix is complete. Here's the summary.
> 
> ## Summary
> 
> Fixed all 23 flagged violations across 6 rules in `output.html`. Verification: **23 → 0 violations, all harm gates passed** (100% content retained, all links/media/controls preserved, no new violations, 2.1% pixel diff from color changes only).
> 
> **What changed:**
> 
> - **`html-has-lang`** — added `lang="en"` to `<html>`.
> - **`meta-viewport`** — removed `maximum-scale=1` and `user-scalable=no` so users can pinch-zoom; kept `width=device-width, initial-scale=1`.
> - **`image-alt`** (6 images) — the header `logo.svg` sits next to the visible wordmark "Northwind," so it's decorative (`alt=""`). The `dashboard.png` hero screenshot got descriptive alt text conveying what it shows. The four customer logos (Acme, Globex, Initech, Umbrella) got their company names as alt text, since that's the information they convey under "Trusted by data teams at."
> - **`color-contrast`** (11 elements) — retargeted a shared palette instead of one-off fixes: muted greys (`#9a9a9a`/`#a3a3a3`/`#8e8e8e`) → `#595959` (7:1 on white) across `.sub`, `.logos p`, `.card p`, and `.frow small`. The light-blue CTA (`#6db3f2` bg + white text, 2.23:1) became `#1971c2` (~5:1), same hue, just darker — fixing the "Start free trial" link and all three card buttons in one CSS rule since they shar
> ... [1198 more characters]

## Session result

- Turns: 15
- Cost: $0.5829
- Reported an error: False

## Independently measured outcome

- Violations: **23 -> 0** (100% resolved)
- Weighted severity: 166 -> 0
- Visual drift: 2.12% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (105 of 105) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 2.12% pixels changed, height +0.0% |
| made_progress | PASS | 23 of 23 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

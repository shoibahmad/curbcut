# Trajectory: 06-product-detail

**Configuration:** `v3 [skill, verification]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **17 failing elements** across 6 rules: `button-name`, `color-contrast`, `image-alt`, `label`, `link-name`, `select-name`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: E-commerce product detail page

Owner: Shopify-adjacent front-end developer at a clothing brand
File: `output.html` (in your working directory)

## What the scanner found

17 failing elements across 6 rules (severity score 134):

### button-name  [critical]  1 element(s)
Buttons must have discernible text. WCAG: wcag2a, wcag412
  - selector: .wish
    html: <button class="wish"><svg width="17" height="17" viewBox="0 0 17 17" aria-hidden="true"><path d="M8.5 15S1.5 10.6 1.5 6.1A3.6 3.6 0 018.5 4.4 3.6 3.6 0 0115.5 6.1C15.5 10.6 8.5 ...
    why: Fix any of the following:   Element does not have inner text that is visible to screen readers   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not

### image-alt  [critical]  5 element(s)
Images must have alternative text. WCAG: wcag2a, wcag111
  - selector: img[src$="jacket-front.jpg"]
    html: <img src="jacket-front.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="jacket-back.jpg"]
    html: <img src="jacket-back.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="jacket-detail.jpg"]
    html: <img src="jacket-detail.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="jacket-worn.jpg"]
    html: <img src="jacket-worn.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - ...and 1 more element(s) failing the same rule

### label  [cri
... [3312 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+23s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\v3\06-product-detail.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+24s

```json
{
  "rules": "button-name, image-alt, label, select-name, color-contrast, link-name"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

### Step 3 &middot; `Read` &middot; t+26s

Reads `D:\Micro1 hackathon\results\v3\06-product-detail\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Aldergrove Field Jacket - Ternwood Supply</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1f2124
... [3680 more characters]
```

### Step 4 &middot; `recall_fixes (cross-case memory)` &middot; t+31s

```json
{
  "rules": "button-name, image-alt, label, select-name, color-contrast, link-name"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

> Now I'll fix each violation. Let me make the edits.

### Step 5 &middot; `Edit` &middot; t+67s

```diff
-   .crumbs{font-size:13px;color:#a8a8a8;margin-bottom:24px;display:flex;gap:8px;align-items:center}
  .crumbs a{color:#a8a8a8;text-decoration:none}
+   .crumbs{font-size:13px;color:#767676;margin-bottom:24px;display:flex;gap:8px;align-items:center}
  .crumbs a{color:#767676;text-decoration:none}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\06-product-detail\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+69s

```diff
-   .rating{font-size:13px;color:#a8a8a8;margin:0 0 18px}
  .price{font-size:24px;font-weight:700;margin:0 0 4px}
  .was{font-size:15px;color:#b5b5b5;text-decoration:line-through;margin:0 0 20px}
+   .rating{font-size:13px;color:#767676;margin:0 0 18px}
  .price{font-size:24px;font-weight:700;margin:0 0 4px}
  .was{font-size:15px;color:#767676;text-decoration:line-through;margin:0 0 20px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\06-product-detail\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+71s

```diff
-   .srow dt{width:150px;color:#a8a8a8}
+   .srow dt{width:150px;color:#767676}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\06-product-detail\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+72s

```diff
-     <a href="#home"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M1 6l5-4 5 4v5H1z" fill="none" stroke="#a8a8a8" stroke-width="1.4"/></svg></a>
+     <a href="#home" aria-label="Home"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M1 6l5-4 5 4v5H1z" fill="none" stroke="#a8a8a8" stroke-width="1.4"/></svg></a>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\06-product-detail\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+75s

```diff
-         <img src="jacket-front.jpg">
        <img src="jacket-back.jpg">
        <img src="jacket-detail.jpg">
        <img src="jacket-worn.jpg">
      </div>
      <img class="hero" src="jacket-hero.jpg">
+         <img src="jacket-front.jpg" alt="Aldergrove Field Jacket, front view">
        <img src="jacket-back.jpg" alt="Aldergrove Field Jacket, back view">
        <img src="jacket-detail.jpg" alt="Aldergrove Field Jacke
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\06-product-detail\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 10 &middot; `Edit` &middot; t+88s

```diff
-       <div class="row">
        <span class="lbl">Size</span>
        <select name="size">
          <option>XS</option><option>S</option><option selected>M</option>
          <option>L</option><option>XL</option><option
+       <div class="row">
        <label class="lbl" for="size">Size</label>
        <select name="size" id="size">
          <option>XS</option><option>S</option><option selected>M</option>
          <option>L</option><op
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\06-product-detail\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify.

### Step 11 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+91s

**Tool responded:**

```
VERIFICATION #1

Violations: 17 -> 0 (17 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (47 of 47)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.43% pixels changed, height +0.0%
  [PASS] made_progress: 17 of 17 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 17 violations resolved, all harm gates pass. Let me try to record the fixes for future reuse.

### Step 12 &middot; `record_fix (cross-case memory)` &middot; t+99s

```json
{
  "rule": "color-contrast",
  "technique": "Changed shared muted-grey text colors (#a8a8a8 -> #767676, #b5b5b5 -> #767676) in CSS classes (.crumbs, .crumbs a, .rating, .was, .srow dt) to hit 4.5:1 on white while keeping the neutral grey hue.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 13 &middot; `record_fix (cross-case memory)` &middot; t+101s

```json
{
  "rule": "label,select-name",
  "technique": "Converted existing visible <span class=\"lbl\"> text into <label for=\"id\"> and added matching id (derived from the field's name attribute) to the <select>/<input>.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 14 &middot; `record_fix (cross-case memory)` &middot; t+101s

```json
{
  "rule": "button-name,link-name",
  "technique": "Added aria-label describing the action/destination (aria-label=\"Add to wishlist\" on icon-only button, aria-label=\"Home\" on icon-only breadcrumb link) while leaving the inner decorative svg aria-hidden=\"true\".",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 15 &middot; `record_fix (cross-case memory)` &middot; t+102s

```json
{
  "rule": "image-alt",
  "technique": "Wrote descriptive, product+view-specific alt text for gallery thumbnails and hero image (e.g. \"Aldergrove Field Jacket, front view\") instead of generic/filename-based text.",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

> No permissions for that memory tool this session — not a blocker, the file fixes are already verified and complete.
> 
> ## Summary
> 
> All 17 violations across 6 rules are fixed; `verify_fix` confirms 0 remaining violations and all harm gates pass (content, affordances, no new issues, visual fidelity all preserved).
> 
> **Changes made to `output.html`:**
> 
> 1. **`button-name`** – Wishlist icon button (`.wish`) had no accessible name. Added `aria-label="Add to wishlist"`; the decorative inner `<svg>` stays `aria-hidden="true"`.
> 
> 2. **`link-name`** – The breadcrumb home icon link had only an `aria-hidden` SVG inside. Added `aria-label="Home"` to the `<a href="#home">`.
> 
> 3. **`image-alt`** (5 images) – Added descriptive, non-redundant alt text for each gallery image based on what it actually shows:
>    - Front/back/detail/worn thumbnails and hero image each got a distinct description (e.g. `"Aldergrove Field Jacket, fabric and pocket detail"`, `"Aldergrove Field Jacket worn, styled over a sweater"`) instead of filenames or generic text.
> 
> 4. **`label` / `select-name`** – The Size and Quantity fields had visible `<span class="lbl">` text that wasn't programmatically tied to their controls. Converted each span into a real `<label for="...">` and added matching `id="size"` / `id="qty"` to the `<select>` and `<input>`. This also makes the labels clickable now, a small usability bonus.
> 
> 5. **`color
> ... [503 more characters]

## Session result

- Turns: 16
- Cost: $0.3579
- Reported an error: False

## Independently measured outcome

- Violations: **17 -> 0** (100% resolved)
- Weighted severity: 134 -> 0
- Visual drift: 0.43% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (47 of 47) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.43% pixels changed, height +0.0% |
| made_progress | PASS | 17 of 17 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

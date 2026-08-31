# Trajectory: 12-checkout-summary

**Configuration:** `v3 [skill, verification]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **26 failing elements** across 6 rules: `aria-required-attr`, `autocomplete-valid`, `color-contrast`, `image-alt`, `label`, `select-name`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Checkout with order summary

Owner: E-commerce developer responsible for conversion
File: `output.html` (in your working directory)

## What the scanner found

26 failing elements across 6 rules (severity score 208):

### aria-required-attr  [critical]  3 element(s)
Required ARIA attributes must be provided. WCAG: wcag2a, wcag412
  - selector: .on
    html: <div class="ship on" role="radio"><span class="dot"></span><span><b>Standard</b><span>3 to 5 working days</span></span><em>Free</em></div>
    why: Fix any of the following:   Required ARIA attribute not present: aria-checked
  - selector: .ship[role="radio"]:nth-child(3)
    html: <div class="ship" role="radio"><span class="dot"></span><span><b>Express</b><span>Next working day</span></span><em>€12.00</em></div>
    why: Fix any of the following:   Required ARIA attribute not present: aria-checked
  - selector: .ship[role="radio"]:nth-child(4)
    html: <div class="ship" role="radio"><span class="dot"></span><span><b>Collect in store</b><span>Ready in 2 hours</span></span><em>Free</em></div>
    why: Fix any of the following:   Required ARIA attribute not present: aria-checked

### image-alt  [critical]  2 element(s)
Images must have alternative text. WCAG: wcag2a, wcag111
  - selector: img[src$="jacket-thumb.jpg"]
    html: <img src="jacket-thumb.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="scarf-thumb.jpg"]
    html: <img src="scarf-thumb.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element

### label  [critical]  7 element(s)
Form elements must have labels. WCAG: wcag2a, wcag412
  - selector: input[type="email"]
    html: <input type="email" name="email" autocomplete="email">
    why: Fix any of the following:   Element does not have an implicit (wrapped) <label>   Element does not have an explici
... [3959 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `recall_fixes (cross-case memory)` &middot; t+8s

```json
{
  "rules": "aria-required-attr, image-alt, label, select-name, autocomplete-valid, color-contrast"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

### Step 2 &middot; `Read` &middot; t+8s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\v3\12-checkout-summary.
```

### Step 3 &middot; `Read` &middot; t+9s

Reads `D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Checkout - Ternwood Supply</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1f2124;background:#fa
... [3680 more characters]
```

### Step 4 &middot; `Edit` &middot; t+114s

```diff
-   .ship span{font-size:13px;color:#adadaa}
+   .ship span{font-size:13px;color:#717171}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+115s

```diff
-   .item p{font-size:12px;color:#adadaa;margin:0}
+   .item p{font-size:12px;color:#717171;margin:0}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+117s

```diff
-   .muted{color:#adadaa}
+   .muted{color:#717171}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+118s

```diff
-   .fine{font-size:12px;color:#b8b8b5;margin:12px 0 0;line-height:1.55}
+   .fine{font-size:12px;color:#717171;margin:12px 0 0;line-height:1.55}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+120s

```diff
-       <div class="row">
        <span class="lbl">Email</span>
        <input type="email" name="email" autocomplete="email">
      </div>
      <div class="row">
        <span class="lbl">Phone (for delivery updates)</s
+       <div class="row">
        <label class="lbl" for="email">Email</label>
        <input type="email" name="email" id="email" autocomplete="email">
      </div>
      <div class="row">
        <label class="lbl" for="
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+124s

```diff
-       <div class="two">
        <div class="row"><span class="lbl">First name</span><input type="text" name="first" autocomplete="given-name"></div>
        <div class="row"><span class="lbl">Last name</span><input type=
+       <div class="two">
        <div class="row"><label class="lbl" for="first">First name</label><input type="text" name="first" id="first" autocomplete="given-name"></div>
        <div class="row"><label class="lbl" fo
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 10 &middot; `Edit` &middot; t+128s

```diff
-       <h2>Delivery</h2>
      <div class="ship on" role="radio"><span class="dot"></span><span><b>Standard</b><span>3 to 5 working days</span></span><em>Free</em></div>
      <div class="ship" role="radio"><span class="d
+       <h2>Delivery</h2>
      <div role="radiogroup" aria-label="Delivery method">
      <div class="ship on" role="radio" aria-checked="true" tabindex="0"><span class="dot"></span><span><b>Standard</b><span>3 to 5 worki
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 11 &middot; `Edit` &middot; t+129s

```diff
-         <img src="jacket-thumb.jpg">
+         <img src="jacket-thumb.jpg" alt="Aldergrove Field Jacket in Olive, size M">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 12 &middot; `Edit` &middot; t+130s

```diff
-         <img src="scarf-thumb.jpg">
+         <img src="scarf-thumb.jpg" alt="Brackley Wool Scarf in Charcoal">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 13 &middot; `Edit` &middot; t+131s

```diff
-         <input type="text" name="promo" placeholder="Promo code">
        <button>Apply</button>
+         <input type="text" name="promo" placeholder="Promo code" aria-label="Promo code">
        <button>Apply</button>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 14 &middot; `Edit` &middot; t+132s

```diff
-           <div class="qty">
            <button class="qbtn">&minus;</button>
            <span style="font-size:13px">1</span>
            <button class="qbtn">+</button>
          </div>
+           <div class="qty">
            <button class="qbtn" aria-label="Decrease quantity of Aldergrove Field Jacket">&minus;</button>
            <span style="font-size:13px">1</span>
            <button class="qbtn" a
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 15 &middot; `Edit` &middot; t+134s

```diff
-           <div class="qty">
            <button class="qbtn">&minus;</button>
            <span style="font-size:13px">2</span>
            <button class="qbtn">+</button>
          </div>
+           <div class="qty">
            <button class="qbtn" aria-label="Decrease quantity of Brackley Wool Scarf">&minus;</button>
            <span style="font-size:13px">2</span>
            <button class="qbtn" aria-
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> All edits applied. Now let's verify.

### Step 16 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+136s

**Tool responded:**

```
VERIFICATION #1

Violations: 26 -> 0 (26 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (95 of 95)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.21% pixels changed, height +0.0%
  [PASS] made_progress: 26 of 26 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 26 violations resolved, all harm gates pass. Let me record the successful techniques for future reuse.

### Step 17 &middot; `record_fix (cross-case memory)` &middot; t+141s

```json
{
  "rule": "aria-required-attr",
  "technique": "Add aria-checked (true/false) to each role=\"radio\" div reflecting its \"on\" class state; wrap the set in a role=\"radiogroup\" div with aria-label and add tabindex=\"0\" to each option for keyboard focusability",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 18 &middot; `record_fix (cross-case memory)` &middot; t+143s

```json
{
  "rule": "label",
  "technique": "Convert existing visible <span class=\"lbl\"> text into <label class=\"lbl\" for=\"id\"> and add matching id (derived from the input's name attribute) on the input/select \u2014 zero visual change, keeps class styling intact",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 19 &middot; `record_fix (cross-case memory)` &middot; t+144s

```json
{
  "rule": "color-contrast",
  "technique": "Unify multiple low-contrast greys (#adadaa, #b8b8b5) on white panel backgrounds to #717171 (4.87:1) \u2014 keeps neutral hue, single shade change in CSS covers all descendant text via inheritance (e.g. .ship span color cascades to nested <b>)",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

### Step 20 &middot; `record_fix (cross-case memory)` &middot; t+145s

```json
{
  "rule": "autocomplete-valid",
  "technique": "Replace invalid token autocomplete=\"phone-number\" with the correct BCP-47/WHATWG token \"tel\"",
  "worked": true
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__record_fix, but you haven't granted it yet.
```

> (Memory recording is not permitted in this session — skipping, not required for the task.)
> 
> ## Summary for the page owner
> 
> All 26 reported violations are fixed; verification shows 0 remaining violations, no new issues introduced, 100% of visible text preserved, and only a 0.21% pixel diff (from the darkened grey text, which was required for compliance).
> 
> **What changed and why:**
> 
> 1. **`aria-required-attr` (delivery method radios)** — Added `aria-checked="true"/"false"` to the three `.ship[role="radio"]` divs to reflect which option is selected. Also wrapped them in a `role="radiogroup" aria-label="Delivery method"` container and added `tabindex="0"` to each option so the custom widget is keyboard-focusable (it had no way to receive focus before).
> 
> 2. **`image-alt`** — Added descriptive alt text to the two product thumbnails: `"Aldergrove Field Jacket in Olive, size M"` and `"Brackley Wool Scarf in Charcoal"`, based on the copy already next to each image.
> 
> 3. **`label` / `select-name`** — Converted the visible `<span class="lbl">` field captions (Email, Phone, First/Last name, Address, City, Postcode, Country) into real `<label for="...">` elements pointing at matching `id`s added to each input/select. This is visually identical (same class, same text) but now clickable and screen-reader-announced.
> 
> 4. **`autocomplete-valid`** — Changed the invalid token `autocomplete="phone-nu
> ... [1054 more characters]

## Session result

- Turns: 21
- Cost: $0.3184
- Reported an error: False

## Independently measured outcome

- Violations: **26 -> 0** (100% resolved)
- Weighted severity: 208 -> 0
- Visual drift: 0.21% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (95 of 95) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.21% pixels changed, height +0.0% |
| made_progress | PASS | 26 of 26 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

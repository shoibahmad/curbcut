# Trajectory: 12-checkout-summary

**Configuration:** `final [skill, verification, memory, reviewer]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **26 failing elements** across 6 rules: `aria-required-attr`, `autocomplete-valid`, `color-contrast`, `image-alt`, `label`, `select-name`

## Instructions given to the agent

System prompt: 11499 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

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
... [4431 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+7s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\final\12-checkout-summary.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+8s

```json
{
  "rules": "aria-required-attr, image-alt, label, select-name, autocomplete-valid, color-contrast"
}
```

**Tool responded:**

```
## What earlier pages in this run already taught you

Techniques that passed verification on earlier pages:
- **image-alt**: For informative-but-uncaptioned photo-grid images with no surrounding caption text, wrote short descriptive alt from filename + page context (careers page office/team photos): "Our office in Lisbon", "The team at a company offsite", "A desk setup at one of our offices". Avoided "image of"/filename literals. (held up on 1 page)
- **select-name**: No visible label text existed anywhere on page for the filter select, so added aria-label="Filter roles by location" directly on the <select> rather than fabricating a visible <label> that would alter layout. (held up on 1 page)
- **color-contrast**: 17 failing elements traced back to just 5 shared CSS rules (.lede, .dept, .role p, .role .apply, .note) — fixed each rule once instead of per-element. Grey text #a5a5a5 -> #717171 (4.87:1) for normal-weight small/medium text; #b5b5b5 -> #595959 (7.0:1) for bold uppercase small text; button background #2f7ed8 -> #1f5fb0 (white text now ~6.3:1) keeping the same hue family so the design didn't change color identity, only lightness. (held up on 1 page)
- **color-contrast**: Extended the earlier-page anchors to a page with a near-white tinted background (#f4f7fa, not pure white). #a9a9a9 on #f4f7fa computes to only ~4.54:1 with #717171 (too close to the line to trust rounding) so used #595959 (7.0:1 anchor) instead for that one rule; #717171 (4.87:1) was safe on true #ffffff backgrounds (.cat span, .foot p). For a light link blue #9dc0e6 failing on white, darkened within the same hue (~211°) to #1f5fb0 (~6.3:1), reusing a shade already used elsewhere on the page for brand-blue consistency instead of inventing a new blue. (held up on 1 page)

Treat these as a starti
... [71 more characters]
```

### Step 3 &middot; `Read` &middot; t+10s

Reads `D:\Micro1 hackathon\results\final\12-checkout-summary\output.html`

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

### Step 4 &middot; `Edit` &middot; t+92s

```diff
-   .ship span{font-size:13px;color:#adadaa}
+   .ship span{font-size:13px;color:#717171}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+93s

```diff
-   .item p{font-size:12px;color:#adadaa;margin:0}
+   .item p{font-size:12px;color:#717171;margin:0}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+94s

```diff
-   .muted{color:#adadaa}
+   .muted{color:#717171}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+95s

```diff
-   .fine{font-size:12px;color:#b8b8b5;margin:12px 0 0;line-height:1.55}
+   .fine{font-size:12px;color:#717171;margin:12px 0 0;line-height:1.55}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+97s

```diff
-       <div class="row">
        <span class="lbl">Email</span>
        <input type="email" name="email" autocomplete="email">
      </div>
      <div class="row">
        <span class="lbl">Phone (for delivery updates)</s
+       <div class="row">
        <label class="lbl" for="email">Email</label>
        <input type="email" id="email" name="email" autocomplete="email">
      </div>
      <div class="row">
        <label class="lbl" for="
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+102s

```diff
-         <div class="row"><span class="lbl">First name</span><input type="text" name="first" autocomplete="given-name"></div>
        <div class="row"><span class="lbl">Last name</span><input type="text" name="last" autoc
+         <div class="row"><label class="lbl" for="first">First name</label><input type="text" id="first" name="first" autocomplete="given-name"></div>
        <div class="row"><label class="lbl" for="last">Last name</labe
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 10 &middot; `Edit` &middot; t+105s

```diff
-       <div class="ship on" role="radio"><span class="dot"></span><span><b>Standard</b><span>3 to 5 working days</span></span><em>Free</em></div>
      <div class="ship" role="radio"><span class="dot"></span><span><b>Expr
+       <div role="radiogroup" aria-label="Delivery method">
        <div class="ship on" role="radio" aria-checked="true" tabindex="0"><span class="dot"></span><span><b>Standard</b><span>3 to 5 working days</span></span><
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 11 &middot; `Edit` &middot; t+106s

```diff
-         <img src="jacket-thumb.jpg">
+         <img src="jacket-thumb.jpg" alt="Aldergrove Field Jacket">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 12 &middot; `Edit` &middot; t+107s

```diff
-         <img src="scarf-thumb.jpg">
+         <img src="scarf-thumb.jpg" alt="Brackley Wool Scarf">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 13 &middot; `Edit` &middot; t+107s

```diff
-         <input type="text" name="promo" placeholder="Promo code">
+         <input type="text" name="promo" placeholder="Promo code" aria-label="Promo code">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> All edits applied. Now let's scan and verify.

### Step 14 &middot; `scan_page (axe-core)` &middot; t+109s

**Tool responded:**

```
No WCAG 2.1 A/AA violations detected.
```

### Step 15 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+112s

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

> All gates pass. Now let's get the fix-reviewer subagent's assessment.

### Step 16 &middot; `Task (fix-reviewer subagent)` &middot; t+126s

Review the accessibility remediation applied to the checkout page at D:\Micro1 hackathon\results\final\12-checkout-summary\output.html.

Context: this was a checkout page with order summary. The original scanner found 26 failing elements across 6 rules: aria-required-attr (3 shipping-method radio divs missing aria-checked), image-alt (2 product thumbnail images missing alt), label (7 form inputs with only a visible sibling <span class="lbl"> instead of a real <label>), select-name (1 country <select> with the same visible-span-not-a-label problem), autocomplete-valid (1 phone input using the i

### Step 17 &middot; `Read` &middot; t+128s

Reads `D:\Micro1 hackathon\results\final\12-checkout-summary\output.html`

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
... [3679 more characters]
```

### Step 18 &middot; `Grep` &middot; t+247s

```json
{
  "pattern": "class=\"lbl\"",
  "path": "D:\\Micro1 hackathon\\results\\final\\12-checkout-summary\\output.html",
  "output_mode": "content",
  "-n": true
}
```

**Tool responded:**

```
55:        <label class="lbl" for="email">Email</label>
59:        <label class="lbl" for="phone">Phone (for delivery updates)</label>
67:        <div class="row"><label class="lbl" for="first">First name</label><input type="text" id="first" name="first" autocomplete="given-name"></div>
68:        <div class="row"><lab
... [622 more characters]
```

### Step 19 &middot; `Grep` &middot; t+247s

```json
{
  "pattern": "script",
  "path": "D:\\Micro1 hackathon\\results\\final\\12-checkout-summary\\output.html",
  "output_mode": "content",
  "-n": true
}
```

**Tool responded:**

```
No matches found
```

> The reviewer flagged a real issue: I put `tabindex="0"` on all three radio divs instead of a roving-tabindex pattern (single tab stop into the group). Let me fix that.

### Step 20 &middot; `Edit` &middot; t+280s

```diff
-         <div class="ship on" role="radio" aria-checked="true" tabindex="0"><span class="dot"></span><span><b>Standard</b><span>3 to 5 working days</span></span><em>Free</em></div>
        <div class="ship" role="radio" a
+         <div class="ship on" role="radio" aria-checked="true" tabindex="0"><span class="dot"></span><span><b>Standard</b><span>3 to 5 working days</span></span><em>Free</em></div>
        <div class="ship" role="radio" a
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\12-checkout-summary\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 21 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+282s

**Tool responded:**

```
VERIFICATION #2

Violations: 26 -> 0 (26 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (95 of 95)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.21% pixels changed, height +0.0%
  [PASS] made_progress: 26 of 26 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates still pass after the roving-tabindex fix. Now recording the fixes used.

### Step 22 &middot; `record_fix (cross-case memory)` &middot; t+289s

```json
{
  "rule": "aria-required-attr",
  "technique": "Custom role=\"radio\" divs with no aria-checked: added aria-checked=\"true\" on the pre-selected option and aria-checked=\"false\" on the others, wrapped the three in a new role=\"radiogroup\" aria-label=\"Delivery method\" div (axe didn't require the wrapper but the radio role needs a radiogroup parent for f",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for aria-required-attr
```

### Step 23 &middot; `record_fix (cross-case memory)` &middot; t+291s

```json
{
  "rule": "image-alt",
  "technique": "Order-summary product thumbnails where an adjacent <h3> already names the product and an adjacent <p> gives color/size: used alt matching just the product name (e.g. alt=\"Aldergrove Field Jacket\"), not repeating the color/size already in the <p>. Reviewer confirmed this is a defensible, common check",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for image-alt
```

### Step 24 &middot; `record_fix (cross-case memory)` &middot; t+294s

```json
{
  "rule": "label",
  "technique": "Every input had a visible sibling <span class=\"lbl\">Text</span> immediately before it \u2014 converted each span to <label class=\"lbl\" for=\"id\">Text</label> and added a matching id (derived from the input's name attribute: email, phone, first, last, addr1, city, zip) to the input/select. Zero visual chan",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for label
```

### Step 25 &middot; `record_fix (cross-case memory)` &middot; t+295s

```json
{
  "rule": "select-name",
  "technique": "Same as label rule: visible <span class=\"lbl\">Country</span> sibling existed, converted to <label class=\"lbl\" for=\"country\"> and added id=\"country\" to the <select>.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for select-name
```

### Step 26 &middot; `record_fix (cross-case memory)` &middot; t+296s

```json
{
  "rule": "autocomplete-valid",
  "technique": "autocomplete=\"phone-number\" is not a WHATWG token; replaced with the valid token \"tel\" on the phone input. Single attribute value change.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for autocomplete-valid
```

### Step 27 &middot; `record_fix (cross-case memory)` &middot; t+299s

```json
{
  "rule": "color-contrast",
  "technique": "12 failing elements (bold 14px, normal 13px, and normal 12px text) traced to 4 shared CSS rules: .ship span (also governs the bold <b> shipping-option name via color inheritance from its wrapping span), .item p, .muted, .fine. Two different starting colors (#adadaa and #b8b8b5) both landed on the sa",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

> ## Summary for the checkout page owner
> 
> All 26 reported violations are resolved (verified: 0 violations, all harm gates pass, 100% of visible content preserved, 0.21% pixel diff, 0% height change).
> 
> **What changed:**
> 
> - **Shipping method radios** (`aria-required-attr`): added `aria-checked` (true/false) to the three `role="radio"` divs, wrapped them in `role="radiogroup" aria-label="Delivery method"`, and set a roving tabindex — `tabindex="0"` on the selected option, `-1"` on the others — so keyboard users get one tab stop into the group instead of three. **Caveat:** the page has no `<script>` anywhere (not even for the qty +/− buttons), so there's no arrow-key/click handler to move the roving tabindex or toggle `aria-checked` between options. The markup now declares the correct contract, but someone needs to wire up the actual keyboard/click behavior in JS — that's a functional gap outside what a markup fix can close.
> - **Product thumbnails** (`image-alt`): added `alt="Aldergrove Field Jacket"` and `alt="Brackley Wool Scarf"`.
> - **Form labels** (`label`, `select-name`): converted the visible `<span class="lbl">` sitting next to each field into a real `<label for="...">`, with matching `id`s on email, phone, first, last, addr1, city, zip, and the country select. Zero visual change — `.lbl` styling is class-based. Also added `aria-label="Promo code"` to the promo input, which is
> ... [1043 more characters]

## Session result

- Turns: 25
- Cost: $0.5666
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

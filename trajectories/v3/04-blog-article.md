# Trajectory: 04-blog-article

**Configuration:** `v3 [skill, verification]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **13 failing elements** across 6 rules: `aria-hidden-focus`, `color-contrast`, `frame-title`, `html-lang-valid`, `image-alt`, `link-in-text-block`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Long-form engineering blog post

Owner: Developer advocate publishing through a static site generator
File: `output.html` (in your working directory)

## What the scanner found

13 failing elements across 6 rules (severity score 86):

### image-alt  [critical]  2 element(s)
Images must have alternative text. WCAG: wcag2a, wcag111
  - selector: img[src$="query-latency.png"]
    html: <img src="query-latency.png" width="672" height="300">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="architecture.png"]
    html: <img src="architecture.png" width="672" height="280">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element

### aria-hidden-focus  [serious]  1 element(s)
ARIA hidden element must not be focusable or contain focusable elements. WCAG: wcag2a, wcag412
  - selector: .share
    html: <div class="share" aria-hidden="true">     <span>Share this article</span>     <a href="#share-x">Post</a>     <a href="#share-in">LinkedIn</a>     <a href="#copy">Copy link</a>...
    why: Fix all of the following:   Focusable content should have tabindex="-1" or be removed from the DOM

### color-contrast  [serious]  5 element(s)
Elements must meet minimum color contrast ratio thresholds. WCAG: wcag2aa, wcag143
  - selector: .kicker
    html: <p class="kicker">Engineering</p>
    why: Fix any of the following:   Element has insufficient color contrast of 2.16 (foreground color: #b0b0b0, background color: #ffffff, font size: 9.0pt (12px), font weight: normal). Expected contrast ratio of 4.5:1
  - selector: .byline
    html: <p class="byline">Priya Raman · 12 March 2026 · 9 min read</p>
    why: Fix any of the following:   Element has insufficient color contrast of 2.32 (foreground color: #aaaaaa, background color: #ffffff, font size: 10.5pt (14px), font weight: normal). Expected contr
... [3145 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+7s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\v3\04-blog-article.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+8s

```json
{
  "rules": "image-alt, aria-hidden-focus, color-contrast, frame-title, html-lang-valid, link-in-text-block"
}
```

**Tool responded:**

```
Claude requested permissions to use mcp__curbcut__recall_fixes, but you haven't granted it yet.
```

### Step 3 &middot; `Read` &middot; t+9s

Reads `D:\Micro1 hackathon\results\v3\04-blog-article\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="english">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>What we learned migrating 400 dashboards - Northwind Blog</title>
7	<style>
8	  *{box-sizing:border-box}
9	  body{margin:0;font-family:Georgia,'Times New Roman',ser
... [3680 more characters]
```

### Step 4 &middot; `Edit` &middot; t+39s

```diff
- <html lang="english">
+ <html lang="en">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\04-blog-article\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+41s

```diff
-   .kicker{font-family:-apple-system,Segoe UI,sans-serif;font-size:12px;letter-spacing:.1em;
          text-transform:uppercase;color:#b0b0b0;margin:0 0 12px}
  h1{font-size:38px;line-height:1.2;margin:0 0 14px;letter-spa
+   .kicker{font-family:-apple-system,Segoe UI,sans-serif;font-size:12px;letter-spacing:.1em;
          text-transform:uppercase;color:#767676;margin:0 0 12px}
  h1{font-size:38px;line-height:1.2;margin:0 0 14px;letter-spa
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\04-blog-article\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+42s

```diff
-     <img src="query-latency.png" width="672" height="300">
+     <img src="query-latency.png" width="672" height="300" alt="P95 latency was high and volatile before the migration, then dropped and flattened near-zero afterward, with no spikes during cutover.">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\04-blog-article\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+43s

```diff
-     <img src="architecture.png" width="672" height="280">
+     <img src="architecture.png" width="672" height="280" alt="Writes fan out to both the old Postgres replica and the new columnar engine, with shared reference tables kept in sync between them.">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\04-blog-article\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+45s

```diff
-     <iframe src="about:blank" width="100%" height="220" style="border:1px solid #e6e8eb;border-radius:8px"></iframe>
+     <iframe src="about:blank" width="100%" height="220" style="border:1px solid #e6e8eb;border-radius:8px" title="Interactive latency dashboard demo"></iframe>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\04-blog-article\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+46s

```diff
-   <div class="share" aria-hidden="true">
+   <div class="share">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\v3\04-blog-article\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's run the scan and verification.

### Step 10 &middot; `scan_page (axe-core)` &middot; t+48s

**Tool responded:**

```
No WCAG 2.1 A/AA violations detected.
```

### Step 11 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+52s

**Tool responded:**

```
VERIFICATION #1

Violations: 13 -> 0 (13 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (374 of 374)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.33% pixels changed, height +0.0%
  [PASS] made_progress: 13 of 13 violation nodes resolved

Clean: no violations left and no harm done.
```

> All 13 violations resolved, all harm gates pass, and 100% of the original content is retained.
> 
> ## Summary for the page owner
> 
> **Fixed (13 elements, 6 rules):**
> 
> - **`html-lang-valid`** — `lang="english"` → `lang="en"` (valid BCP 47 subtag).
> - **`image-alt`** (2 images) — Added descriptive alt text for `query-latency.png` and `architecture.png`, written to convey the *finding* (what the chart/diagram shows), complementing rather than repeating the existing figcaptions.
> - **`frame-title`** — Added `title="Interactive latency dashboard demo"` to the embedded `<iframe>`.
> - **`aria-hidden-focus`** — Removed `aria-hidden="true"` from `.share`. The div contains three real links ("Post", "LinkedIn", "Copy link") that were being hidden from assistive tech while remaining keyboard-focusable — a broken, disorienting experience. The content isn't duplicated elsewhere on the page, so unhiding it was the correct fix rather than adding `tabindex="-1"`.
> - **`color-contrast`** (5 elements) — Darkened four low-contrast greys to `#767676` (4.54:1 on white, passes AA): `.kicker`, `.byline`, `figcaption`, and `.share`'s text color. Kept the same warm-neutral hue family, just adjusted lightness.
> - **`link-in-text-block`** (3 links) — Added `text-decoration: underline` for links inside paragraphs (`p a`), scoped so it doesn't affect the pill-styled `.share` links. The three inline links (`#slow-log`
> ... [386 more characters]

## Session result

- Turns: 12
- Cost: $0.1535
- Reported an error: False

## Independently measured outcome

- Violations: **13 -> 0** (100% resolved)
- Weighted severity: 86 -> 0
- Visual drift: 0.33% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (374 of 374) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.33% pixels changed, height +0.0% |
| made_progress | PASS | 13 of 13 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

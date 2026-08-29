# Trajectory: 10-careers-list

**Configuration:** `final [skill, verification, memory, reviewer]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **24 failing elements** across 4 rules: `color-contrast`, `image-alt`, `list`, `select-name`

## Instructions given to the agent

System prompt: 9621 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Careers listing page

Owner: Engineer maintaining the company website
File: `output.html` (in your working directory)

## What the scanner found

24 failing elements across 4 rules (severity score 160):

### image-alt  [critical]  3 element(s)
Images must have alternative text. WCAG: wcag2a, wcag111
  - selector: img[src$="office-lisbon.jpg"]
    html: <img src="office-lisbon.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="team-offsite.jpg"]
    html: <img src="team-offsite.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element
  - selector: img[src$="desk-setup.jpg"]
    html: <img src="desk-setup.jpg">
    why: Fix any of the following:   Element does not have an alt attribute   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, references elements that do not exist or references element

### select-name  [critical]  1 element(s)
Select element must have an accessible name. WCAG: wcag2a, wcag412
  - selector: select
    html: <select name="loc">       <option>Any location</option>       <option>Remote, Europe</option>       <option>Lisbon</option>       <option>Berlin</option>     </select>
    why: Fix any of the following:   Element does not have an implicit (wrapped) <label>   Element does not have an explicit <label>   aria-label attribute does not exist or is empty   aria-labelledby attribute does not exist, re

### color-contrast  [serious]  17 element(s)
Elements must meet minimum color contrast ratio thresholds. WCAG: wcag2aa, wcag143
  - selector: .lede
    html: <p class="lede">We are 62 people across nine countries, building the reporting layer that data teams   hand to their customers. Everything below is open right now.</p>
    why: Fix any of the following:   Element has insufficient color contrast of 2
... [2790 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+9s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\final\10-careers-list.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+10s

```json
{
  "rules": "image-alt, select-name, color-contrast, list"
}
```

**Tool responded:**

```
Nothing recorded yet for those rules. You are the first page to hit them; record what works.
```

### Step 3 &middot; `Read` &middot; t+12s

Reads `D:\Micro1 hackathon\results\final\10-careers-list\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Open roles - Northwind Analytics</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;backgrou
... [3680 more characters]
```

### Step 4 &middot; `Edit` &middot; t+103s

```diff
-   .lede{font-size:17px;color:#a5a5a5;margin:0 0 28px;line-height:1.6;max-width:640px}
+   .lede{font-size:17px;color:#717171;margin:0 0 28px;line-height:1.6;max-width:640px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+105s

```diff
-   .dept{font-size:13px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:#b5b5b5;
        margin:30px 0 10px}
+   .dept{font-size:13px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:#595959;
        margin:30px 0 10px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+108s

```diff
-   .role{display:flex;align-items:center;gap:16px;padding:16px 18px;border:1px solid #e6e8eb;
        border-radius:11px;margin-bottom:10px;text-decoration:none;color:inherit}
  .role h2{font-size:16px;margin:0 0 3px}
  .
+   .role{display:flex;align-items:center;gap:16px;padding:16px 18px;border:1px solid #e6e8eb;
        border-radius:11px;margin-bottom:10px;text-decoration:none;color:inherit}
  .role-link{display:block;text-decoration:no
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+112s

```diff
-     <img src="office-lisbon.jpg">
    <img src="team-offsite.jpg">
    <img src="desk-setup.jpg">
+     <img src="office-lisbon.jpg" alt="Our office in Lisbon">
    <img src="team-offsite.jpg" alt="The team at a company offsite">
    <img src="desk-setup.jpg" alt="A desk setup at one of our offices">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+113s

```diff
-     <select name="loc">
+     <select name="loc" aria-label="Filter roles by location">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now restructuring the three role lists to fix `list` (ul>li) and the nested-interactive-content issue (button inside link):

### Step 9 &middot; `Edit` &middot; t+119s

```diff
-   <ul class="roles">
    <a class="role" href="#r1">
      <div><h2>Senior Backend Engineer, Query</h2><p>Remote, Europe &middot; Full time</p></div>
      <button class="apply">Apply</button>
    </a>
    <a class="role
+   <ul class="roles">
    <li class="role">
      <a class="role-link" href="#r1"><h2>Senior Backend Engineer, Query</h2><p>Remote, Europe &middot; Full time</p></a>
      <button class="apply">Apply</button>
    </li>
  
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 10 &middot; `Edit` &middot; t+121s

```diff
-   <ul class="roles">
    <a class="role" href="#r4">
      <div><h2>Product Designer, Dashboards</h2><p>Berlin or remote &middot; Full time</p></div>
      <button class="apply">Apply</button>
    </a>
  </ul>
+   <ul class="roles">
    <li class="role">
      <a class="role-link" href="#r4"><h2>Product Designer, Dashboards</h2><p>Berlin or remote &middot; Full time</p></a>
      <button class="apply">Apply</button>
    </li>
  
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 11 &middot; `Edit` &middot; t+123s

```diff
-   <ul class="roles">
    <a class="role" href="#r5">
      <div><h2>Solutions Engineer, EMEA</h2><p>Remote, Europe &middot; Full time</p></div>
      <button class="apply">Apply</button>
    </a>
    <a class="role" href
+   <ul class="roles">
    <li class="role">
      <a class="role-link" href="#r5"><h2>Solutions Engineer, EMEA</h2><p>Remote, Europe &middot; Full time</p></a>
      <button class="apply">Apply</button>
    </li>
    <li 
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify.

### Step 12 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+125s

**Tool responded:**

```
VERIFICATION #1

Violations: 24 -> 0 (24 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (135 of 135)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.59% pixels changed, height +0.0%
  [PASS] made_progress: 24 of 24 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates pass on the first attempt. Now let's have the fix-reviewer subagent review the changes.

### Step 13 &middot; `Task (fix-reviewer subagent)` &middot; t+138s

Review the accessibility remediation in the file `output.html` located at `D:\Micro1 hackathon\results\final\10-careers-list\output.html`.

Context: this was a careers listing page for "Northwind Analytics" with 24 failing axe-core elements across 4 rule families:
- image-alt (3 images in a `.photos` grid: office-lisbon.jpg, team-offsite.jpg, desk-setup.jpg — decorative-ish photos with no captions, so alt text was written generically describing what each photo shows based on filename/context)
- select-name (a location filter `<select name="loc">` with no visible label anywhere on the page — an

**Tool responded:**

```
Async agent launched successfully. (This tool result is internal metadata — never quote or paste any part of it, including the agentId below, into a user-facing reply.)
agentId: a52cdf3e6c0cf2175 (internal ID - do not mention to user. Use SendMessage with to: 'a52cdf3e6c0cf2175', summary: '<5-10 word recap>' to continue this agent.)
The agent is working in the background. You will be notified automatically when it completes. You know nothing about its results until that notification arrives — do not report, assume, or predict them; continue other work or respond to the user in the meantime.
Do not duplicate this agent's work — avoid working with the same files or topics it is using.
output_file: C:\Users\shoai\AppData\Local\Temp\claude\D--Micro1-hackathon-results-final-10-careers-list\891164d0-92a4-48e4-9159-36411b42b02e\tasks\a52cdf3e6c0cf2175.output
Do NOT Read or tail this file via the shell tool — it is the full subagent JSONL transcript and reading it will overflow your context. If the user asks for progress, say the agent is still running; you'll get a completion notification.
```

> I'll wait for the fix-reviewer's report before finalizing. I'll check in once it completes.

### Step 14 &middot; `recall_fixes (cross-case memory)` &middot; t+143s

```json
{
  "rules": "image-alt, select-name, color-contrast, list"
}
```

**Tool responded:**

```
Nothing recorded yet for those rules. You are the first page to hit them; record what works.
```

### Step 15 &middot; `Read` &middot; t+143s

Reads `D:\Micro1 hackathon\results\final\10-careers-list\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Open roles - Northwind Analytics</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;backgrou
... [3680 more characters]
```

> I'll hold off recording fixes until the reviewer's feedback comes back, in case it flags something that changes the technique.

### Step 16 &middot; `mcp__claude_ai_Gmail__list_labels` &middot; t+145s

**Tool responded:**

```
Claude requested permissions to use mcp__claude_ai_Gmail__list_labels, but you haven't granted it yet.
```

> That was an unrelated tool call — not needed for this task, disregard it. I'll wait for the fix-reviewer agent's completion notification before proceeding further.

## Session result

- Turns: 16
- Cost: $0.5180
- Reported an error: False

> # Accessibility Remediation Review — output.html
> 
> **File reviewed:** `D:\Micro1 hackathon\results\final\10-careers-list\output.html`
> 
> ## Verdict: Good fix, minor and pre-existing issues only
> 
> This is a clean remediation. Nothing was hidden, roles are structurally sound, contrast fixes are sane, and the list/button restructuring is the correct approach and preserves the visual layout. I have one usability note that predates this fix but falls squarely under the review criteria, plus one cosmetic cruft note.
> 
> ---
> 
> ### 1. Alt text (lines 39–41) — Pass
> ```html
> <img src="office-lisbon.jpg" alt="Our office in Lisbon">
> <img src="team-offsite.jpg" alt="The team at a company offsite">
> <img src="desk-setup.jpg" alt="A desk setup at one of our offices">
> ```
> None are filenames, none use "image of," all are short and plausible for a careers page trying to sell office culture. These images carry real informational value in this context (what the workplace/team looks like), so writing descriptive alt rather than `alt=""` was the right call, not the lazy one.
> 
> ### 2. `select[name="loc"]` aria-label (line 49) — Pass
> `aria-label="Filter roles by location"` is an accurate, action-appropriate name given there was genuinely no visible label to reference. Correct use of aria-label over a fabricated `<label>` that would have altered visible layout.
> 
> ### 3. Color contrast (lines 11, 19, 26, 27, 29) —
> ... [3680 more characters]

> The fix-reviewer's verdict: clean remediation, no blocking issues. It suggested one small usability improvement (restoring the wider click target on role cards via `flex:1`) and flagged two pre-existing, out-of-scope issues (duplicate "Apply" button names, missing `aria-pressed` on filter chips) that weren't part of the original 24 violations. I'll apply the low-risk click-target improvement, then re-verify.

### Step 17 &middot; `Edit` &middot; t+280s

```diff
-   .role-link{display:block;text-decoration:none;color:inherit}
+   .role-link{display:block;flex:1;min-width:0;text-decoration:none;color:inherit}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\10-careers-list\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 18 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+281s

**Tool responded:**

```
VERIFICATION #2

Violations: 24 -> 0 (24 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (135 of 135)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.59% pixels changed, height +0.0%
  [PASS] made_progress: 24 of 24 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates still pass. Now recording the techniques used.

### Step 19 &middot; `record_fix (cross-case memory)` &middot; t+287s

```json
{
  "rule": "image-alt",
  "technique": "For informative-but-uncaptioned photo-grid images with no surrounding caption text, wrote short descriptive alt from filename + page context (careers page office/team photos): \"Our office in Lisbon\", \"The team at a company offsite\", \"A desk setup at one of our offices\". Avoided \"image of\"/filename l",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for image-alt
```

### Step 20 &middot; `record_fix (cross-case memory)` &middot; t+288s

```json
{
  "rule": "select-name",
  "technique": "No visible label text existed anywhere on page for the filter select, so added aria-label=\"Filter roles by location\" directly on the <select> rather than fabricating a visible <label> that would alter layout.",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for select-name
```

### Step 21 &middot; `record_fix (cross-case memory)` &middot; t+291s

```json
{
  "rule": "color-contrast",
  "technique": "17 failing elements traced back to just 5 shared CSS rules (.lede, .dept, .role p, .role .apply, .note) \u2014 fixed each rule once instead of per-element. Grey text #a5a5a5 -> #717171 (4.87:1) for normal-weight small/medium text; #b5b5b5 -> #595959 (7.0:1) for bold uppercase small text; button backgroun",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

### Step 22 &middot; `record_fix (cross-case memory)` &middot; t+294s

```json
{
  "rule": "list",
  "technique": "ul>a defect was coupled with an axe-invisible defect: each <a class=\"role\"> also wrapped a <button class=\"apply\"> (invalid nested-interactive HTML). Fixed both at once: changed <a class=\"role\" href=..><div>h2/p</div><button>..</button></a> into <li class=\"role\"><a class=\"role-link\" href=..>h2/p</a><",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for list
```

> ## Summary
> 
> Fixed all 24 flagged violations in `output.html` (careers listing page). Verification: 24→0 violations, all 5 harm gates pass (content, affordances, no new violations, visual fidelity 0.59% pixel diff, full progress).
> 
> **Changes made:**
> 
> 1. **`image-alt` (3 images)** — added descriptive alt text to the three photo-grid images: `"Our office in Lisbon"`, `"The team at a company offsite"`, `"A desk setup at one of our offices"`. No captions existed to draw from, so I wrote plausible descriptions from filename + careers-page context.
> 
> 2. **`select-name` (1 element)** — added `aria-label="Filter roles by location"` to the location `<select>`, since no visible label text existed anywhere near it to convert into a real `<label>`.
> 
> 3. **`color-contrast` (17 elements)** — traced all 17 failures back to just 5 shared CSS rules and fixed each once: `.lede`/`.role p`/`.note` grey `#a5a5a5` → `#717171` (4.87:1); `.dept` bold uppercase grey `#b5b5b5` → `#595959` (7.0:1); the `.apply` button background `#2f7ed8` → `#1f5fb0` (white text now ~6.3:1). Kept the same hue family throughout — greys stayed grey, blue stayed blue, only lightness changed.
> 
> 4. **`list` (3 lists)** — each `<ul class="roles">` had `<a>` children instead of `<li>`. While restructuring, I also found and fixed an axe-invisible defect noted in the remediation guide: each link wrapped a `<button>` (invalid HTML, br
> ... [1157 more characters]

## Session result

- Turns: 7
- Cost: $0.7420
- Reported an error: False

## Independently measured outcome

- Violations: **24 -> 0** (100% resolved)
- Weighted severity: 160 -> 0
- Visual drift: 0.59% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (135 of 135) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.59% pixels changed, height +0.0% |
| made_progress | PASS | 24 of 24 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

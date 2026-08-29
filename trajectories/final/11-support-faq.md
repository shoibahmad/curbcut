# Trajectory: 11-support-faq

**Configuration:** `final [skill, verification, memory, reviewer]`  
**Model:** `claude-sonnet-5`

## Starting state

axe-core found **12 failing elements** across 4 rules: `aria-allowed-attr`, `aria-valid-attr-value`, `button-name`, `color-contrast`

## Instructions given to the agent

System prompt: 10306 characters (role framing plus the `wcag-remediation` skill, plus the memory brief when memory is enabled).

<details><summary>Task prompt</summary>

```markdown
# Page to repair: Help centre with FAQ accordion

Owner: Support engineer maintaining the self-serve help centre
File: `output.html` (in your working directory)

## What the scanner found

12 failing elements across 4 rules (severity score 96):

### aria-allowed-attr  [critical]  4 element(s)
Elements must only use supported ARIA attributes. WCAG: wcag2a, wcag412
  - selector: div[aria-controls="a1"]
    html: <div class="q" aria-expanded="true" aria-controls="a1">       <span>Which warehouses can Northwind connect to?</span>       <i class="chev">−</i>     </div>
    why: Fix all of the following:   ARIA attribute is not allowed: aria-expanded="true"
  - selector: div[aria-controls="a2"]
    html: <div class="q" aria-expanded="false" aria-controls="a2">       <span>Do viewers count towards our seat limit?</span>       <i class="chev">+</i>     </div>
    why: Fix all of the following:   ARIA attribute is not allowed: aria-expanded="false"
  - selector: div[aria-controls="a3"]
    html: <div class="q" aria-expanded="false" aria-controls="a3">       <span>How is query usage measured?</span>       <i class="chev">+</i>     </div>
    why: Fix all of the following:   ARIA attribute is not allowed: aria-expanded="false"
  - selector: div[aria-controls="a4"]
    html: <div class="q" aria-expanded="false" aria-controls="a4">       <span>Can we self-host?</span>       <i class="chev">+</i>     </div>
    why: Fix all of the following:   ARIA attribute is not allowed: aria-expanded="false"

### aria-valid-attr-value  [critical]  1 element(s)
ARIA attributes must conform to valid values. WCAG: wcag2a, wcag412
  - selector: div[aria-controls="a1"]
    html: <div class="q" aria-expanded="true" aria-controls="a1">       <span>Which warehouses can Northwind connect to?</span>       <i class="chev">−</i>     </div>
    why: Fix all of the following:   Invalid ARIA attribute value: aria-controls="a1"

### button-name  [critical]  1 element(s)
Buttons must have discernible text. WCAG: wcag2a, wcag412
  - selector: .searchbar > button
    html: <button><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="5" fill="none" stroke="#fff" stroke-
... [2691 more characters]
```

</details>

## What the agent did

### Step 1 &middot; `Read` &middot; t+8s

Reads `D:\Micro1-hackathon\output.html`

**Tool responded:**

```
File does not exist. Note: your current working directory is D:\Micro1 hackathon\results\final\11-support-faq.
```

### Step 2 &middot; `recall_fixes (cross-case memory)` &middot; t+9s

```json
{
  "rules": "aria-allowed-attr, aria-valid-attr-value, button-name, color-contrast"
}
```

**Tool responded:**

```
## What earlier pages in this run already taught you

Techniques that passed verification on earlier pages:
- **color-contrast**: 17 failing elements traced back to just 5 shared CSS rules (.lede, .dept, .role p, .role .apply, .note) — fixed each rule once instead of per-element. Grey text #a5a5a5 -> #717171 (4.87:1) for normal-weight small/medium text; #b5b5b5 -> #595959 (7.0:1) for bold uppercase small text; button background #2f7ed8 -> #1f5fb0 (white text now ~6.3:1) keeping the same hue family so the design didn't change color identity, only lightness. (held up on 1 page)

Treat these as a starting point, not gospel. This page may differ; verification still decides.
```

### Step 3 &middot; `Read` &middot; t+10s

Reads `D:\Micro1 hackathon\results\final\11-support-faq\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Help centre - Northwind Support</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;backgroun
... [3679 more characters]
```

### Step 4 &middot; `Edit` &middot; t+100s

```diff
-   .hero p{color:#a9a9a9;font-size:15px;margin:0 0 22px}
+   .hero p{color:#595959;font-size:15px;margin:0 0 22px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 5 &middot; `Edit` &middot; t+101s

```diff
-   .cat span{display:block;font-size:12px;color:#adadad;margin-top:4px}
+   .cat span{display:block;font-size:12px;color:#717171;margin-top:4px}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 6 &middot; `Edit` &middot; t+102s

```diff
-   .a a{color:#9dc0e6}
+   .a a{color:#1f5fb0}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 7 &middot; `Edit` &middot; t+103s

```diff
-   .foot p{margin:0;font-size:14px;color:#a9a9a9;margin-right:auto}
+   .foot p{margin:0;font-size:14px;color:#717171;margin-right:auto}
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 8 &middot; `Edit` &middot; t+105s

```diff
-       <button><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="5" fill="none" stroke="#fff" stroke-width="1.7"/><path d="M11 11l4 4" stroke="#fff" stroke-width="1.7"/></svg></bu
+       <button aria-label="Search"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><circle cx="7" cy="7" r="5" fill="none" stroke="#fff" stroke-width="1.7"/><path d="M11 11l4 4" stroke
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 9 &middot; `Edit` &middot; t+107s

```diff
-     <div class="q" aria-expanded="true" aria-controls="a1">
      <span>Which warehouses can Northwind connect to?</span>
      <i class="chev">&minus;</i>
    </div>
    <div class="a" id="ans-1">
+     <div class="q" role="button" tabindex="0" aria-expanded="true" aria-controls="ans-1">
      <span>Which warehouses can Northwind connect to?</span>
      <i class="chev">&minus;</i>
    </div>
    <div class="a" id="
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 10 &middot; `Edit` &middot; t+109s

```diff
-     <div class="q" aria-expanded="false" aria-controls="a2">
      <span>Do viewers count towards our seat limit?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="ans-2">
+     <div class="q" role="button" tabindex="0" aria-expanded="false" aria-controls="ans-2">
      <span>Do viewers count towards our seat limit?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 11 &middot; `Edit` &middot; t+110s

```diff
-     <div class="q" aria-expanded="false" aria-controls="a3">
      <span>How is query usage measured?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="ans-3">
+     <div class="q" role="button" tabindex="0" aria-expanded="false" aria-controls="ans-3">
      <span>How is query usage measured?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="ans-3">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 12 &middot; `Edit` &middot; t+112s

```diff
-     <div class="q" aria-expanded="false" aria-controls="a4">
      <span>Can we self-host?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="ans-4">
+     <div class="q" role="button" tabindex="0" aria-expanded="false" aria-controls="ans-4">
      <span>Can we self-host?</span>
      <i class="chev">+</i>
    </div>
    <div class="a hidden" id="ans-4">
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now I'll add a small script so the accordion buttons are actually operable (they had `role`/`tabindex`/`aria-expanded` implying interactivity, but zero click or keyboard handling existed anywhere in the page — not even a stray `onclick`). Without this, the `role="button"` I just added would be a button that does nothing for mouse and keyboard users alike, which is worse than leaving it unmarked.

### Step 13 &middot; `Read` &middot; t+117s

Reads `D:\Micro1 hackathon\results\final\11-support-faq\output.html`

**Tool responded:**

```
95	      and we host only the metadata service.</p>
96	    </div>
97	  </div>
98	
99	  <div class="foot">
100	    <p>Still stuck? Support replies within one business day.</p>
101	    <button>Contact support</button>
102	  </div>
103	</main>
104	</body>
105	</html>
106
```

### Step 14 &middot; `Edit` &middot; t+121s

```diff
- </main>
</body>
</html>
+ </main>
<script>
  document.querySelectorAll('.q[role="button"]').forEach(function (q) {
    function toggle() {
      var expanded = q.getAttribute('aria-expanded') === 'true';
      var panel = document.getElementById(
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> Now let's verify the fix.

### Step 15 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+123s

**Tool responded:**

```
VERIFICATION #1

Violations: 12 -> 0 (12 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (95 of 95)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.13% pixels changed, height +0.0%
  [PASS] made_progress: 12 of 12 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates pass, 12/12 violations resolved. Now let's get a review from the fix-reviewer subagent.

### Step 16 &middot; `Task (fix-reviewer subagent)` &middot; t+138s

Review the accessibility remediation applied to D:\Micro1 hackathon\results\final\11-support-faq\output.html (a help centre FAQ page with a search bar and an accordion of questions).

Context on what was changed and why, so you can judge whether the fixes are semantically sound (not just axe-clean):

1. aria-allowed-attr / aria-valid-attr-value: Four `<div class="q">` elements had `aria-expanded` and `aria-controls="a1..a4"` but no role, and the `aria-controls` values (a1-a4) didn't match any element id on the page (the actual answer panels are `id="ans-1"` through `id="ans-4"`). Fix applied:

**Tool responded:**

```
Async agent launched successfully. (This tool result is internal metadata — never quote or paste any part of it, including the agentId below, into a user-facing reply.)
agentId: a84d00937dd5f0f11 (internal ID - do not mention to user. Use SendMessage with to: 'a84d00937dd5f0f11', summary: '<5-10 word recap>' to continue this agent.)
The agent is working in the background. You will be notified automatically when it completes. You know nothing about its results until that notification arrives — do not report, assume, or predict them; continue other work or respond to the user in the meantime.
Do not duplicate this agent's work — avoid working with the same files or topics it is using.
output_file: C:\Users\shoai\AppData\Local\Temp\claude\D--Micro1-hackathon-results-final-11-support-faq\28832ae2-43e1-4267-a62d-176d447ec313\tasks\a84d00937dd5f0f11.output
Do NOT Read or tail this file via the shell tool — it is the full subagent JSONL transcript and reading it will overflow your context. If the user asks for progress, say the agent is still running; you'll get a completion notification.
```

### Step 17 &middot; `Read` &middot; t+140s

Reads `D:\Micro1 hackathon\results\final\11-support-faq\output.html`

**Tool responded:**

```
1	<!doctype html>
2	<html lang="en">
3	<head>
4	<meta charset="utf-8">
5	<meta name="viewport" content="width=device-width, initial-scale=1">
6	<title>Help centre - Northwind Support</title>
7	<style>
8	  *{box-sizing:border-box} body{margin:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:#1b1f24;backgroun
... [3676 more characters]
```

> The review is running in the background. I'll wait for it to complete before proceeding to record fixes and finalize the summary.

### Step 18 &middot; `recall_fixes (cross-case memory)` &middot; t+141s

```json
{
  "rules": "aria-allowed-attr, aria-valid-attr-value, button-name"
}
```

**Tool responded:**

```
Nothing recorded yet for those rules. You are the first page to hit them; record what works.
```

> I'll hold off recording fixes until the reviewer's findings come back, in case they change anything. Waiting for the review to complete.

## Session result

- Turns: 18
- Cost: $0.3456
- Reported an error: False

> Reviewed `D:\Micro1 hackathon\results\final\11-support-faq\output.html`.
> 
> **Verdict: Mostly sound, one real semantic gap remains.**
> 
> 1. **role/tabindex/aria-controls fix — correct.** All four `.q` divs (lines 61, 71, 80, 89) now have `role="button" tabindex="0"` and `aria-controls` correctly repointed to the matching `id="ans-1..4"` panels. `aria-expanded`+`role="button"` is a valid, well-established disclosure-button pattern — not a spec violation.
> 
> 2. **Script (lines 104-122) — correct logic, appropriate scope.** Toggle reads old state before flipping `aria-expanded`, hides/shows the panel based on the *old* state, and flips the chev glyph consistently. Initial markup state (item 1 expanded/`−`, items 2-4 collapsed/`+`/`.hidden`) matches script logic. Keydown handles Enter and Space with `preventDefault()` to stop page scroll. Since there was previously no script at all, adding one was necessary, not overreach — without it the toggle would be permanently non-functional for everyone, not just keyboard users.
> 
> 3. **`aria-label="Search"` — pass.** Non-redundant, concise, doesn't restate the input's placeholder verbatim.
> 
> 4. **Contrast fixes — all pass, computed:**
>    - `.hero p` #595959/#f4f7fa, 15px: ~6.5:1 ✓
>    - `.cat span` #717171/#fff, 12px: ~4.9:1 ✓ (passes but tight — flag for future headroom)
>    - `.foot p` #717171/#fff, 14px: ~4.9:1 ✓
>    - `.a a` #1f5fb0/#fff, 14px: ~6.
> ... [710 more characters]

> The reviewer flagged one genuine issue: the `+`/`−` glyph in `.chev` is plain text inside the `role="button"` div, so it gets included in the accessible name/read out by screen readers alongside the question text — redundant since `aria-expanded` already conveys state. This is the same pattern the skill guide recommends for icon-in-control cases. Let me fix it.

### Step 19 &middot; `Read` &middot; t+210s

Reads `D:\Micro1 hackathon\results\final\11-support-faq\output.html`

**Tool responded:**

```
60	  <div class="acc">
61	    <div class="q" role="button" tabindex="0" aria-expanded="true" aria-controls="ans-1">
62	      <span>Which warehouses can Northwind connect to?</span>
63	      <i class="chev">&minus;</i>
64	    </div>
65	    <div class="a" id="ans-1">
66	      <p>Postgres, MySQL, Snowflake, BigQuery, Reds
... [1458 more characters]
```

### Step 20 &middot; `Edit` &middot; t+213s

```diff
-       <span>Which warehouses can Northwind connect to?</span>
      <i class="chev">&minus;</i>
+       <span>Which warehouses can Northwind connect to?</span>
      <i class="chev" aria-hidden="true">&minus;</i>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 21 &middot; `Edit` &middot; t+214s

```diff
-       <span>Do viewers count towards our seat limit?</span>
      <i class="chev">+</i>
+       <span>Do viewers count towards our seat limit?</span>
      <i class="chev" aria-hidden="true">+</i>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 22 &middot; `Edit` &middot; t+215s

```diff
-       <span>How is query usage measured?</span>
      <i class="chev">+</i>
+       <span>How is query usage measured?</span>
      <i class="chev" aria-hidden="true">+</i>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

### Step 23 &middot; `Edit` &middot; t+215s

```diff
-       <span>Can we self-host?</span>
      <i class="chev">+</i>
+       <span>Can we self-host?</span>
      <i class="chev" aria-hidden="true">+</i>
```

**Tool responded:**

```
The file D:\Micro1 hackathon\results\final\11-support-faq\output.html has been updated successfully. (file state is current in your context — no need to Read it back)
```

> The script's `chev.textContent = ...` assignment still works fine since it just sets the text node inside the now-`aria-hidden` element — no functional change, only its AT visibility. Let's re-verify.

### Step 24 &middot; `verify_fix (rescan + screenshot diff + harm gates)` &middot; t+218s

**Tool responded:**

```
VERIFICATION #2

Violations: 12 -> 0 (12 resolved, 100%)

Harm gates:
  [PASS] content_preserved: 100.0% of visible words retained (95 of 95)
  [PASS] affordances_preserved: every link target, media source, form field and control label survived
  [PASS] no_new_violations: no new rules failing
  [PASS] visually_faithful: 0.13% pixels changed, height +0.0%
  [PASS] made_progress: 12 of 12 violation nodes resolved

Clean: no violations left and no harm done.
```

> All gates pass after the reviewer's fix. Now recording the techniques used.

### Step 25 &middot; `record_fix (cross-case memory)` &middot; t+224s

```json
{
  "rule": "aria-allowed-attr",
  "technique": "A plain &lt;div&gt; carrying aria-expanded (disclosure toggle) fails aria-allowed-attr because generic/no-role elements don't support that state. Fix: add role=\"button\" tabindex=\"0\" to the div \u2014 aria-expanded is an explicitly supported state for role=button, so this alone resolves the rule. Do not r",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for aria-allowed-attr
```

### Step 26 &middot; `record_fix (cross-case memory)` &middot; t+226s

```json
{
  "rule": "aria-valid-attr-value",
  "technique": "aria-controls=\"a1\" pointed at an id that didn't exist anywhere on the page (real panel id was \"ans-1\"). Fix: correct the aria-controls value to the actual matching id rather than adding a matching id elsewhere \u2014 cheaper and matches existing naming convention (ans-1..ans-4).",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for aria-valid-attr-value
```

### Step 27 &middot; `record_fix (cross-case memory)` &middot; t+229s

```json
{
  "rule": "button-name",
  "technique": "Icon-only button (magnifying-glass SVG, already aria-hidden) had no accessible name. Fix: aria-label=\"Search\" on the &lt;button&gt;, plus focusable=\"false\" on the inner &lt;svg&gt; as a belt-and-suspenders (aria-hidden alone already keeps it out of the AT tree, but focusable=\"false\" stops old IE/leg",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for button-name
```

### Step 28 &middot; `record_fix (cross-case memory)` &middot; t+232s

```json
{
  "rule": "color-contrast",
  "technique": "Extended the earlier-page anchors to a page with a near-white tinted background (#f4f7fa, not pure white). #a9a9a9 on #f4f7fa computes to only ~4.54:1 with #717171 (too close to the line to trust rounding) so used #595959 (7.0:1 anchor) instead for that one rule; #717171 (4.87:1) was safe on true #f",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for color-contrast
```

### Step 29 &middot; `record_fix (cross-case memory)` &middot; t+234s

```json
{
  "rule": "aria-allowed-attr",
  "technique": "After adding role=\"button\" to a disclosure div, a plain-text +/\u2212 glyph inside it (e.g. &lt;i class=\"chev\"&gt;+&lt;/i&gt;) gets pulled into the button's accessible name via the accname algorithm, so screen readers announce \"plus\"/\"minus\" redundantly alongside aria-expanded. Not an axe violation but a",
  "worked": true
}
```

**Tool responded:**

```
recorded working technique for aria-allowed-attr
```

> ## Summary for the page owner
> 
> All 12 reported violations are resolved (verified twice, harm gates clean both times — content, affordances, visuals all preserved).
> 
> **Accordion triggers (`aria-allowed-attr`, `aria-valid-attr-value` — 4 elements each region):**
> The four FAQ question `<div class="q">` elements carried `aria-expanded` and `aria-controls` but had no ARIA role, so `aria-expanded` wasn't a legal attribute on them, and `aria-controls` pointed at ids (`a1`–`a4`) that didn't exist anywhere (the real panels are `id="ans-1"`–`ans-4"`). Fixed by adding `role="button" tabindex="0"` and correcting `aria-controls` to the real ids.
> 
> This exposed a bigger problem I fixed proactively: **there was no JavaScript anywhere on the page**, so the accordion was inert for every user, not just assistive-tech users — clicking or pressing Enter on a question did nothing. I added a small script (end of body) that toggles `aria-expanded`, shows/hides the matching panel, and swaps the `+`/`−` glyph, wired to both `click` and `keydown` (Enter/Space). This was flagged by my own review pass as the sensible interpretation rather than scope creep, since leaving `role="button"` in place without working behavior would have been worse than the original markup.
> 
> The reviewer also caught something axe doesn't check: the `+`/`−` glyph (`<i class="chev">`) was plain visible text inside the button, so scr
> ... [1284 more characters]

## Session result

- Turns: 12
- Cost: $0.5452
- Reported an error: False

## Independently measured outcome

- Violations: **12 -> 0** (100% resolved)
- Weighted severity: 96 -> 0
- Visual drift: 0.13% of pixels, height +0.0%
- Words retained: 100.0%
- New rules introduced: none

| Gate | Result | Detail |
|---|---|---|
| content_preserved | PASS | 100.0% of visible words retained (95 of 95) |
| affordances_preserved | PASS | every link target, media source, form field and control label survived |
| no_new_violations | PASS | no new rules failing |
| visually_faithful | PASS | 0.13% pixels changed, height +0.0% |
| made_progress | PASS | 12 of 12 violation nodes resolved |

**Primary metric (usable fix rate): 100%** (shippable)

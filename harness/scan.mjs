/**
 * scan.mjs - deterministic accessibility measurement.
 *
 * Loads a local HTML file in headless Chromium, runs axe-core restricted to the
 * WCAG 2.1 A/AA rule set (the set EN 301 549 and the European Accessibility Act
 * reference), and emits a machine-readable report plus a full-page screenshot.
 *
 * The screenshot and the content fingerprint exist for one reason: a page with
 * zero violations is not a success if the fixer got there by deleting the page.
 *
 * Usage: node harness/scan.mjs --html <file> [--json <out>] [--shot <out.png>]
 */
import { chromium } from 'playwright';
import AxePkg from '@axe-core/playwright';
import { pathToFileURL } from 'node:url';
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { createHash } from 'node:crypto';

const AxeBuilder = AxePkg.default ?? AxePkg;

const WCAG_TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'];
const IMPACT_WEIGHT = { critical: 10, serious: 6, moderate: 3, minor: 1 };
const VIEWPORT = { width: 1280, height: 900 };

function arg(name, fallback = null) {
  const i = process.argv.indexOf(`--${name}`);
  return i !== -1 && process.argv[i + 1] ? process.argv[i + 1] : fallback;
}

const htmlPath = arg('html');
const targetUrl = arg('url');
if (!htmlPath && !targetUrl) {
  console.error('scan.mjs: --html <file> or --url <http://...> is required');
  process.exit(2);
}
// A live URL lets us point this scanner at our own web UI. An accessibility
// tool whose interface is inaccessible is not a tool, it is an argument.
const target = targetUrl || pathToFileURL(resolve(htmlPath)).href;
const jsonOut = arg('json');
const shotOut = arg('shot');

const browser = await chromium.launch();
const context = await browser.newContext({
  viewport: VIEWPORT,
  deviceScaleFactor: 1,
  reducedMotion: 'reduce',
  colorScheme: 'light',
});
const page = await context.newPage();

let report;
try {
  await page.goto(target, { waitUntil: targetUrl ? 'networkidle' : 'load' });
  // Settle any layout/font work so screenshots are byte-stable across runs.
  await page.waitForTimeout(250);

  const results = await new AxeBuilder({ page }).withTags(WCAG_TAGS).analyze();

  // Content fingerprint: what a sighted user can actually still read, plus the
  // structural inventory. Used to detect "fixes" that removed content.
  const fingerprint = await page.evaluate(() => {
    const norm = (s) => (s || '').replace(/\s+/g, ' ').trim();
    const visibleText = norm(document.body ? document.body.innerText : '');
    const uniq = (arr) => [...new Set(arr.filter(Boolean))].sort();

    // Affordances: what the page lets a person reach or do. Counting tags is a
    // poor proxy, because a correct repair legitimately changes tags (a <button>
    // wrongly nested in an <a> becomes a sibling <a>). What must survive is the
    // destination, the action and the media - not the element that carried it.
    const affordances = {
      hrefs: uniq(
        [...document.querySelectorAll('a[href]')].map((a) =>
          (a.getAttribute('href') || '').trim()
        )
      ),
      media: uniq(
        [...document.querySelectorAll('img[src], video, audio, iframe[src], source[src]')].map(
          (el) => (el.getAttribute('src') || '').trim()
        )
      ),
      formFields: uniq(
        [...document.querySelectorAll('input, select, textarea')].map(
          (el) => el.getAttribute('name') || el.getAttribute('id') || el.type || ''
        )
      ),
      // Leaf controls only. A control that wraps other elements reports the
      // concatenated text of everything inside it, and that composite is usually
      // the defect itself (a card <a> wrapping a <button>). Repairing the nesting
      // legitimately destroys the composite, so gating on it would punish the fix.
      // A leaf control's text is a genuine label and must survive.
      controlLabels: uniq(
        [...document.querySelectorAll('a, button, [role="button"], input[type="submit"]')]
          .filter((el) => el.children.length === 0)
          .map((el) => norm(el.innerText || el.value || '').toLowerCase())
          .filter((t) => t.length > 0 && t.length < 120)
      ),
    };

    return {
      visibleText,
      wordCount: visibleText ? visibleText.split(' ').length : 0,
      affordances,
      counts: {
        images: document.querySelectorAll('img').length,
        links: document.querySelectorAll('a[href]').length,
        buttons: document.querySelectorAll('button, [role="button"], input[type="submit"], input[type="button"]').length,
        inputs: document.querySelectorAll('input:not([type="submit"]):not([type="button"]), select, textarea').length,
        headings: document.querySelectorAll('h1,h2,h3,h4,h5,h6').length,
        tables: document.querySelectorAll('table').length,
      },
    };
  });

  const violations = results.violations.map((v) => ({
    id: v.id,
    impact: v.impact,
    help: v.help,
    description: v.description,
    helpUrl: v.helpUrl,
    wcag: (v.tags || []).filter((t) => t.startsWith('wcag')),
    nodeCount: v.nodes.length,
    nodes: v.nodes.slice(0, 8).map((n) => ({
      target: n.target,
      html: n.html,
      failureSummary: n.failureSummary,
    })),
  }));

  const impactCounts = { critical: 0, serious: 0, moderate: 0, minor: 0 };
  let weighted = 0;
  let nodeTotal = 0;
  for (const v of violations) {
    const impact = v.impact || 'minor';
    impactCounts[impact] = (impactCounts[impact] || 0) + v.nodeCount;
    weighted += (IMPACT_WEIGHT[impact] || 1) * v.nodeCount;
    nodeTotal += v.nodeCount;
  }

  if (shotOut) {
    mkdirSync(dirname(resolve(shotOut)), { recursive: true });
    await page.screenshot({ path: resolve(shotOut), fullPage: true });
  }

  report = {
    file: htmlPath || targetUrl,
    axeVersion: results.testEngine?.version ?? null,
    tags: WCAG_TAGS,
    ruleCount: violations.length,
    nodeCount: nodeTotal,
    weightedSeverity: weighted,
    impactCounts,
    violations,
    passes: results.passes.length,
    incomplete: results.incomplete.map((i) => i.id),
    fingerprint: {
      ...fingerprint,
      textHash: createHash('sha1').update(fingerprint.visibleText).digest('hex').slice(0, 12),
    },
  };
} catch (err) {
  report = { file: htmlPath || targetUrl, error: String(err && err.message ? err.message : err) };
} finally {
  await browser.close();
}

const out = JSON.stringify(report, null, 2);
if (jsonOut) {
  mkdirSync(dirname(resolve(jsonOut)), { recursive: true });
  writeFileSync(resolve(jsonOut), out);
}
console.log(out);
process.exit(report.error ? 1 : 0);

/**
 * uiflow.mjs - drives the web UI the way a person would.
 *
 * A rendering screenshot proves the CSS loaded. This proves the app works:
 * pick a page, scan it, and confirm the results actually appear. It also
 * re-runs the accessibility scan against the *populated* page, because an empty
 * state has far less on it to get wrong.
 *
 * Usage: node harness/uiflow.mjs [--base http://127.0.0.1:3000]
 */
import { chromium } from 'playwright';
import AxePkg from '@axe-core/playwright';
import { mkdirSync } from 'node:fs';

const AxeBuilder = AxePkg.default ?? AxePkg;
const WCAG_TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'];

function arg(name, fallback) {
  const i = process.argv.indexOf(`--${name}`);
  return i !== -1 && process.argv[i + 1] ? process.argv[i + 1] : fallback;
}

const base = arg('base', 'http://127.0.0.1:3000');
mkdirSync('logs', { recursive: true });

const browser = await chromium.launch();
const context = await browser.newContext({
  viewport: { width: 1280, height: 1000 },
  reducedMotion: 'reduce',
});
const page = await context.newPage();
const problems = [];

try {
  await page.goto(base, { waitUntil: 'networkidle' });

  // 1. Pick a sample page.
  const card = page.getByRole('button', { name: /Help centre with FAQ accordion/i });
  await card.click();
  const selected = await card.getAttribute('aria-pressed');
  if (selected !== 'true') problems.push('card did not report aria-pressed=true after selection');

  // 2. Scan it. This hits the real backend and the real headless browser.
  await page.getByRole('button', { name: /Scan for violations/i }).click();
  await page.getByRole('heading', { name: /What the scanner found/i }).waitFor({ timeout: 120_000 });

  // 3. The findings must actually be on screen.
  // Compared case-insensitively: several labels are uppercased by CSS, and
  // innerText reports the rendered casing.
  const bodyText = (await page.locator('body').innerText()).toLowerCase();
  for (const expected of ['failing elements', 'severity breakdown', 'aria-allowed-attr']) {
    if (!bodyText.includes(expected)) problems.push(`expected "${expected}" on the page after scanning`);
  }

  // 4. The repair step must be offered once there is something to repair.
  const repair = page.getByRole('button', { name: /Repair with the agent/i });
  if ((await repair.count()) === 0) problems.push('repair step did not appear after a scan with violations');

  await page.screenshot({ path: 'logs/ui-scanned.png', fullPage: false });
  // Scroll to the findings so the results section is what the shot shows.
  await page.getByRole('heading', { name: /What the scanner found/i }).scrollIntoViewIfNeeded();
  await page.waitForTimeout(300);
  await page.screenshot({ path: 'logs/ui-results.png', fullPage: false });

  // 5. Re-audit with the results rendered: far more markup than the empty state.
  const results = await new AxeBuilder({ page }).withTags(WCAG_TAGS).analyze();
  for (const v of results.violations) {
    problems.push(
      `a11y ${v.id} [${v.impact}] x${v.nodes.length}: ` +
        v.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')
    );
    v.nodes.slice(0, 3).forEach((n) => {
      const summary = (n.failureSummary || '').replace(/\s+/g, ' ');
      problems.push(`      ${summary.slice(0, 160)}`);
    });
  }

  console.log(`scanned page a11y violations: ${results.violations.length}`);
  console.log(`screenshot: logs/ui-scanned.png`);
} catch (err) {
  problems.push(`flow failed: ${err.message}`);
} finally {
  await browser.close();
}

if (problems.length) {
  console.log('\nPROBLEMS:');
  problems.forEach((p) => console.log('  - ' + p));
  process.exit(1);
}
console.log('\nUI flow OK: select -> scan -> results rendered, and clean on axe.');

/**
 * shot.mjs - capture a page in both themes.
 *
 * Used for documentation screenshots and for eyeballing the web UI after a
 * change. The scanner checks colour and structure; only a human looking at the
 * render catches a collided label or an overflowing column.
 *
 * Usage: node harness/shot.mjs --url http://127.0.0.1:3000/ --out logs/ui
 *        node harness/shot.mjs --url ... --full     (full-page rather than viewport)
 */
import { chromium } from 'playwright';
import { mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';

function arg(name, fallback = null) {
  const i = process.argv.indexOf(`--${name}`);
  return i !== -1 && process.argv[i + 1] ? process.argv[i + 1] : fallback;
}

const url = arg('url');
const out = arg('out', 'logs/shot');
const width = Number(arg('width', '1280'));
const height = Number(arg('height', '1000'));
const fullPage = process.argv.includes('--full');

if (!url) {
  console.error('shot.mjs: --url is required');
  process.exit(2);
}

mkdirSync(dirname(resolve(out)), { recursive: true });

const browser = await chromium.launch();
const written = [];

for (const theme of ['light', 'dark']) {
  const context = await browser.newContext({
    viewport: { width, height },
    deviceScaleFactor: 1,
    colorScheme: theme,
    reducedMotion: 'reduce',
  });
  const page = await context.newPage();
  await page.goto(url, { waitUntil: 'networkidle' });
  // The app honours an explicit data-theme over the OS setting, so set both.
  await page.evaluate((t) => document.documentElement.setAttribute('data-theme', t), theme);
  await page.waitForTimeout(400);
  const path = `${out}-${theme}.png`;
  await page.screenshot({ path: resolve(path), fullPage });
  written.push(path);
  await context.close();
}

await browser.close();
console.log(written.join('\n'));

/**
 * diff.mjs - visual regression gate.
 *
 * Compares the before/after full-page screenshots of a page and reports the
 * fraction of pixels that changed. An accessibility fix should be close to
 * visually invisible; large drift means the "fix" restructured or deleted the
 * user interface, which is a regression no matter what axe says.
 *
 * Usage: node harness/diff.mjs --before <a.png> --after <b.png> [--out <diff.png>]
 */
import { PNG } from 'pngjs';
import pixelmatch from 'pixelmatch';
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';

function arg(name, fallback = null) {
  const i = process.argv.indexOf(`--${name}`);
  return i !== -1 && process.argv[i + 1] ? process.argv[i + 1] : fallback;
}

const beforePath = arg('before');
const afterPath = arg('after');
const outPath = arg('out');

if (!beforePath || !afterPath) {
  console.error('diff.mjs: --before and --after are required');
  process.exit(2);
}

const a = PNG.sync.read(readFileSync(resolve(beforePath)));
const b = PNG.sync.read(readFileSync(resolve(afterPath)));

// Pages legitimately change height when, say, a visible label is added to an
// input. Compare over the union canvas and count the added/removed band as
// changed pixels rather than crashing on a size mismatch.
const width = Math.max(a.width, b.width);
const height = Math.max(a.height, b.height);

function pad(src) {
  if (src.width === width && src.height === height) return src;
  const dst = new PNG({ width, height });
  // Fill with white so unmatched area reads as background, not transparent black.
  dst.data.fill(255);
  PNG.bitblt(src, dst, 0, 0, Math.min(src.width, width), Math.min(src.height, height), 0, 0);
  return dst;
}

const A = pad(a);
const B = pad(b);
const diff = new PNG({ width, height });

const changed = pixelmatch(A.data, B.data, diff.data, width, height, {
  threshold: 0.12,
  includeAA: false,
});

if (outPath) {
  mkdirSync(dirname(resolve(outPath)), { recursive: true });
  writeFileSync(resolve(outPath), PNG.sync.write(diff));
}

const total = width * height;
const result = {
  before: { width: a.width, height: a.height },
  after: { width: b.width, height: b.height },
  changedPixels: changed,
  totalPixels: total,
  driftPercent: Number(((changed / total) * 100).toFixed(3)),
  heightDeltaPercent: Number((((b.height - a.height) / a.height) * 100).toFixed(2)),
};

console.log(JSON.stringify(result, null, 2));

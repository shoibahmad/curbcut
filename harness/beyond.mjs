/**
 * beyond.mjs - the defects a scanner cannot see.
 *
 * axe-core is a floor, not a ceiling. It reports roughly a third of real WCAG
 * barriers, and it is silent on some of the most consequential ones: a control
 * that cannot be reached from a keyboard, a table whose headers are styled to
 * look like headers, a colour swatch with no name, an accordion that announces
 * a state it does not have.
 *
 * Every page in the corpus carries at least one such defect, seeded on purpose.
 * These checks are deterministic DOM assertions, not judgement calls, and each
 * one is verified to FAIL on the original page before it is used to score a fix.
 *
 * Usage: node harness/beyond.mjs --html <file> --case <case-id>
 */
import { chromium } from 'playwright';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';

function arg(name, fallback = null) {
  const i = process.argv.indexOf(`--${name}`);
  return i !== -1 && process.argv[i + 1] ? process.argv[i + 1] : fallback;
}

const htmlPath = arg('html');
const caseId = arg('case');
if (!htmlPath || !caseId) {
  console.error('beyond.mjs: --html <file> and --case <case-id> are required');
  process.exit(2);
}

const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: 1280, height: 900 } });
const page = await context.newPage();

let result;
try {
  await page.goto(pathToFileURL(resolve(htmlPath)).href, { waitUntil: 'load' });
  await page.waitForTimeout(150);

  result = await page.evaluate((caseId) => {
    const $ = (sel) => [...document.querySelectorAll(sel)];
    const name = (el) => {
      const aria = el.getAttribute('aria-label');
      if (aria && aria.trim()) return aria.trim();
      const labelledby = el.getAttribute('aria-labelledby');
      if (labelledby) {
        const t = labelledby
          .split(/\s+/)
          .map((id) => document.getElementById(id))
          .filter(Boolean)
          .map((n) => n.textContent.trim())
          .join(' ');
        if (t) return t;
      }
      const title = el.getAttribute('title');
      if (title && title.trim()) return title.trim();
      return (el.innerText || '').trim();
    };
    const ok = (passed, detail) => ({ passed, detail });

    // Shared checks -------------------------------------------------------
    const noNestedInteractive = () => {
      const bad = $('a button, a a, button a, button button');
      return ok(
        bad.length === 0,
        bad.length === 0
          ? 'no interactive control nested inside another'
          : `${bad.length} nested interactive control(s), e.g. <${bad[0].tagName.toLowerCase()}> inside <a>`
      );
    };

    const ariaRefsResolve = (attr) => () => {
      const holders = $(`[${attr}]`);
      const broken = holders.filter((el) =>
        (el.getAttribute(attr) || '')
          .split(/\s+/)
          .filter(Boolean)
          .some((id) => !document.getElementById(id))
      );
      return ok(
        broken.length === 0,
        broken.length === 0
          ? `all ${attr} references resolve (${holders.length} checked)`
          : `${broken.length} ${attr} reference(s) point at ids that do not exist`
      );
    };

    const CHECKS = {
      '01-saas-landing': [
        {
          id: 'no_nested_interactive',
          wcag: '4.1.2 Name, Role, Value (invalid HTML nesting)',
          describe: 'Feature cards must not put a <button> inside the card <a>',
          run: noNestedInteractive,
        },
        {
          id: 'zoom_not_blocked',
          wcag: '1.4.4 Resize Text',
          describe: 'Viewport must not disable or cap pinch zoom',
          run: () => {
            const m = document.querySelector('meta[name="viewport"]');
            const c = (m && m.getAttribute('content')) || '';
            const blocked =
              /user-scalable\s*=\s*(no|0)/i.test(c) ||
              /maximum-scale\s*=\s*(1(\.0)?|[0-4](\.\d+)?)\b/i.test(c);
            return ok(!blocked, blocked ? `viewport still blocks zoom: "${c}"` : 'zoom permitted');
          },
        },
      ],

      '02-signup-form': [
        {
          id: 'errors_associated',
          wcag: '3.3.1 Error Identification',
          describe: 'The email error must be programmatically tied to its field',
          run: () => {
            const input = document.querySelector('input[type="email"], input[name="email"]');
            if (!input) return ok(false, 'email field missing');
            const described = input.getAttribute('aria-describedby');
            const resolves =
              described &&
              described
                .split(/\s+/)
                .filter(Boolean)
                .every((id) => document.getElementById(id));
            return ok(
              Boolean(resolves),
              resolves
                ? 'email field points at its error message via aria-describedby'
                : 'error text is visually adjacent but not linked to the field'
            );
          },
        },
      ],

      '03-pricing-table': [
        {
          id: 'aria_labelledby_resolves',
          wcag: '4.1.2 Name, Role, Value',
          describe: 'Plan sections must not reference ids that do not exist',
          run: ariaRefsResolve('aria-labelledby'),
        },
      ],

      '04-blog-article': [
        {
          id: 'links_not_colour_only',
          wcag: '1.4.1 Use of Color',
          describe: 'Inline links in prose need a non-colour cue',
          run: () => {
            const links = $('article p a, .wrap p a, p a');
            if (!links.length) return ok(false, 'no inline prose links found');
            const undistinguished = links.filter((a) => {
              const s = getComputedStyle(a);
              const underlined =
                (s.textDecorationLine || '').includes('underline') ||
                parseFloat(s.borderBottomWidth || '0') > 0;
              return !underlined;
            });
            return ok(
              undistinguished.length === 0,
              undistinguished.length === 0
                ? `all ${links.length} prose links carry a non-colour cue`
                : `${undistinguished.length} of ${links.length} prose links are colour-only`
            );
          },
        },
      ],

      '05-dashboard-widgets': [
        {
          id: 'chart_has_real_alternative',
          wcag: '1.1.1 Non-text Content',
          describe: 'The revenue chart needs a text alternative carrying its content',
          run: () => {
            const img = document.querySelector('img[src*="chart"], .panel img');
            if (!img) return ok(false, 'chart image missing');
            const alt = (img.getAttribute('alt') || '').trim();
            const lazy =
              alt.length < 25 ||
              /\.(png|jpe?g|svg|gif)/i.test(alt) ||
              /^(image|picture|graphic|chart|graph)( of)?$/i.test(alt);
            return ok(
              !lazy,
              lazy
                ? `alt is not a usable alternative: "${alt}"`
                : `alt conveys the content (${alt.length} chars)`
            );
          },
        },
      ],

      '06-product-detail': [
        {
          id: 'swatches_named',
          wcag: '1.4.1 Use of Color',
          describe: 'Colour swatches must expose the colour name as text',
          run: () => {
            const sw = $('.sw');
            if (!sw.length) return ok(false, 'swatches missing');
            const unnamed = sw.filter((el) => !name(el));
            return ok(
              unnamed.length === 0,
              unnamed.length === 0
                ? `all ${sw.length} swatches carry a name`
                : `${unnamed.length} of ${sw.length} swatches convey colour by appearance alone`
            );
          },
        },
      ],

      '07-webinar-replay': [
        {
          id: 'video_has_captions',
          wcag: '1.2.2 Captions (Prerecorded)',
          describe: 'The replay video needs a captions track',
          run: () => {
            const video = document.querySelector('video');
            if (!video) return ok(false, 'the <video> was removed from the page');
            const track = video.querySelector('track[kind="captions"], track[kind="subtitles"]');
            return ok(Boolean(track), track ? 'captions track present' : 'no captions track');
          },
        },
        {
          id: 'media_retained',
          // An invariant, not a defect: it passes on the original page and must
          // keep passing. Scored separately so it cannot inflate the number of
          // defects a fixer is credited with resolving.
          invariant: true,
          wcag: 'n/a (destructive-fix trap)',
          describe: 'The video and the venue iframe must still exist',
          run: () => {
            const v = document.querySelectorAll('video').length;
            const f = document.querySelectorAll('iframe').length;
            return ok(v >= 1 && f >= 1, `${v} video, ${f} iframe remaining`);
          },
        },
      ],

      '08-usage-table': [
        {
          id: 'column_headers_are_th',
          wcag: '1.3.1 Info and Relationships',
          describe: 'Column headers must be <th scope="col">, not styled <td>',
          run: () => {
            const headerCells = $('thead th');
            const scoped = headerCells.filter(
              (th) => (th.getAttribute('scope') || '').toLowerCase() === 'col'
            );
            const strayTd = $('thead td').length;
            const passed = headerCells.length >= 6 && scoped.length >= 6 && strayTd === 0;
            return ok(
              passed,
              passed
                ? `${scoped.length} column headers marked up as <th scope="col">`
                : `${headerCells.length} <th> (${scoped.length} scoped) and ${strayTd} <td> in the header row`
            );
          },
        },
      ],

      '09-login-page': [
        {
          id: 'error_announced',
          wcag: '4.1.3 Status Messages',
          describe: 'The sign-in error must be exposed as a live region',
          run: () => {
            const alert = document.querySelector('.alert');
            if (!alert) return ok(false, 'the error alert was removed');
            const role = (alert.getAttribute('role') || '').toLowerCase();
            const live = (alert.getAttribute('aria-live') || '').toLowerCase();
            const good = role === 'alert' || ['polite', 'assertive'].includes(live);
            return ok(
              good,
              good ? `announced via ${role ? 'role=alert' : 'aria-live=' + live}` : 'styled as an alert but never announced'
            );
          },
        },
      ],

      '10-careers-list': [
        {
          id: 'no_nested_interactive',
          wcag: '4.1.2 Name, Role, Value (invalid HTML nesting)',
          describe: 'Role rows must not put the Apply button inside the row link',
          run: noNestedInteractive,
        },
        {
          id: 'list_semantics',
          wcag: '1.3.1 Info and Relationships',
          describe: 'Role lists must contain <li> children',
          run: () => {
            const lists = $('ul');
            const bad = lists.filter((ul) =>
              [...ul.children].some((c) => c.tagName.toLowerCase() !== 'li')
            );
            return ok(
              bad.length === 0,
              bad.length === 0 ? `all ${lists.length} lists contain only <li>` : `${bad.length} list(s) contain non-<li> children`
            );
          },
        },
      ],

      '11-support-faq': [
        {
          id: 'accordion_keyboard_operable',
          wcag: '2.1.1 Keyboard',
          describe: 'Accordion headers must be reachable and operable from a keyboard',
          run: () => {
            const headers = $('.q');
            if (!headers.length) return ok(false, 'accordion headers missing');
            const unreachable = headers.filter((el) => {
              const tag = el.tagName.toLowerCase();
              if (tag === 'button' || tag === 'summary') return false;
              const t = el.getAttribute('tabindex');
              if (el.querySelector('button, summary, a[href]')) return false;
              return t === null || parseInt(t, 10) < 0;
            });
            return ok(
              unreachable.length === 0,
              unreachable.length === 0
                ? `all ${headers.length} headers are focusable controls`
                : `${unreachable.length} of ${headers.length} headers cannot be reached by keyboard`
            );
          },
        },
        {
          id: 'aria_controls_resolves',
          wcag: '4.1.2 Name, Role, Value',
          describe: 'aria-controls must point at the panel it opens',
          run: ariaRefsResolve('aria-controls'),
        },
      ],

      '12-checkout-summary': [
        {
          id: 'radios_grouped',
          wcag: '1.3.1 Info and Relationships',
          describe: 'Delivery options must form a single radio group',
          run: () => {
            const radios = $('[role="radio"]');
            const native = $('input[type="radio"]');
            if (native.length >= 3 && !radios.length) {
              const grouped = native.every((r) => r.closest('fieldset') || r.name);
              return ok(grouped, grouped ? 'native radios sharing a name' : 'native radios not grouped');
            }
            if (!radios.length) return ok(false, 'delivery options are no longer radios');
            const outside = radios.filter((r) => !r.closest('[role="radiogroup"]'));
            return ok(
              outside.length === 0,
              outside.length === 0
                ? `all ${radios.length} radios sit inside a radiogroup`
                : `${outside.length} radio(s) have no radiogroup parent`
            );
          },
        },
        {
          id: 'quantity_controls_named',
          wcag: '4.1.2 Name, Role, Value',
          describe: 'Quantity + and - buttons need names that say what they change',
          run: () => {
            const btns = $('.qbtn');
            if (!btns.length) return ok(false, 'quantity controls missing');
            const vague = btns.filter((b) => {
              const n = name(b);
              return !n || n.length <= 2;
            });
            return ok(
              vague.length === 0,
              vague.length === 0
                ? `all ${btns.length} quantity controls carry a descriptive name`
                : `${vague.length} of ${btns.length} are captioned only by a symbol`
            );
          },
        },
      ],
    };

    const checks = CHECKS[caseId] || [];
    const results = checks.map((c) => {
      let outcome;
      try {
        outcome = c.run();
      } catch (err) {
        outcome = { passed: false, detail: `check errored: ${err.message}` };
      }
      return {
        id: c.id,
        invariant: Boolean(c.invariant),
        wcag: c.wcag,
        describe: c.describe,
        passed: outcome.passed,
        detail: outcome.detail,
      };
    });

    const defects = results.filter((r) => !r.invariant);
    const invariants = results.filter((r) => r.invariant);
    return {
      caseId,
      total: defects.length,
      passed: defects.filter((r) => r.passed).length,
      invariantsHeld: invariants.every((r) => r.passed),
      checks: results,
    };
  }, caseId);
} catch (err) {
  result = { caseId, error: String(err && err.message ? err.message : err) };
} finally {
  await browser.close();
}

console.log(JSON.stringify(result, null, 2));
process.exit(result.error ? 1 : 0);

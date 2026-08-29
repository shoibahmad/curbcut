"""Builds the thing the developer actually receives.

The fixed HTML file on its own is not a deliverable. Nobody merges a diff to
their production page because a script said the violation count went down. What
a developer needs is a review document: what changed, which success criterion
each change satisfies, proof the page still looks right, and an honest list of
what was left undone.

    python -m curbcut report final
"""

from __future__ import annotations

import difflib
import html
import json
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CASES_DIR = REPO_ROOT / "cases"
RESULTS_DIR = REPO_ROOT / "results"

WCAG_NAMES = {
    "wcag111": "1.1.1 Non-text Content",
    "wcag121": "1.2.1 Audio-only and Video-only",
    "wcag122": "1.2.2 Captions (Prerecorded)",
    "wcag131": "1.3.1 Info and Relationships",
    "wcag135": "1.3.5 Identify Input Purpose",
    "wcag141": "1.4.1 Use of Color",
    "wcag143": "1.4.3 Contrast (Minimum)",
    "wcag144": "1.4.4 Resize Text",
    "wcag1410": "1.4.10 Reflow",
    "wcag211": "2.1.1 Keyboard",
    "wcag241": "2.4.1 Bypass Blocks",
    "wcag242": "2.4.2 Page Titled",
    "wcag244": "2.4.4 Link Purpose",
    "wcag311": "3.1.1 Language of Page",
    "wcag312": "3.1.2 Language of Parts",
    "wcag332": "3.3.2 Labels or Instructions",
    "wcag412": "4.1.2 Name, Role, Value",
}

CSS = """
:root{--bg:#ffffff;--fg:#16191d;--muted:#5d666f;--line:#e3e7ea;--card:#fafbfc;
      --ok:#1f7a4d;--bad:#b3261e;--warn:#8a6100;--accent:#1a5fa8;--code:#f4f6f8}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){
  --bg:#101317;--fg:#e8ebee;--muted:#9aa4ae;--line:#272c33;--card:#161a1f;
  --ok:#5fd39b;--bad:#ff8a80;--warn:#e0b95f;--accent:#7db3ec;--code:#1a1f25}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.6 -apple-system,Segoe UI,Roboto,sans-serif}
.wrap{max-width:1000px;margin:0 auto;padding:44px 26px 90px}
h1{font-size:31px;margin:0 0 6px;letter-spacing:-0.02em}
h2{font-size:21px;margin:44px 0 12px;letter-spacing:-0.01em}
h3{font-size:16px;margin:26px 0 8px}
.sub{color:var(--muted);margin:0 0 30px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:22px 0 8px}
.kpi{border:1px solid var(--line);border-radius:11px;padding:15px;background:var(--card)}
.kpi .n{font-size:26px;font-weight:700;letter-spacing:-0.02em}
.kpi .l{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin-top:3px}
table{width:100%;border-collapse:collapse;font-size:14px;margin:14px 0}
th,td{text-align:left;padding:9px 11px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);font-weight:600}
.num{text-align:right;font-variant-numeric:tabular-nums}
.case{border:1px solid var(--line);border-radius:13px;padding:22px;margin-bottom:20px;background:var(--card)}
.case h2{margin-top:0}
.badge{display:inline-block;font-size:12px;font-weight:600;padding:3px 9px;border-radius:20px;
       border:1px solid currentColor}
.badge.ok{color:var(--ok)} .badge.bad{color:var(--bad)} .badge.warn{color:var(--warn)}
.gates{list-style:none;padding:0;margin:10px 0;font-size:13.5px}
.gates li{padding:4px 0;display:flex;gap:9px}
.gates .m{font-weight:700;min-width:44px}
.shots{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}
.shots figure{margin:0}
.shots img{width:100%;border:1px solid var(--line);border-radius:8px;display:block;background:#fff}
.shots figcaption{font-size:12px;color:var(--muted);margin-top:6px}
pre{background:var(--code);border:1px solid var(--line);border-radius:9px;padding:13px;overflow-x:auto;
    font:12.5px/1.55 ui-monospace,SFMono-Regular,Consolas,monospace;max-height:460px}
pre .add{color:var(--ok)} pre .del{color:var(--bad)} pre .hd{color:var(--muted)}
.summary{border-left:3px solid var(--accent);padding:2px 0 2px 15px;margin:14px 0;color:var(--fg)}
.summary p{margin:0 0 9px}
details{margin:12px 0} summary{cursor:pointer;font-weight:600;font-size:14px}
.foot{margin-top:56px;padding-top:18px;border-top:1px solid var(--line);color:var(--muted);font-size:13px}
code{background:var(--code);padding:1px 5px;border-radius:4px;font:12.5px ui-monospace,Consolas,monospace}
"""


def _wcag_labels(tags: list[str]) -> str:
    names = [WCAG_NAMES[t] for t in tags if t in WCAG_NAMES]
    return ", ".join(dict.fromkeys(names)) or "-"


def _diff_html(before: str, after: str) -> str:
    lines = list(
        difflib.unified_diff(
            before.splitlines(), after.splitlines(), "before", "after", n=2, lineterm=""
        )
    )
    if not lines:
        return "<p>No changes.</p>"
    out = []
    for line in lines[:400]:
        esc = html.escape(line)
        if line.startswith("+++") or line.startswith("---") or line.startswith("@@"):
            out.append(f'<span class="hd">{esc}</span>')
        elif line.startswith("+"):
            out.append(f'<span class="add">{esc}</span>')
        elif line.startswith("-"):
            out.append(f'<span class="del">{esc}</span>')
        else:
            out.append(esc)
    if len(lines) > 400:
        out.append(f'<span class="hd">... {len(lines) - 400} more diff lines</span>')
    return "<pre>" + "\n".join(out) + "</pre>"


def _rule_table(before_report: dict, after_report: dict) -> str:
    before_rules = {v["id"]: v for v in before_report.get("violations", [])}
    after_rules = {v["id"]: v for v in after_report.get("violations", [])}
    rows = []
    for rule_id in sorted(set(before_rules) | set(after_rules)):
        b = before_rules.get(rule_id)
        a = after_rules.get(rule_id)
        b_n = b["nodeCount"] if b else 0
        a_n = a["nodeCount"] if a else 0
        source = b or a
        if a_n == 0:
            status = '<span class="badge ok">resolved</span>'
        elif a_n < b_n:
            status = '<span class="badge warn">partial</span>'
        elif b_n == 0:
            status = '<span class="badge bad">introduced</span>'
        else:
            status = '<span class="badge bad">remaining</span>'
        rows.append(
            f"<tr><td><code>{html.escape(rule_id)}</code></td>"
            f"<td>{html.escape(source.get('help', ''))}</td>"
            f"<td>{html.escape(_wcag_labels(source.get('wcag', [])))}</td>"
            f'<td class="num">{b_n}</td><td class="num">{a_n}</td><td>{status}</td></tr>'
        )
    return (
        "<table><thead><tr><th>Rule</th><th>Requirement</th><th>Success criterion</th>"
        '<th class="num">Before</th><th class="num">After</th><th>Status</th></tr></thead>'
        f"<tbody>{''.join(rows)}</tbody></table>"
    )


def _summary_html(text: str) -> str:
    if not text.strip():
        return ""
    paras = [p.strip() for p in text.split("\n\n") if p.strip()]
    body = "".join(f"<p>{html.escape(p)}</p>" for p in paras[:6])
    return f'<div class="summary">{body}</div>'


def build_report(config: str) -> Path:
    run_dir = RESULTS_DIR / config
    summary_path = run_dir / "summary.json"
    if not summary_path.exists():
        raise SystemExit(f"No results for '{config}'. Run it first.")
    payload = json.loads(summary_path.read_text(encoding="utf-8"))
    agg = payload["aggregate"]
    metas = {m["case_id"]: m for m in payload["meta"]}

    first = RESULTS_DIR / config / payload["cases"][0]["case_id"] / "before.axe.json"
    axe_version = "unknown"
    if first.exists():
        axe_version = json.loads(first.read_text(encoding="utf-8")).get(
            "axeVersion", "unknown"
        )

    parts = [
        "<title>Curbcut accessibility remediation report</title>",
        f"<style>{CSS}</style>",
        '<div class="wrap">',
        "<h1>Accessibility remediation report</h1>",
        f'<p class="sub">{len(payload["cases"])} production-style pages repaired against '
        f'WCAG 2.1 level AA. Configuration <code>{html.escape(config)}</code> '
        f'&middot; axe-core {html.escape(axe_version)} &middot; '
        f'generated {date.today().isoformat()}.</p>',
        '<div class="kpis">',
        f'<div class="kpi"><div class="n">{agg["usable_fix_rate"]:.0%}</div>'
        f'<div class="l">Usable fix rate</div></div>',
        f'<div class="kpi"><div class="n">{agg["corpus_nodes_before"]} &rarr; '
        f'{agg["corpus_nodes_after"]}</div><div class="l">Failing elements</div></div>',
        f'<div class="kpi"><div class="n">{agg["safe_cases"]}/{agg["cases"]}</div>'
        f'<div class="l">Pages passing harm gates</div></div>',
        f'<div class="kpi"><div class="n">{agg["mean_pixel_drift"]:.2f}%</div>'
        f'<div class="l">Mean visual drift</div></div>',
        "</div>",
        "<h2>Pages</h2>",
    ]

    for case in payload["cases"]:
        case_id = case["case_id"]
        case_dir = CASES_DIR / case_id
        out_dir = run_dir / case_id
        meta = metas.get(case_id, {})
        case_meta = json.loads((case_dir / "case.json").read_text(encoding="utf-8"))

        before_report = json.loads((out_dir / "before.axe.json").read_text(encoding="utf-8"))
        after_path = out_dir / "after.axe.json"
        after_report = (
            json.loads(after_path.read_text(encoding="utf-8")) if after_path.exists() else {}
        )

        verdict = (
            '<span class="badge ok">shippable</span>'
            if case["safe"]
            else '<span class="badge bad">do not ship</span>'
        )
        parts += [
            '<div class="case">',
            f'<h2>{html.escape(case_meta["title"])} {verdict}</h2>',
            f'<p class="sub">{html.escape(case_meta["persona"])} &middot; '
            f'{case["nodes_before"]} failing elements &rarr; {case["nodes_after"]} '
            f'&middot; {case["resolution_rate"]:.0%} resolved</p>',
        ]

        parts.append("<h3>Verification</h3><ul class='gates'>")
        for gate in case["gates"]:
            mark = "PASS" if gate["passed"] else "FAIL"
            cls = "ok" if gate["passed"] else "bad"
            parts.append(
                f'<li><span class="m {cls}" style="color:var(--{cls})">{mark}</span>'
                f'<span><strong>{html.escape(gate["name"])}</strong> &mdash; '
                f'{html.escape(gate["detail"])}</span></li>'
            )
        parts.append("</ul>")

        before_png = f"{case_id}/before.png"
        after_png = f"{case_id}/after.png"
        if (out_dir / "after.png").exists():
            parts += [
                '<div class="shots">',
                f'<figure><img src="{before_png}" alt="The page before remediation">'
                f"<figcaption>Before</figcaption></figure>",
                f'<figure><img src="{after_png}" alt="The page after remediation">'
                f"<figcaption>After</figcaption></figure>",
                "</div>",
            ]

        parts.append("<h3>What was fixed</h3>")
        parts.append(_rule_table(before_report, after_report))

        if meta.get("summary"):
            parts.append("<h3>Engineer's note</h3>")
            parts.append(_summary_html(meta["summary"]))

        before_src = (case_dir / "input.html").read_text(encoding="utf-8")
        after_src = (out_dir / "output.html").read_text(encoding="utf-8")
        parts += [
            "<details><summary>Review the diff</summary>",
            _diff_html(before_src, after_src),
            "</details>",
            "</div>",
        ]

    parts += [
        '<p class="foot">Every number on this page comes from axe-core run over the '
        "rendered document and from a pixel comparison of full-page screenshots taken "
        "before and after. Nothing here is the agent's own assessment of its work. "
        "Captions, keyboard behaviour and anything else a scanner cannot decide still "
        "need a human pass before this ships.</p>",
        "</div>",
    ]

    out = run_dir / "report.html"
    out.write_text("\n".join(parts), encoding="utf-8")
    return out

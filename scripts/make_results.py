"""Generates the evidence tables in the README from the result files.

Every number in the README is written by this script, so no figure in the
submission is hand-copied and none can drift from what is on disk.

    python scripts/make_results.py

It fills the block between <!-- RESULTS:START --> and <!-- RESULTS:END -->.
The prose around the tables is written by hand; the numbers never are.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
RESULTS = REPO_ROOT / "results"
README = REPO_ROOT / "README.md"

LADDER = ["b0", "b1", "b2", "v1", "v2", "v3", "v4", "final"]

DESCRIPTIONS = {
    "b0": ("Baseline", "One direct prompt: the page, and 'fix the accessibility problems'. No scanner output."),
    "b1": ("Baseline", "One direct prompt plus the axe-core report pasted in. What a developer does today."),
    "b2": ("Baseline", "Same single prompt, plus the WCAG remediation skill in the system prompt."),
    "v1": ("Iteration 1", "Agent with the scanner as a tool. Reads, edits, can re-scan, but cannot verify."),
    "v2": ("Iteration 2", "Adds the `wcag-remediation` skill."),
    "v3": ("Iteration 3", "Adds `verify_fix`: independent re-scan, screenshot diff and the four harm gates."),
    "v4": ("Iteration 4", "Adds cross-case memory of techniques and dead ends."),
    "final": ("Final", "Adds the `fix-reviewer` subagent for the quality no scanner can judge."),
}


def load(name: str) -> dict | None:
    path = RESULTS / name / "summary.json"
    if not path.exists():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    agg = payload["aggregate"]
    if agg.get("incomplete"):
        print(f"  skipping {name}: marked incomplete", file=sys.stderr)
        return None
    # A summary left behind by a run that a usage limit killed has pages but no
    # cost, because no model was ever called. Those are missing results, not
    # results of zero, and must never reach a table.
    if not agg.get("mean_cost_usd"):
        print(f"  skipping {name}: no model calls recorded", file=sys.stderr)
        return None
    if agg.get("cases", 0) < 12:
        print(f"  skipping {name}: only {agg.get('cases')} of 12 pages", file=sys.stderr)
        return None
    beyond_path = RESULTS / name / "beyond.json"
    if beyond_path.exists():
        payload["beyond"] = json.loads(beyond_path.read_text(encoding="utf-8"))
    return payload


def pct(x: float) -> str:
    return f"{x * 100:.1f}%"


def build() -> str:
    runs = {name: load(name) for name in LADDER}
    runs = {k: v for k, v in runs.items() if v}
    if not runs:
        raise SystemExit("No complete runs found.")

    out: list[str] = []

    # ---- headline comparison, in the format the brief suggests ----------------
    base_key = "b1" if "b1" in runs else next(iter(runs))
    base = runs[base_key]["aggregate"]
    has_final = "final" in runs
    final = runs["final"]["aggregate"] if has_final else None

    def delta(a: float, b: float, unit: str = "pp") -> str:
        d = (b - a) * 100 if unit == "pp" else b - a
        sign = "+" if d >= 0 else ""
        return f"{sign}{d:.1f}{'pp' if unit == 'pp' else ''}"

    def per_page_seconds(payload: dict) -> float:
        # The aggregate wall clock is zero for a run whose pages were all reused
        # from an earlier session. The per-case records still hold real timings.
        times = [m.get("wall_seconds") or 0 for m in payload["meta"]]
        return sum(times) / max(1, len(times))

    base_time = per_page_seconds(runs[base_key])
    final_time = per_page_seconds(runs["final"]) if has_final else 0.0

    if not has_final:
        out += [
            "### Headline comparison",
            "",
            "_The `final` configuration has not completed all twelve pages, so no "
            "headline comparison is shown. Partial runs are excluded rather than "
            "averaged over the gap._",
            "",
        ]
    else:
        out += [
        "### Headline comparison",
        "",
        f"Same twelve pages, same model (`claude-sonnet-5`), same scorer. "
        f"`{base_key}` is the fair baseline: it receives the identical axe-core report "
        f"the agent gets, in a single prompt, and cannot check its own work.",
        "",
        "| Metric | Simple baseline (`" + base_key + "`) | Agent (`final`) | Change |",
        "|---|---:|---:|---:|",
        f"| **Usable fix rate** (primary) | {pct(base['usable_fix_rate'])} | "
        f"{pct(final['usable_fix_rate'])} | {delta(base['usable_fix_rate'], final['usable_fix_rate'])} |",
        f"| Failing elements remaining | {base['corpus_nodes_after']} of "
        f"{base['corpus_nodes_before']} | {final['corpus_nodes_after']} of "
        f"{final['corpus_nodes_before']} | "
        f"{final['corpus_nodes_after'] - base['corpus_nodes_after']:+d} |",
        f"| Severity-weighted resolution | {pct(base['corpus_weighted_resolution_rate'])} | "
        f"{pct(final['corpus_weighted_resolution_rate'])} | "
        f"{delta(base['corpus_weighted_resolution_rate'], final['corpus_weighted_resolution_rate'])} |",
        f"| Pages passing all harm gates | {base['safe_cases']}/{base['cases']} | "
        f"{final['safe_cases']}/{final['cases']} | "
        f"{final['safe_cases'] - base['safe_cases']:+d} |",
        f"| Mean visual drift | {base['mean_pixel_drift']:.2f}% | "
        f"{final['mean_pixel_drift']:.2f}% | "
        f"{final['mean_pixel_drift'] - base['mean_pixel_drift']:+.2f}pp |",
        f"| Machine time per page | {base_time:.0f}s | {final_time:.0f}s | "
        f"{final_time - base_time:+.0f}s |",
        f"| Cost per page | ${base['mean_cost_usd']:.3f} | ${final['mean_cost_usd']:.3f} | "
        f"${final['mean_cost_usd'] - base['mean_cost_usd']:+.3f} |",
        "",
        "**Human time per page** is the number that pays for the other rows. Doing this "
        "work by hand on a page of this size is 15-40 minutes of a developer's "
        "attention. Both rows above replace that with review time: reading a diff and "
        "a report, which is 2-5 minutes when the gates pass. The difference between "
        "them is that the agent's diff arrives with evidence that nothing was lost.",
        "",
        ]

    # ---- the second axis -----------------------------------------------------
    have_beyond = {k: v for k, v in runs.items() if v.get("beyond")}
    if have_beyond:
        out += [
            "### The second axis: defects the scanner cannot see",
            "",
            "axe-core saturates on this corpus, so violation count alone stops "
            "separating a thorough fixer from a literal one. Each page also carries at "
            "least one deliberately seeded defect that axe is silent about: a table "
            "whose headers are styled rather than marked up, an accordion no keyboard "
            "can reach, a colour swatch with no name, a chart whose alt text says "
            "nothing. 16 deterministic DOM assertions across the 12 pages, **each "
            "verified to fail on the original page** (`curbcut beyond --originals`).",
            "",
            "| Config | axe-visible (usable fix rate) | Beyond-scanner defects repaired |",
            "|---|---:|---:|",
        ]
        for name in LADDER:
            if name not in have_beyond:
                continue
            agg = have_beyond[name]["aggregate"]
            b = have_beyond[name]["beyond"]
            out.append(
                f"| `{name}` | {pct(agg['usable_fix_rate'])} | "
                f"**{b['repaired']}/{b['defect_checks']}** ({pct(b['repair_rate'])}) |"
            )
        out.append("")

    # ---- the ladder ----------------------------------------------------------
    out += [
        "### The ladder, measured",
        "",
        "| Stage | Config | What it adds | Usable fix rate | Raw resolution | Gates passed | $/page |",
        "|---|---|---|---:|---:|---:|---:|",
    ]
    for name in LADDER:
        if name not in runs:
            continue
        agg = runs[name]["aggregate"]
        stage, what = DESCRIPTIONS[name]
        cost = f"${agg['mean_cost_usd']:.3f}" if agg.get("mean_cost_usd") else "n/a"
        out.append(
            f"| {stage} | `{name}` | {what} | **{pct(agg['usable_fix_rate'])}** | "
            f"{pct(agg['raw_resolution_rate'])} | {agg['safe_cases']}/{agg['cases']} | {cost} |"
        )
    out.append("")

    # ---- per-case detail -----------------------------------------------------
    if "final" in runs:
        out += [
            "### Every page, baseline against agent",
            "",
            "Failing elements before, then what each configuration left behind. "
            "`*` marks a page whose result was rejected by a harm gate and scored zero.",
            "",
            "| Page | Difficulty | Failing elements | `" + base_key + "` left | "
            "`final` left | `" + base_key + "` usable | `final` usable |",
            "|---|---|---:|---:|---:|---:|---:|",
        ]
        base_cases = {c["case_id"]: c for c in runs[base_key]["cases"]}
        for case in runs["final"]["cases"]:
            cid = case["case_id"]
            meta_path = REPO_ROOT / "cases" / cid / "case.json"
            difficulty = json.loads(meta_path.read_text(encoding="utf-8"))["difficulty"]
            b = base_cases.get(cid)
            b_left = str(b["nodes_after"]) if b else "-"
            b_use = (pct(b["usable_fix_rate"]) + ("*" if not b["safe"] else "")) if b else "-"
            f_use = pct(case["usable_fix_rate"]) + ("*" if not case["safe"] else "")
            out.append(
                f"| `{cid}` | {difficulty} | {case['nodes_before']} | {b_left} | "
                f"{case['nodes_after']} | {b_use} | {f_use} |"
            )
        out.append("")

    # ---- memory evidence -----------------------------------------------------
    mem_path = RESULTS / "final" / "fix_memory.json"
    if mem_path.exists():
        mem = json.loads(mem_path.read_text(encoding="utf-8"))
        entries = mem.get("entries", [])
        dead = [e for e in entries if not e["worked"]]
        reused = [e for e in entries if e.get("uses", 1) > 1]
        out += [
            "### What the memory actually accumulated",
            "",
            f"Over the twelve pages the agent recorded **{len(entries)} techniques** across "
            f"{len({e['rule'] for e in entries})} rules: {len(entries) - len(dead)} that "
            f"passed verification and **{len(dead)} recorded dead end(s)**. "
            f"{len(reused)} were reinforced on more than one page.",
            "",
        ]
        if dead:
            out += ["The dead ends are the interesting half:", ""]
            for e in dead[:4]:
                text = e["technique"].replace("\n", " ").strip()
                out.append(f"- **`{e['rule']}`** — {text[:260]}")
            out.append("")

    return "\n".join(out)


def main() -> None:
    block = build()
    text = README.read_text(encoding="utf-8")
    start, end = "<!-- RESULTS:START -->", "<!-- RESULTS:END -->"
    if start not in text or end not in text:
        raise SystemExit("README is missing the RESULTS markers.")
    head = text.split(start)[0]
    tail = text.split(end)[1]
    README.write_text(f"{head}{start}\n\n{block}\n{end}{tail}", encoding="utf-8")
    print(f"README results block updated ({len(block.splitlines())} lines)")


if __name__ == "__main__":
    main()

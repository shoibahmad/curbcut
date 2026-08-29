"""Scores a configuration on the defects axe-core cannot detect.

axe-core saturates on this corpus: a single prompt with the scan report pasted
in resolves every machine-detectable violation on all twelve pages. That is a
real result, and it means violation count alone can no longer tell two fixers
apart.

So there is a second axis. Each page carries at least one deliberately seeded
defect that axe is silent about - a table whose headers are styled rather than
marked up, an accordion no keyboard can reach, a colour swatch with no name, a
chart whose alt text says "chart". These are checked by deterministic DOM
assertions in `harness/beyond.mjs`, and **every one is verified to fail on the
original page**, so passing it means something was actually repaired.

    python -m curbcut beyond final
    python -m curbcut beyond --all
"""

from __future__ import annotations

import json
from pathlib import Path

from .harness import REPO_ROOT, _run_node

BEYOND_JS = REPO_ROOT / "harness" / "beyond.mjs"
CASES_DIR = REPO_ROOT / "cases"
RESULTS_DIR = REPO_ROOT / "results"


def check_page(html_path: Path, case_id: str) -> dict:
    return _run_node(BEYOND_JS, ["--html", str(html_path), "--case", case_id])


def score_config(config: str, verbose: bool = True) -> dict:
    run_dir = RESULTS_DIR / config
    if not run_dir.exists():
        raise SystemExit(f"No results for '{config}'.")

    rows: list[dict] = []
    for case_dir in sorted(run_dir.iterdir()):
        if not case_dir.is_dir():
            continue
        output = case_dir / "output.html"
        if not output.exists():
            continue
        case_id = case_dir.name
        result = check_page(output, case_id)
        if result.get("error"):
            if verbose:
                print(f"  [err ] {case_id:<22} {result['error'][:60]}")
            continue
        rows.append(result)
        if verbose:
            failed = [c for c in result["checks"] if not c["passed"] and not c["invariant"]]
            mark = "ok  " if not failed else "MISS"
            print(
                f"  [{mark}] {case_id:<22} {result['passed']}/{result['total']} "
                f"beyond-scanner defects repaired"
                + (f"  -> {failed[0]['id']}: {failed[0]['detail'][:60]}" if failed else "")
            )

    total = sum(r["total"] for r in rows)
    passed = sum(r["passed"] for r in rows)
    invariants_held = all(r.get("invariantsHeld", True) for r in rows)
    summary = {
        "config": config,
        "pages": len(rows),
        "defect_checks": total,
        "repaired": passed,
        "repair_rate": round(passed / total, 4) if total else 0.0,
        "invariants_held": invariants_held,
        "per_case": rows,
    }
    (run_dir / "beyond.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    if verbose:
        print(
            f"  -> {config}: {passed}/{total} beyond-scanner defects repaired "
            f"({summary['repair_rate']:.1%}) across {len(rows)} pages"
        )
    return summary


def score_originals(verbose: bool = True) -> dict:
    """Confirm every check fails before remediation, so none of them is vacuous."""
    rows = []
    for case_dir in sorted(CASES_DIR.iterdir()):
        if not (case_dir / "input.html").exists():
            continue
        result = check_page(case_dir / "input.html", case_dir.name)
        rows.append(result)
        if verbose:
            for check in result["checks"]:
                if check["invariant"]:
                    continue
                state = "VACUOUS - passes unfixed" if check["passed"] else "fails as expected"
                print(f"  {case_dir.name:<22} {check['id']:<28} {state}")
    total = sum(r["total"] for r in rows)
    passed = sum(r["passed"] for r in rows)
    if verbose:
        print(
            f"  -> {passed}/{total} checks pass on the untouched pages "
            f"({'GOOD: none are vacuous' if passed == 0 else 'WARNING: some prove nothing'})"
        )
    return {"pages": len(rows), "defect_checks": total, "passing_unfixed": passed}

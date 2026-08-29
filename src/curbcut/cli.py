"""Command line entry point.

    python -m curbcut run b1          # the strong baseline
    python -m curbcut run final       # the full agent
    python -m curbcut compare         # the table that goes in the README

Every configuration sees the same twelve pages and is scored by the same code.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
import time
from pathlib import Path

from .agent import AgentConfig, remediate_case
from .baseline import BaselineConfig, run_baseline
from .memory import FixMemory
from .scoring import RunSummary

REPO_ROOT = Path(__file__).resolve().parents[2]
CASES_DIR = REPO_ROOT / "cases"
RESULTS_DIR = REPO_ROOT / "results"

# The changelog ladder. Each entry adds exactly one capability to the one above
# it, so the difference in the numbers is attributable to that capability.
CONFIGS: dict[str, object] = {
    "b0": BaselineConfig(name="b0", with_scanner_report=False, use_skill=False),
    "b1": BaselineConfig(name="b1", with_scanner_report=True, use_skill=False),
    "b2": BaselineConfig(name="b2", with_scanner_report=True, use_skill=True),
    "v1": AgentConfig(
        name="v1",
        use_skill=False,
        use_verification=False,
        use_memory=False,
        use_reviewer=False,
        label="agent with scanner tool, edits in a loop",
    ),
    "v2": AgentConfig(
        name="v2",
        use_skill=True,
        use_verification=False,
        use_memory=False,
        use_reviewer=False,
        label="+ WCAG remediation skill",
    ),
    "v3": AgentConfig(
        name="v3",
        use_skill=True,
        use_verification=True,
        use_memory=False,
        use_reviewer=False,
        label="+ verification with harm gates",
    ),
    "v4": AgentConfig(
        name="v4",
        use_skill=True,
        use_verification=True,
        use_memory=True,
        use_reviewer=False,
        label="+ cross-case fix memory",
    ),
    "final": AgentConfig(
        name="final",
        use_skill=True,
        use_verification=True,
        use_memory=True,
        use_reviewer=True,
        label="+ reviewer subagent",
    ),
}


# A provider-side usage limit produces a run full of untouched pages that looks
# like a catastrophic agent failure. It is not a result, it is a missing result,
# so detect it, stop launching work, and refuse to average over the gap.
LIMIT_MARKERS = ("session limit", "usage limit", "rate limit", "quota", "overloaded")


def _is_limit_error(error: str | None) -> bool:
    return bool(error) and any(m in error.lower() for m in LIMIT_MARKERS)


def _completed(run_dir: Path):
    """Return a finished (score, meta) pair for this case, or None."""
    meta_path, score_path = run_dir / "meta.json", run_dir / "score.json"
    if not (meta_path.exists() and score_path.exists()):
        return None
    try:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        score = json.loads(score_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None
    if meta.get("error"):
        return None
    # A model call that never happened has no cost attached to it.
    if meta.get("cost_usd") in (None, 0):
        return None
    from .scoring import CaseScore

    return CaseScore.from_dict(score), meta


def discover_cases(selection: str | None) -> list[Path]:
    all_cases = sorted(p for p in CASES_DIR.iterdir() if (p / "case.json").exists())
    if not selection:
        return all_cases
    wanted = {s.strip() for s in selection.split(",") if s.strip()}
    chosen = [p for p in all_cases if p.name in wanted or p.name.split("-")[0] in wanted]
    missing = wanted - {p.name for p in chosen} - {p.name.split("-")[0] for p in chosen}
    if missing:
        raise SystemExit(f"Unknown case(s): {', '.join(sorted(missing))}")
    return chosen


async def run_config(
    config_name: str, selection: str | None, workers: int, force: bool = False
) -> dict:
    if config_name not in CONFIGS:
        raise SystemExit(
            f"Unknown config '{config_name}'. Choose from: {', '.join(CONFIGS)}"
        )
    config = CONFIGS[config_name]
    cases = discover_cases(selection)
    out_dir = RESULTS_DIR / config_name
    out_dir.mkdir(parents=True, exist_ok=True)

    is_agent = isinstance(config, AgentConfig)
    uses_memory = is_agent and config.use_memory

    # Memory is a sequential mechanism: page 7 can only learn from page 6 if page 6
    # already ran. Configurations without memory are free to run concurrently.
    if uses_memory and workers != 1:
        print("  memory is enabled for this config, forcing workers=1", file=sys.stderr)
        workers = 1

    memory_path = out_dir / "fix_memory.json"
    if memory_path.exists():
        memory_path.unlink()  # each run starts from an empty memory
    memory = FixMemory(memory_path, enabled=uses_memory)

    print(f"\n=== {config.describe()} on {len(cases)} case(s), workers={workers} ===")
    started = time.time()
    summary = RunSummary(config=config_name)
    metas: list[dict] = []

    sem = asyncio.Semaphore(max(1, workers))
    limit_hit = asyncio.Event()
    missing: list[str] = []

    async def one(case_dir: Path) -> None:
        run_dir = out_dir / case_dir.name
        if limit_hit.is_set():
            missing.append(case_dir.name)
            return

        if not force:
            cached = _completed(run_dir)
            if cached:
                score, meta = cached
                summary.cases.append(score)
                metas.append(meta)
                print(f"  [skip] {case_dir.name:<22} already complete, reusing result")
                return

        async with sem:
            if limit_hit.is_set():
                missing.append(case_dir.name)
                return
            t0 = time.time()
            if is_agent:
                score, meta = await remediate_case(case_dir, run_dir, config, memory)
            else:
                score, meta = await run_baseline(case_dir, run_dir, config)

            if _is_limit_error(meta.get("error")):
                limit_hit.set()
                missing.append(case_dir.name)
                print(f"  [LIMIT] {case_dir.name:<21} {meta['error'][:90]}")
                return

            summary.cases.append(score)
            metas.append(meta)
            flag = "ok " if score.safe else "HARM"
            print(
                f"  [{flag}] {case_dir.name:<22} "
                f"{score.nodes_before:>3} -> {score.nodes_after:<3} nodes  "
                f"usable={score.usable_fix_rate:>6.1%}  "
                f"drift={score.pixel_drift:>5.2f}%  "
                f"{time.time() - t0:>5.1f}s"
            )

    if workers == 1:
        for case_dir in cases:
            await one(case_dir)
    else:
        await asyncio.gather(*(one(c) for c in cases))

    summary.cases.sort(key=lambda c: c.case_id)
    metas.sort(key=lambda m: m["case_id"])
    aggregate = summary.aggregate()
    aggregate["wall_seconds"] = round(time.time() - started, 1)
    costs = [m.get("cost_usd") for m in metas if m.get("cost_usd")]
    aggregate["total_cost_usd"] = round(sum(costs), 4) if costs else None
    aggregate["mean_cost_usd"] = round(sum(costs) / len(costs), 4) if costs else None
    aggregate["label"] = getattr(config, "label", "") or config.describe()
    aggregate["incomplete"] = bool(missing)
    aggregate["missing_cases"] = sorted(missing)
    if uses_memory:
        aggregate["memory"] = memory.stats()

    payload = {
        "aggregate": aggregate,
        "cases": [c.to_dict() for c in summary.cases],
        "meta": metas,
    }
    (out_dir / "summary.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(
        f"  -> usable fix rate {aggregate['usable_fix_rate']:.1%} | "
        f"corpus violations {aggregate['corpus_nodes_before']} -> "
        f"{aggregate['corpus_nodes_after']} | "
        f"safe {aggregate['safe_cases']}/{aggregate['cases']} | "
        f"{aggregate['wall_seconds']}s"
    )
    if aggregate["unsafe_cases"]:
        print(f"  -> harm gates failed on: {', '.join(aggregate['unsafe_cases'])}")
    if missing:
        print(
            f"  -> INCOMPLETE: hit a provider usage limit. {len(missing)} page(s) not "
            f"run: {', '.join(sorted(missing))}. "
            f"     These numbers average over {len(summary.cases)} pages, not "
            f"{len(cases)}. Re-run the same command once the limit resets; finished "
            f"pages are reused."
        )
    return aggregate


def rescore_config(config_name: str) -> dict:
    """Recompute scores from stored artefacts, with no model calls.

    The axe reports and screenshots for every run are kept on disk, so a change
    to the scoring rules can be applied to results that already exist. That
    keeps every configuration scored by identical code without paying to run
    them again, and it makes a metric revision auditable rather than a rewrite.
    """
    from .harness import diff, snapshot
    from .scoring import RunSummary, score_case

    out_dir = RESULTS_DIR / config_name
    summary_path = out_dir / "summary.json"
    if not summary_path.exists():
        raise SystemExit(f"No results for '{config_name}'.")
    payload = json.loads(summary_path.read_text(encoding="utf-8"))
    old_aggregate = payload["aggregate"]

    summary = RunSummary(config=config_name)
    for meta in payload["meta"]:
        case_id = meta["case_id"]
        case_dir = out_dir / case_id
        source_html = CASES_DIR / case_id / "input.html"
        output_html = case_dir / "output.html"
        if not (source_html.exists() and output_html.exists()):
            print(f"  [warn] {case_id}: missing page files, left as recorded")
            continue
        # Re-scan rather than reuse the stored report, so results captured before
        # a harness change are scored on the same footing as new ones.
        before = snapshot(source_html, case_dir, "before")
        after = snapshot(output_html, case_dir, "after")
        score = score_case(case_id, before, after, diff(before.shot, after.shot))
        (case_dir / "score.json").write_text(
            json.dumps(score.to_dict(), indent=2), encoding="utf-8"
        )
        summary.cases.append(score)
        flag = "ok " if score.safe else "HARM"
        print(f"  [{flag}] {case_id:<22} usable={score.usable_fix_rate:>6.1%}")

    summary.cases.sort(key=lambda c: c.case_id)
    aggregate = summary.aggregate()
    # Carry forward the facts that scoring cannot recompute.
    for key in ("wall_seconds", "total_cost_usd", "mean_cost_usd", "label",
                "incomplete", "missing_cases", "memory"):
        if key in old_aggregate:
            aggregate[key] = old_aggregate[key]
    payload["aggregate"] = aggregate
    payload["cases"] = [c.to_dict() for c in summary.cases]
    summary_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(
        f"  -> {config_name}: usable {aggregate['usable_fix_rate']:.1%}, "
        f"safe {aggregate['safe_cases']}/{aggregate['cases']}"
    )
    return aggregate


def cmd_compare(_args) -> None:
    rows = []
    for name in CONFIGS:
        path = RESULTS_DIR / name / "summary.json"
        if path.exists():
            rows.append(json.loads(path.read_text(encoding="utf-8"))["aggregate"])
    if not rows:
        raise SystemExit("No results yet. Run at least one config first.")

    head = (
        f"{'config':<7} {'usable':>8} {'raw':>8} {'violations':>13} "
        f"{'safe':>7} {'drift':>7} {'$/page':>8} {'s/page':>7}"
    )
    print(head)
    print("-" * len(head))
    lines = [head, "-" * len(head)]
    for r in rows:
        per_case = r["wall_seconds"] / max(1, r["cases"])
        cost = f"{r['mean_cost_usd']:.3f}" if r.get("mean_cost_usd") else "n/a"
        mark = "*" if r.get("incomplete") else " "
        line = (
            f"{r['config']:<6}{mark} {r['usable_fix_rate']:>7.1%} {r['raw_resolution_rate']:>7.1%} "
            f"{r['corpus_nodes_before']:>5} -> {r['corpus_nodes_after']:<4} "
            f"{r['safe_cases']:>3}/{r['cases']:<3} {r['mean_pixel_drift']:>6.2f}% "
            f"{cost:>8} {per_case:>6.1f}"
        )
        print(line)
        lines.append(line)

    if any(r.get("incomplete") for r in rows):
        warn = ("* INCOMPLETE - a provider usage limit stopped the run before every "
                "page was processed. Not comparable.")
        print(warn)
        lines.append(warn)

    out = REPO_ROOT / "docs" / "comparison.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nwritten to {out.relative_to(REPO_ROOT)}")


def main(argv: list[str] | None = None) -> None:
    # Windows consoles default to a legacy codepage, and the pages under test
    # contain arrows, middots and other non-ASCII. Without this, printing a
    # trajectory raises UnicodeEncodeError on an otherwise healthy run.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

    parser = argparse.ArgumentParser(prog="curbcut", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_run = sub.add_parser("run", help="run one configuration over the case corpus")
    p_run.add_argument("config", choices=list(CONFIGS))
    p_run.add_argument("--cases", default=None, help="comma-separated case ids or numbers")
    p_run.add_argument("--workers", type=int, default=1, help="concurrent cases")
    p_run.add_argument("--force", action="store_true", help="re-run cases already finished")

    p_all = sub.add_parser("run-all", help="run every configuration in ladder order")
    p_all.add_argument("--cases", default=None)
    p_all.add_argument("--workers", type=int, default=1)
    p_all.add_argument("--force", action="store_true")

    sub.add_parser("compare", help="print and write the comparison table")

    p_serve = sub.add_parser("serve", help="run the HTTP API for the web app")
    p_serve.add_argument("--host", default="127.0.0.1")
    p_serve.add_argument("--port", type=int, default=8000)
    p_serve.add_argument("--reload", action="store_true")

    sub.add_parser(
        "selftest", help="prove the harm gates fire on deliberately bad fixes"
    )

    p_beyond = sub.add_parser(
        "beyond", help="score a config on the defects axe-core cannot detect"
    )
    p_beyond.add_argument("config", nargs="?", default=None)
    p_beyond.add_argument(
        "--originals", action="store_true",
        help="check the unfixed pages, proving no check is vacuous")

    p_rescore = sub.add_parser(
        "rescore", help="recompute scores from stored artefacts, no model calls"
    )
    p_rescore.add_argument("config", nargs="?", default=None, help="one config, or all")

    p_report = sub.add_parser("report", help="build the developer-facing HTML report")
    p_report.add_argument("config", nargs="?", default="final", choices=list(CONFIGS))

    p_traj = sub.add_parser("trajectory", help="render captured trajectories as markdown")
    p_traj.add_argument("config", nargs="?", default="final", choices=list(CONFIGS))
    p_traj.add_argument("case", nargs="?", default=None, help="one case, or all if omitted")
    p_traj.add_argument("--full", action="store_true", help="do not truncate tool output")

    sub.add_parser("prompts", help="regenerate docs/agent-instructions.md from source")

    p_list = sub.add_parser("cases", help="list the corpus")
    p_list.add_argument("--verbose", action="store_true")

    args = parser.parse_args(argv)

    if args.command == "run":
        asyncio.run(run_config(args.config, args.cases, args.workers, args.force))
    elif args.command == "run-all":
        async def ladder() -> None:
            for name in CONFIGS:
                await run_config(name, args.cases, args.workers, args.force)
        asyncio.run(ladder())
    elif args.command == "compare":
        cmd_compare(args)
    elif args.command == "selftest":
        from .selftest import run_selftest

        raise SystemExit(1 if run_selftest() else 0)
    elif args.command == "serve":
        try:
            from .server import serve
        except ImportError as exc:
            raise SystemExit(
                "The web API needs the optional web extra. Install it with: "
                'uv pip install -e ".[web]" '
                f"({exc})"
            ) from exc
        serve(host=args.host, port=args.port, reload=args.reload)
    elif args.command == "beyond":
        from .beyond import score_config, score_originals

        if args.originals:
            score_originals()
        elif args.config:
            score_config(args.config)
        else:
            for name in CONFIGS:
                if (RESULTS_DIR / name / "summary.json").exists():
                    print(f"=== {name} ===")
                    score_config(name)
    elif args.command == "rescore":
        targets = [args.config] if args.config else list(CONFIGS)
        for name in targets:
            if (RESULTS_DIR / name / "summary.json").exists():
                print(f"=== rescoring {name} ===")
                rescore_config(name)
    elif args.command == "report":
        from .report import build_report

        path = build_report(args.config)
        print(f"report written to {path.relative_to(REPO_ROOT)}")
    elif args.command == "prompts":
        from .prompts_doc import build_prompts_doc

        path = build_prompts_doc()
        print(f"agent instructions written to {path.relative_to(REPO_ROOT)}")
    elif args.command == "trajectory":
        from .trajectory import render, render_all

        if args.case:
            print(render(args.config, args.case, full=args.full))
        else:
            out = render_all(args.config, full=args.full)
            print(f"trajectories written to {out.relative_to(REPO_ROOT)}")
    elif args.command == "cases":
        for case_dir in discover_cases(None):
            meta = json.loads((case_dir / "case.json").read_text(encoding="utf-8"))
            print(f"{meta['id']:<24} {meta['difficulty']:<7} {meta['title']}")
            if args.verbose:
                for issue in meta["seeded_issues"]:
                    print(f"    - {issue}")


if __name__ == "__main__":
    main()

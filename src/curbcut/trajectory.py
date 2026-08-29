"""Renders a captured trajectory as something a person can actually read.

`trajectory.jsonl` holds every event: the instructions the agent was given, each
tool call with its arguments, what the tool answered, the retries, the subagent
review and the final score. This turns one of those files into markdown that
follows the agent from its instructions through to the measured result.

    python -m curbcut trajectory final 07-webinar-replay
"""

from __future__ import annotations

import json
import textwrap
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = REPO_ROOT / "results"

TOOL_LABELS = {
    "mcp__curbcut__scan_page": "scan_page (axe-core)",
    "mcp__curbcut__verify_fix": "verify_fix (rescan + screenshot diff + harm gates)",
    "mcp__curbcut__recall_fixes": "recall_fixes (cross-case memory)",
    "mcp__curbcut__record_fix": "record_fix (cross-case memory)",
    "Task": "Task (fix-reviewer subagent)",
    "Agent": "Task (fix-reviewer subagent)",
}


def _clip(text: str, limit: int) -> str:
    text = (text or "").strip()
    if len(text) <= limit:
        return text
    return text[:limit].rstrip() + f"\n... [{len(text) - limit} more characters]"


def _fence(text: str, lang: str = "") -> str:
    return f"```{lang}\n{text}\n```"


def render(config: str, case_id: str, full: bool = False) -> str:
    run_dir = RESULTS_DIR / config / case_id
    path = run_dir / "trajectory.jsonl"
    if not path.exists():
        raise SystemExit(f"No trajectory at {path}")

    events = [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line
    ]
    t0 = events[0]["t"] if events else 0

    out: list[str] = []
    header = next((e for e in events if e["kind"] == "config"), {})
    out += [
        f"# Trajectory: {case_id}",
        "",
        f"**Configuration:** `{header.get('config', config)}`  ",
        f"**Model:** `{header.get('model', 'unknown')}`",
        "",
    ]

    scan = next((e for e in events if e["kind"] == "baseline_scan"), None)
    if scan:
        out += [
            "## Starting state",
            "",
            f"axe-core found **{scan['nodes']} failing elements** across "
            f"{len(scan.get('rules', []))} rules: "
            + ", ".join(f"`{r}`" for r in scan.get("rules", [])),
            "",
        ]

    prompt = next((e for e in events if e["kind"] == "prompt"), None)
    if prompt:
        limit = 100_000 if full else 2200
        out += [
            "## Instructions given to the agent",
            "",
            f"System prompt: {prompt.get('system_chars', 0)} characters "
            "(role framing plus the `wcag-remediation` skill, plus the memory brief "
            "when memory is enabled).",
            "",
            "<details><summary>Task prompt</summary>",
            "",
            _fence(_clip(prompt.get("task", ""), limit), "markdown"),
            "",
            "</details>",
            "",
            "## What the agent did",
            "",
        ]

    step = 0
    pending: str | None = None
    for event in events:
        kind = event["kind"]
        elapsed = event["t"] - t0

        if kind == "tool_use":
            step += 1
            label = TOOL_LABELS.get(event["tool"], event["tool"])
            args = event.get("input") or {}
            detail = ""
            if event["tool"] in ("Edit", "Write"):
                old = str(args.get("old_string", ""))[:220]
                new = str(args.get("new_string", ""))[:220]
                if old or new:
                    detail = _fence(f"- {old}\n+ {new}", "diff")
            elif event["tool"] == "Read":
                detail = f"Reads `{args.get('file_path', '')}`"
            elif event["tool"] in ("Task", "Agent"):
                detail = _clip(str(args.get("prompt", ""))[:600], 600)
            elif args:
                shown = {
                    k: (str(v)[:300] if isinstance(v, str) else v) for k, v in args.items()
                }
                detail = _fence(json.dumps(shown, indent=2)[:900], "json")
            out += [f"### Step {step} &middot; `{label}` &middot; t+{elapsed:.0f}s", ""]
            if detail:
                out += [detail, ""]
            pending = event["tool"]

        elif kind == "tool_result" and pending:
            text = event.get("text", "")
            interesting = pending.startswith("mcp__curbcut__") or pending in ("Task", "Agent")
            limit = 100_000 if full else (1800 if interesting else 320)
            if text.strip():
                out += ["**Tool responded:**", "", _fence(_clip(text, limit)), ""]
            pending = None

        elif kind == "assistant_text":
            text = _clip(event.get("text", ""), 100_000 if full else 1400)
            if not text:
                continue
            # Attribute the block to whichever agent produced it. Trajectories
            # captured before this field existed fall back to the remediator.
            from_reviewer = (
                event.get("agent") == "fix-reviewer"
                or bool(event.get("parent_tool_use_id"))
            )
            if from_reviewer:
                out += [
                    "#### The `fix-reviewer` subagent reported back",
                    "",
                    "> " + text.replace("\n", "\n> "),
                    "",
                ]
            else:
                out += ["> " + text.replace("\n", "\n> "), ""]

        elif kind == "exception":
            out += [f"**The run raised an error:** `{event.get('error')}`", ""]

        elif kind == "result":
            out += [
                "## Session result",
                "",
                f"- Turns: {event.get('turns')}",
                f"- Cost: ${event.get('cost_usd'):.4f}"
                if event.get("cost_usd")
                else "- Cost: not reported",
                f"- Reported an error: {event.get('is_error')}",
                "",
            ]

        elif kind == "score":
            out += ["## Independently measured outcome", ""]
            out += [
                f"- Violations: **{event['nodes_before']} -> {event['nodes_after']}** "
                f"({event['resolution_rate']:.0%} resolved)",
                f"- Weighted severity: {event['weighted_before']} -> {event['weighted_after']}",
                f"- Visual drift: {event['pixel_drift']:.2f}% of pixels, "
                f"height {event['height_delta']:+.1f}%",
                f"- Words retained: {event['word_retention']:.1%}",
                f"- New rules introduced: "
                + (", ".join(event["new_rule_ids"]) if event["new_rule_ids"] else "none"),
                "",
                "| Gate | Result | Detail |",
                "|---|---|---|",
            ]
            for gate in event["gates"]:
                mark = "PASS" if gate["passed"] else "**FAIL**"
                out.append(f"| {gate['name']} | {mark} | {gate['detail']} |")
            out += [
                "",
                f"**Primary metric (usable fix rate): {event['usable_fix_rate']:.0%}** "
                + ("(shippable)" if event["safe"] else "(zeroed: a harm gate failed)"),
                "",
            ]

    return "\n".join(out)


def render_all(config: str, full: bool = False) -> Path:
    """Write one markdown trajectory per case, plus an index."""
    src = RESULTS_DIR / config
    out_dir = REPO_ROOT / "trajectories" / config
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for case_dir in sorted(src.iterdir()):
        if not (case_dir / "trajectory.jsonl").exists():
            continue
        md = render(config, case_dir.name, full=full)
        target = out_dir / f"{case_dir.name}.md"
        target.write_text(md, encoding="utf-8")
        written.append(case_dir.name)

    index = [
        f"# Agent trajectories: `{config}`",
        "",
        "One file per page. Each follows the agent from the instructions it was "
        "given, through every tool call and tool response, the retries it made after "
        "verification failed, the reviewer subagent's findings, and finally the "
        "independently measured outcome.",
        "",
    ]
    for name in written:
        score_path = src / name / "score.json"
        note = ""
        if score_path.exists():
            score = json.loads(score_path.read_text(encoding="utf-8"))
            note = (
                f" - {score['nodes_before']} -> {score['nodes_after']} violations, "
                f"{'shippable' if score['safe'] else 'harm gate failed'}"
            )
        index.append(f"- [{name}]({name}.md){note}")
    (out_dir / "README.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    return out_dir

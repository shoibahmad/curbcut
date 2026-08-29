"""The Curbcut remediation agent.

One agent works on one page at a time inside a sandboxed run directory. It can
read and edit exactly one file, and it can call four Curbcut tools. It cannot run
shell commands, reach the network, or touch anything outside the run directory.

The workflow is deliberately small:

    scan -> plan against memory -> edit -> verify -> repair -> record

The interesting part is `verify`. The agent does not get to decide whether it
succeeded. It calls a tool that re-runs axe-core, re-screenshots the page, and
compares both against the snapshot taken before it touched anything. The tool
reports gate failures in plain language, and the agent has to act on them.

Feature flags on AgentConfig exist so the improvement changelog can turn each
capability off and re-measure it on the same twelve pages.
"""

from __future__ import annotations

import json
import shutil
import time
from dataclasses import dataclass, field
from pathlib import Path
from collections.abc import Callable
from typing import Any

from claude_agent_sdk import (
    AgentDefinition,
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    TextBlock,
    ToolResultBlock,
    ToolUseBlock,
    UserMessage,
    create_sdk_mcp_server,
    query,
    tool,
)

from . import harness
from .memory import FixMemory
from .scoring import CaseScore, failed_case, score_case

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_PATH = REPO_ROOT / "skills" / "wcag-remediation" / "SKILL.md"
DEFAULT_MODEL = "claude-sonnet-5"


@dataclass
class AgentConfig:
    """One point in the changelog. Flags map to the iterations in the README."""

    name: str
    use_skill: bool = True
    use_verification: bool = True
    use_memory: bool = True
    use_reviewer: bool = True
    model: str = DEFAULT_MODEL
    max_turns: int = 60
    label: str = ""

    def describe(self) -> str:
        on = [
            k
            for k, v in {
                "skill": self.use_skill,
                "verification": self.use_verification,
                "memory": self.use_memory,
                "reviewer": self.use_reviewer,
            }.items()
            if v
        ]
        return f"{self.name} [{', '.join(on) if on else 'tools only'}]"


@dataclass
class CaseContext:
    """Per-case state shared between the tools and the runner."""

    case_id: str
    work_file: Path
    run_dir: Path
    before: harness.Snapshot
    memory: FixMemory
    verify_calls: int = 0
    scan_calls: int = 0
    last_verdict: dict[str, Any] | None = None
    recorded: list[dict] = field(default_factory=list)


def _violation_digest(report: dict, limit_nodes: int = 4) -> str:
    """Render an axe report as compact, actionable text for the model."""
    violations = report.get("violations", [])
    if not violations:
        return "No WCAG 2.1 A/AA violations detected."
    out = [
        f"{report.get('nodeCount', 0)} failing elements across "
        f"{len(violations)} rules (severity score {report.get('weightedSeverity', 0)}):",
        "",
    ]
    for v in sorted(violations, key=lambda x: (x.get("impact") != "critical", x["id"])):
        out.append(f"### {v['id']}  [{v.get('impact')}]  {v['nodeCount']} element(s)")
        out.append(f"{v.get('help', '')}. WCAG: {', '.join(v.get('wcag', [])) or 'n/a'}")
        for node in v.get("nodes", [])[:limit_nodes]:
            target = " ".join(node.get("target", []))
            snippet = (node.get("html") or "").strip().replace("\n", " ")
            if len(snippet) > 180:
                snippet = snippet[:177] + "..."
            out.append(f"  - selector: {target}")
            out.append(f"    html: {snippet}")
            summary = (node.get("failureSummary") or "").replace("\n", " ")
            if summary:
                out.append(f"    why: {summary[:220]}")
        extra = v["nodeCount"] - min(len(v.get("nodes", [])), limit_nodes)
        if extra > 0:
            out.append(f"  - ...and {extra} more element(s) failing the same rule")
        out.append("")
    incomplete = report.get("incomplete") or []
    if incomplete:
        out.append(
            "Rules axe could not decide automatically (needs review, not counted as "
            f"violations): {', '.join(incomplete)}"
        )
    return "\n".join(out)


def build_tools(ctx: CaseContext):
    """Create the four Curbcut tools, bound to one case."""

    @tool(
        "scan_page",
        "Run axe-core over the current state of the page you are fixing and return "
        "every WCAG 2.1 A/AA violation with selectors and failure reasons.",
        {},
    )
    async def scan_page(_args: dict[str, Any]) -> dict[str, Any]:
        ctx.scan_calls += 1
        try:
            report = harness.scan(ctx.work_file)
        except harness.HarnessError as exc:
            return {"content": [{"type": "text", "text": f"Scan failed: {exc}"}]}
        return {"content": [{"type": "text", "text": _violation_digest(report)}]}

    @tool(
        "verify_fix",
        "Verify your work so far. Re-runs axe-core, re-renders the page and compares "
        "it against the snapshot taken before you started. Reports whether you removed "
        "violations AND whether you preserved the page's content, structure and "
        "appearance. Call this after each round of edits.",
        {},
    )
    async def verify_fix(_args: dict[str, Any]) -> dict[str, Any]:
        ctx.verify_calls += 1
        try:
            after = harness.snapshot(
                ctx.work_file, ctx.run_dir, f"verify-{ctx.verify_calls:02d}"
            )
            diff_result = harness.diff(ctx.before.shot, after.shot)
        except harness.HarnessError as exc:
            return {"content": [{"type": "text", "text": f"Verification failed: {exc}"}]}

        score = score_case(ctx.case_id, ctx.before, after, diff_result)
        ctx.last_verdict = score.to_dict()

        lines = [
            f"VERIFICATION #{ctx.verify_calls}",
            "",
            f"Violations: {score.nodes_before} -> {score.nodes_after} "
            f"({score.resolved_nodes} resolved, {score.resolution_rate:.0%})",
            "",
            "Harm gates:",
        ]
        for gate in score.gates:
            mark = "PASS" if gate.passed else "FAIL"
            lines.append(f"  [{mark}] {gate.name}: {gate.detail}")

        blocking = [g for g in score.gates if not g.passed and g.name != "made_progress"]
        if blocking:
            lines += [
                "",
                "THIS PAGE IS NOT SHIPPABLE YET. You broke something while fixing it.",
                "Repair the regressions listed above. Do not revert your whole file - "
                "that would discard the fixes that worked. Restore what you removed, "
                "keep the fixes that passed, then verify again.",
            ]
        elif score.nodes_after > 0:
            lines += [
                "",
                "No harm done. Violations still remain - keep going if they are "
                "repairable, and say so in your summary if any genuinely are not.",
                "",
                _violation_digest(harness.scan(ctx.work_file)),
            ]
        else:
            lines += ["", "Clean: no violations left and no harm done."]

        return {"content": [{"type": "text", "text": "\n".join(lines)}]}

    @tool(
        "recall_fixes",
        "Look up techniques that already worked, and dead ends that already failed, "
        "for specific axe rule ids on earlier pages in this run.",
        {"rules": str},
    )
    async def recall_fixes(args: dict[str, Any]) -> dict[str, Any]:
        rules = [r.strip() for r in str(args.get("rules", "")).split(",") if r.strip()]
        brief = ctx.memory.brief(rules)
        if not brief:
            return {
                "content": [
                    {
                        "type": "text",
                        "text": "Nothing recorded yet for those rules. You are the first "
                        "page to hit them; record what works.",
                    }
                ]
            }
        return {"content": [{"type": "text", "text": brief}]}

    @tool(
        "record_fix",
        "Record a remediation technique so later pages can reuse it. Record both "
        "techniques that passed verification and techniques that failed, so the same "
        "dead end is not retried on another page.",
        {"rule": str, "technique": str, "worked": bool},
    )
    async def record_fix(args: dict[str, Any]) -> dict[str, Any]:
        rule = str(args.get("rule", "")).strip()
        technique = str(args.get("technique", "")).strip()
        worked = bool(args.get("worked", True))
        if not rule or not technique:
            return {
                "content": [
                    {"type": "text", "text": "Both 'rule' and 'technique' are required."}
                ]
            }
        msg = ctx.memory.record(rule, technique, worked, evidence=ctx.case_id)
        ctx.recorded.append({"rule": rule, "technique": technique, "worked": worked})
        return {"content": [{"type": "text", "text": msg}]}

    return [scan_page, verify_fix, recall_fixes, record_fix]


REVIEWER_PROMPT = """\
You review accessibility fixes that another engineer has just made to an HTML page.

You are the last check before the diff reaches a human. The automated scanner has
already confirmed the violation count went down and that nothing was deleted. Your
job is the part a scanner cannot judge: **is this repair any good?**

Read the file you are given and check:

1. **Alt text quality.** Does each alt attribute describe what the image conveys in
   this page's context? Reject filenames, "image of ...", empty alt on an image that
   clearly carries information, and generic text like "chart" where the caption or
   body copy states an actual finding. A decorative image correctly given alt="" is
   fine - say so rather than flagging it.
2. **Accessible names describe actions, not icons.** "Sort by amount" is right;
   "arrow" is wrong. Sibling controls must be distinguishable from one another.
3. **Roles carry their full contract.** A role that requires state must have it. An
   element given role="button" must also be focusable.
4. **The fix is minimal.** Flag reformatting, renamed classes or rewritten copy that
   the fix did not require.
5. **Nothing was hidden rather than fixed.** aria-hidden added to a failing element,
   or a control downgraded to a div, is a regression however clean the scan looks.

Reply with a short verdict and a concrete list. For each problem give the selector or
line and the specific correction. If the work is good, say so plainly and stop - do
not invent problems to seem thorough.
"""


def _system_prompt(config: AgentConfig, memory_brief: str) -> str:
    parts = [
        "You are Curbcut, an accessibility remediation engineer. You repair WCAG "
        "2.1 A/AA defects in HTML pages that are already in production.",
        "",
        "You are working on a single file inside a sandboxed directory. Edit that "
        "file in place with the Edit tool. You have no shell and no network.",
    ]
    if config.use_skill and SKILL_PATH.exists():
        parts += ["", "---", "", SKILL_PATH.read_text(encoding="utf-8")]
    else:
        parts += [
            "",
            "Fix the accessibility problems the scanner reports. Keep the page "
            "looking and reading the way it does now.",
        ]
    if config.use_memory and memory_brief:
        parts += ["", "---", "", memory_brief]
    return "\n".join(parts)


def _task_prompt(config: AgentConfig, case_meta: dict, digest: str) -> str:
    steps = [
        "1. Read `output.html` so you understand the page before changing it.",
        "2. Fix the violations. Make the smallest edit that genuinely repairs each one.",
    ]
    n = 3
    if config.use_memory:
        steps.insert(
            1,
            "1b. Call `recall_fixes` with the failing rule ids before you start, so you "
            "reuse what already worked and skip the dead ends.",
        )
    if config.use_verification:
        steps.append(
            f"{n}. Call `verify_fix`. If any harm gate fails, repair the regression and "
            f"verify again. Keep going until the gates pass or you have made three "
            f"attempts at the same gate."
        )
        n += 1
    if config.use_reviewer:
        steps.append(
            f"{n}. Once the gates pass, use the Task tool to ask the `fix-reviewer` "
            f"subagent to review `output.html`. Act on its findings, then verify once "
            f"more. If you disagree with a finding, say why in your summary instead of "
            f"silently ignoring it."
        )
        n += 1
    if config.use_memory:
        steps.append(
            f"{n}. Call `record_fix` for each technique you used, marking whether it "
            f"passed verification. Record dead ends too."
        )
        n += 1
    steps.append(
        f"{n}. Finish with a short summary for the developer who owns this page: what "
        f"you changed, why, and anything you could not fix and why not."
    )

    return "\n".join(
        [
            f"# Page to repair: {case_meta.get('title', 'untitled')}",
            "",
            f"Owner: {case_meta.get('persona', 'a web developer')}",
            f"File: `output.html` (in your working directory)",
            "",
            "## What the scanner found",
            "",
            digest,
            "",
            "## Your job",
            "",
            *steps,
        ]
    )


class TrajectoryWriter:
    """Captures everything the agent did, for the submission's trajectory artefacts."""

    def __init__(self, path: Path, sink: Callable[[dict], None] | None = None):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.events: list[dict] = []
        # The sink is how the web UI watches a run: the same events that make up
        # the submitted trajectory, delivered live instead of at the end.
        self.sink = sink

    def add(self, kind: str, **payload) -> None:
        event = {"t": round(time.time(), 3), "kind": kind, **payload}
        self.events.append(event)
        if self.sink is not None:
            try:
                self.sink(event)
            except Exception:  # noqa: BLE001 - a broken listener must not kill a run
                pass

    def flush(self) -> None:
        with self.path.open("w", encoding="utf-8") as fh:
            for event in self.events:
                fh.write(json.dumps(event, ensure_ascii=False) + "\n")


async def remediate_case(
    case_dir: Path,
    run_dir: Path,
    config: AgentConfig,
    memory: FixMemory,
    on_event: Callable[[dict], None] | None = None,
) -> tuple[CaseScore, dict]:
    """Run the agent over one case and score the result."""
    case_meta = json.loads((case_dir / "case.json").read_text(encoding="utf-8"))
    case_id = case_meta["id"]
    run_dir.mkdir(parents=True, exist_ok=True)

    work_file = run_dir / "output.html"
    shutil.copyfile(case_dir / "input.html", work_file)

    traj = TrajectoryWriter(run_dir / "trajectory.jsonl", sink=on_event)
    traj.add("config", config=config.describe(), model=config.model, case=case_id)

    # Snapshot the untouched page. Every later claim is measured against this.
    before = harness.snapshot(case_dir / "input.html", run_dir, "before")
    traj.add(
        "baseline_scan",
        nodes=before.nodes,
        weighted=before.weighted,
        rules=sorted(before.rule_ids),
    )

    ctx = CaseContext(
        case_id=case_id,
        work_file=work_file,
        run_dir=run_dir,
        before=before,
        memory=memory,
    )

    server = create_sdk_mcp_server(name="curbcut", version="1.0.0", tools=build_tools(ctx))

    allowed = ["Read", "Edit", "Write", "Glob", "Grep"]
    allowed += ["mcp__curbcut__scan_page"]
    if config.use_verification:
        allowed.append("mcp__curbcut__verify_fix")
    if config.use_memory:
        allowed += ["mcp__curbcut__recall_fixes", "mcp__curbcut__record_fix"]

    agents = None
    if config.use_reviewer:
        allowed.append("Task")
        agents = {
            "fix-reviewer": AgentDefinition(
                description=(
                    "Reviews an accessibility fix for semantic quality: alt text that "
                    "actually describes the image, action-shaped control names, complete "
                    "ARIA contracts and a minimal diff."
                ),
                prompt=REVIEWER_PROMPT,
                tools=["Read", "Grep"],
                model=config.model,
            )
        }

    memory_brief = memory.brief(sorted(before.rule_ids)) if config.use_memory else ""

    options = ClaudeAgentOptions(
        model=config.model,
        system_prompt=_system_prompt(config, memory_brief),
        # `tools` defines what exists; `allowed_tools` only defines what may run
        # without a permission prompt. Setting the allowlist alone left the whole
        # Claude Code surface visible, and the agent wandered into ToolSearch,
        # ListAgents and ScheduleWakeup on one page - 27 minutes of a 32-minute
        # run spent on tools irrelevant to fixing HTML.
        tools=allowed,
        allowed_tools=allowed,
        disallowed_tools=[
            "Bash",
            "WebFetch",
            "WebSearch",
            "NotebookEdit",
            "ToolSearch",
            "ListAgents",
            "SendMessage",
            "ScheduleWakeup",
            "CronCreate",
            "Artifact",
        ],
        mcp_servers={"curbcut": server},
        agents=agents,
        permission_mode="acceptEdits",
        cwd=str(run_dir),
        max_turns=config.max_turns,
        setting_sources=None,  # ignore local settings so runs are reproducible
    )

    prompt = _task_prompt(config, case_meta, _violation_digest(before.report))
    traj.add("prompt", system_chars=len(options.system_prompt or ""), task=prompt)

    started = time.time()
    result_meta: dict[str, Any] = {"cost_usd": None, "turns": None, "error": None}
    summary_text: list[str] = []

    try:
        async for message in query(prompt=prompt, options=options):
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock) and block.text.strip():
                        # parent_tool_use_id is set when the text came from a
                        # subagent rather than the remediator itself. Without it
                        # the reviewer's verdict is indistinguishable from the
                        # remediator's own narration in the trajectory.
                        parent = getattr(message, "parent_tool_use_id", None)
                        if parent is None:
                            summary_text.append(block.text)
                        traj.add(
                            "assistant_text",
                            text=block.text,
                            agent="fix-reviewer" if parent else "remediator",
                            parent_tool_use_id=parent,
                        )
                    elif isinstance(block, ToolUseBlock):
                        traj.add("tool_use", tool=block.name, input=block.input)
            elif isinstance(message, UserMessage):
                content = message.content
                if isinstance(content, list):
                    for block in content:
                        if isinstance(block, ToolResultBlock):
                            payload = block.content
                            if isinstance(payload, list):
                                payload = " ".join(
                                    p.get("text", "")
                                    for p in payload
                                    if isinstance(p, dict)
                                )
                            traj.add("tool_result", text=str(payload)[:4000])
            elif isinstance(message, ResultMessage):
                result_meta["cost_usd"] = message.total_cost_usd
                result_meta["turns"] = message.num_turns
                result_meta["duration_ms"] = message.duration_ms
                if message.is_error:
                    result_meta["error"] = message.result or "agent reported an error"
                traj.add(
                    "result",
                    cost_usd=message.total_cost_usd,
                    turns=message.num_turns,
                    is_error=message.is_error,
                )
    except Exception as exc:  # noqa: BLE001 - a crashed case must still be scored
        result_meta["error"] = f"{type(exc).__name__}: {exc}"
        traj.add("exception", error=result_meta["error"])

    wall = time.time() - started

    # Score independently of anything the agent said about itself.
    try:
        after = harness.snapshot(work_file, run_dir, "after")
        diff_result = harness.diff(before.shot, after.shot, run_dir / "diff.png")
        score = score_case(case_id, before, after, diff_result)
    except harness.HarnessError as exc:
        score = failed_case(case_id, f"final measurement failed: {exc}")

    meta = {
        "case_id": case_id,
        "config": config.name,
        "wall_seconds": round(wall, 1),
        "verify_calls": ctx.verify_calls,
        "scan_calls": ctx.scan_calls,
        "memory_writes": len(ctx.recorded),
        "summary": "\n\n".join(summary_text[-2:])[:4000],
        **result_meta,
    }
    traj.add("score", **score.to_dict())
    traj.flush()
    (run_dir / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    (run_dir / "score.json").write_text(
        json.dumps(score.to_dict(), indent=2), encoding="utf-8"
    )
    return score, meta

"""Dumps the exact instructions that shape every agent in this project.

Generated from the code rather than written by hand, so the document cannot drift
away from what the agents were actually told.

    python -m curbcut prompts
"""

from __future__ import annotations

import json
from pathlib import Path

from .agent import (
    REVIEWER_PROMPT,
    SKILL_PATH,
    AgentConfig,
    _system_prompt,
    _task_prompt,
    _violation_digest,
)
from .cli import CONFIGS

REPO_ROOT = Path(__file__).resolve().parents[2]
SAMPLE_CASE = REPO_ROOT / "cases" / "11-support-faq"

TOOLS = [
    (
        "scan_page",
        "Run axe-core over the current state of the page you are fixing and return "
        "every WCAG 2.1 A/AA violation with selectors and failure reasons.",
        "Read-only. Lets the agent look at the page through the same instrument it "
        "will be judged by.",
    ),
    (
        "verify_fix",
        "Verify your work so far. Re-runs axe-core, re-renders the page and compares "
        "it against the snapshot taken before you started. Reports whether you removed "
        "violations AND whether you preserved the page's content, structure and "
        "appearance. Call this after each round of edits.",
        "The load-bearing tool. The agent cannot mark its own homework: this returns "
        "gate results computed by `scoring.py` from a fresh scan and a pixel diff.",
    ),
    (
        "recall_fixes",
        "Look up techniques that already worked, and dead ends that already failed, "
        "for specific axe rule ids on earlier pages in this run.",
        "Reads the cross-case memory written by earlier pages in the same run.",
    ),
    (
        "record_fix",
        "Record a remediation technique so later pages can reuse it. Record both "
        "techniques that passed verification and techniques that failed, so the same "
        "dead end is not retried on another page.",
        "Writes to the cross-case memory. Dead ends are recorded deliberately.",
    ),
]


def build_prompts_doc() -> Path:
    case_meta = json.loads((SAMPLE_CASE / "case.json").read_text(encoding="utf-8"))
    final: AgentConfig = CONFIGS["final"]  # type: ignore[assignment]

    system = _system_prompt(final, memory_brief="")
    task = _task_prompt(final, case_meta, "[the axe-core report for this page]")

    out = [
        "# Agent instructions",
        "",
        "Every prompt below is generated directly from the source, so it is exactly "
        "what the agents received. Regenerate with `python -m curbcut prompts`.",
        "",
        "There are two agents:",
        "",
        "| Agent | Role | Tools |",
        "|---|---|---|",
        "| **remediator** | Repairs one page, verifies its own work, records what it learned | Read, Edit, Write, Glob, Grep, the four Curbcut tools, Task |",
        "| **fix-reviewer** | Judges the quality a scanner cannot judge, then reports back | Read, Grep |",
        "",
        "The remediator has no shell, no network and no access outside its run "
        "directory. `disallowed_tools` blocks Bash, WebFetch, WebSearch and "
        "NotebookEdit; `setting_sources=None` stops local machine settings leaking "
        "into a run.",
        "",
        "---",
        "",
        "## 1. Remediator system prompt",
        "",
        "Assembled from a role framing plus the `wcag-remediation` skill "
        f"(`skills/wcag-remediation/SKILL.md`, {len(SKILL_PATH.read_text(encoding='utf-8'))} "
        "characters). When memory is enabled, a brief of techniques and dead ends "
        "from earlier pages is appended.",
        "",
        "````markdown",
        system,
        "````",
        "",
        "---",
        "",
        "## 2. Remediator task prompt",
        "",
        "Rendered per page. The step list changes with the configuration: steps for "
        "memory, verification and review appear only when those capabilities are on, "
        "which is how the changelog isolates each one.",
        "",
        "````markdown",
        task,
        "````",
        "",
        "---",
        "",
        "## 3. Reviewer subagent prompt",
        "",
        "````markdown",
        REVIEWER_PROMPT,
        "````",
        "",
        "---",
        "",
        "## 4. Tool definitions",
        "",
        "These are in-process MCP tools created with `create_sdk_mcp_server`. The "
        "description is what the model sees when choosing a tool.",
        "",
    ]

    for name, description, why in TOOLS:
        out += [
            f"### `{name}`",
            "",
            f"**Description shown to the model:** {description}",
            "",
            f"**Why it exists:** {why}",
            "",
        ]

    out += [
        "---",
        "",
        "## 5. Configuration ladder",
        "",
        "| Config | Skill | Verification | Memory | Reviewer | Description |",
        "|---|---|---|---|---|---|",
    ]
    for name, cfg in CONFIGS.items():
        if isinstance(cfg, AgentConfig):
            out.append(
                f"| `{name}` | {'yes' if cfg.use_skill else 'no'} "
                f"| {'yes' if cfg.use_verification else 'no'} "
                f"| {'yes' if cfg.use_memory else 'no'} "
                f"| {'yes' if cfg.use_reviewer else 'no'} | {cfg.label} |"
            )
        else:
            out.append(
                f"| `{name}` | {'yes' if cfg.use_skill else 'no'} | no | no | no "
                f"| baseline, {'with' if cfg.with_scanner_report else 'without'} "
                f"the axe report |"
            )

    target = REPO_ROOT / "docs" / "agent-instructions.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(out) + "\n", encoding="utf-8")
    return target

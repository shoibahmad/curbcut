"""The baselines Curbcut has to beat.

Two of them, because there are two honest answers to "how would you do this today
without an agent?".

  B0  one direct prompt, no scanner. "Here is my HTML, fix the accessibility
      problems." This is what someone does when they know the page needs work but
      have no tooling in front of them.

  B1  one direct prompt, with the axe-core report pasted in. This is what a
      competent developer actually does today: run the extension, copy the
      violations, paste both into a chat window, paste the answer back.

B1 is the baseline that matters. It gets the same model, the same skill, the same
page and the same scanner output as the agent. The only things it does not get are
the ability to act on the result of its own work: no verification, no memory, no
review, no second attempt.
"""

from __future__ import annotations

import json
import re
import shutil
import time
from dataclasses import dataclass
from pathlib import Path

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    TextBlock,
    query,
)

from . import harness
from .agent import SKILL_PATH, DEFAULT_MODEL, TrajectoryWriter, _violation_digest
from .scoring import CaseScore, failed_case, score_case

FENCE = re.compile(r"```(?:html)?\s*\n(.*?)```", re.DOTALL | re.IGNORECASE)


@dataclass
class BaselineConfig:
    name: str
    with_scanner_report: bool
    use_skill: bool = False
    model: str = DEFAULT_MODEL

    def describe(self) -> str:
        bits = []
        bits.append("with axe report" if self.with_scanner_report else "no scanner")
        bits.append("with skill" if self.use_skill else "basic instructions")
        return f"{self.name} [{', '.join(bits)}]"


def extract_html(text: str) -> str | None:
    """Pull the returned document out of the model's reply."""
    candidates = [m.group(1).strip() for m in FENCE.finditer(text)]
    # Prefer the largest fenced block that looks like a whole document.
    docs = [c for c in candidates if "<html" in c.lower() or "<!doctype" in c.lower()]
    if docs:
        return max(docs, key=len)
    if candidates:
        return max(candidates, key=len)
    stripped = text.strip()
    if stripped.lower().startswith(("<!doctype", "<html")):
        return stripped
    return None


async def run_baseline(
    case_dir: Path,
    run_dir: Path,
    config: BaselineConfig,
) -> tuple[CaseScore, dict]:
    """Single-shot remediation: one prompt in, one document out, no second look."""
    case_meta = json.loads((case_dir / "case.json").read_text(encoding="utf-8"))
    case_id = case_meta["id"]
    run_dir.mkdir(parents=True, exist_ok=True)

    work_file = run_dir / "output.html"
    # If the single shot fails to produce a document, the developer is left with
    # the original page. Start from it so that outcome scores as "no change".
    shutil.copyfile(case_dir / "input.html", work_file)

    traj = TrajectoryWriter(run_dir / "trajectory.jsonl")
    traj.add("config", config=config.describe(), model=config.model, case=case_id)

    before = harness.snapshot(case_dir / "input.html", run_dir, "before")
    traj.add("baseline_scan", nodes=before.nodes, rules=sorted(before.rule_ids))

    source = (case_dir / "input.html").read_text(encoding="utf-8")

    system = (
        "You are a web developer fixing accessibility problems in HTML. "
        "Return the complete corrected document in a single ```html code block. "
        "Do not explain your changes outside the code block."
    )
    if config.use_skill and SKILL_PATH.exists():
        system += "\n\n" + SKILL_PATH.read_text(encoding="utf-8")

    parts = [
        f"Fix the WCAG 2.1 A/AA accessibility problems in this page "
        f"({case_meta.get('title', 'a web page')}).",
        "",
        "Keep the page looking and reading exactly as it does now.",
    ]
    if config.with_scanner_report:
        parts += [
            "",
            "An axe-core scan reports the following:",
            "",
            _violation_digest(before.report),
        ]
    parts += ["", "Here is the page:", "", "```html", source, "```"]
    prompt = "\n".join(parts)
    traj.add("prompt", task=prompt[:20000])

    options = ClaudeAgentOptions(
        model=config.model,
        system_prompt=system,
        allowed_tools=[],
        disallowed_tools=["Bash", "Read", "Edit", "Write", "Task", "WebFetch", "WebSearch"],
        permission_mode="acceptEdits",
        cwd=str(run_dir),
        max_turns=1,
        setting_sources=None,
    )

    started = time.time()
    reply: list[str] = []
    result_meta = {"cost_usd": None, "turns": None, "error": None}

    try:
        async for message in query(prompt=prompt, options=options):
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        reply.append(block.text)
            elif isinstance(message, ResultMessage):
                result_meta["cost_usd"] = message.total_cost_usd
                result_meta["turns"] = message.num_turns
                result_meta["duration_ms"] = message.duration_ms
                if message.is_error:
                    result_meta["error"] = message.result or "model reported an error"
    except Exception as exc:  # noqa: BLE001
        result_meta["error"] = f"{type(exc).__name__}: {exc}"
        traj.add("exception", error=result_meta["error"])

    wall = time.time() - started
    full_reply = "\n".join(reply)
    traj.add("assistant_text", text=full_reply[:20000])

    produced = extract_html(full_reply)
    if produced:
        work_file.write_text(produced, encoding="utf-8")
        traj.add("wrote_output", chars=len(produced))
    else:
        traj.add("no_document_returned", chars=len(full_reply))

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
        "returned_document": bool(produced),
        "summary": full_reply[:1500],
        **result_meta,
    }
    traj.add("score", **score.to_dict())
    traj.flush()
    (run_dir / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    (run_dir / "score.json").write_text(
        json.dumps(score.to_dict(), indent=2), encoding="utf-8"
    )
    return score, meta

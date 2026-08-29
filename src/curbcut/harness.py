"""Thin Python wrapper around the deterministic Node measurement harness.

Everything Curbcut claims about a page comes from here. The agent never scores
itself: it asks this module, which shells out to axe-core and pixelmatch.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SCAN_JS = REPO_ROOT / "harness" / "scan.mjs"
DIFF_JS = REPO_ROOT / "harness" / "diff.mjs"

# Node is required. Fail loudly and early rather than half way through a run.
NODE = shutil.which("node")


class HarnessError(RuntimeError):
    pass


def _run_node(script: Path, args: list[str], timeout: int = 180) -> dict:
    if NODE is None:
        raise HarnessError(
            "node was not found on PATH. Install Node 18+ and run `npm install` first."
        )
    proc = subprocess.run(
        [NODE, str(script), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        cwd=str(REPO_ROOT),
    )
    if not proc.stdout.strip():
        raise HarnessError(f"{script.name} produced no output. stderr:\n{proc.stderr[:2000]}")
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        raise HarnessError(
            f"{script.name} returned unparseable output: {exc}\n{proc.stdout[:800]}"
        ) from exc


def scan(html_path: Path, json_out: Path | None = None, shot_out: Path | None = None) -> dict:
    """Run axe-core (WCAG 2.1 A/AA) over a local HTML file."""
    args = ["--html", str(html_path)]
    if json_out:
        args += ["--json", str(json_out)]
    if shot_out:
        args += ["--shot", str(shot_out)]
    report = _run_node(SCAN_JS, args)
    if report.get("error"):
        raise HarnessError(f"scan failed for {html_path}: {report['error']}")
    return report


def diff(before_png: Path, after_png: Path, out_png: Path | None = None) -> dict:
    """Compare two full-page screenshots and report pixel drift."""
    args = ["--before", str(before_png), "--after", str(after_png)]
    if out_png:
        args += ["--out", str(out_png)]
    return _run_node(DIFF_JS, args)


@dataclass
class Snapshot:
    """A page's measured state at one point in time."""

    report: dict
    shot: Path

    @property
    def nodes(self) -> int:
        return int(self.report.get("nodeCount", 0))

    @property
    def weighted(self) -> int:
        return int(self.report.get("weightedSeverity", 0))

    @property
    def rule_ids(self) -> set[str]:
        return {v["id"] for v in self.report.get("violations", [])}

    @property
    def words(self) -> int:
        return int(self.report.get("fingerprint", {}).get("wordCount", 0))

    @property
    def counts(self) -> dict[str, int]:
        return dict(self.report.get("fingerprint", {}).get("counts", {}))

    def rule_nodes(self) -> dict[str, int]:
        return {v["id"]: v["nodeCount"] for v in self.report.get("violations", [])}

    @property
    def affordances(self) -> dict[str, list[str]]:
        return dict(self.report.get("fingerprint", {}).get("affordances", {}))

    def lost_affordances(self, after: "Snapshot") -> dict[str, list[str]]:
        """Which link targets, media sources, fields or labels vanished."""
        surviving = after.affordances
        lost: dict[str, list[str]] = {}
        for kind, items in self.affordances.items():
            gone = sorted(set(items) - set(surviving.get(kind, [])))
            if gone:
                lost[kind] = gone
        return lost


def snapshot(html_path: Path, work_dir: Path, label: str) -> Snapshot:
    """Scan a page and persist both the JSON report and the screenshot."""
    work_dir.mkdir(parents=True, exist_ok=True)
    json_out = work_dir / f"{label}.axe.json"
    shot_out = work_dir / f"{label}.png"
    report = scan(html_path, json_out=json_out, shot_out=shot_out)
    return Snapshot(report=report, shot=shot_out)

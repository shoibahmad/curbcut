"""Cross-case fix memory.

The corpus repeats itself: the same eight or nine axe rules account for almost
every defect across twelve different pages. Without memory the agent rediscovers
the same repair on every page, including the repairs that did not work.

This store carries two kinds of knowledge forward:

  * confirmed techniques - a repair that was applied and then passed verification
  * dead ends - a repair that was tried and left the rule still failing

Dead ends matter more than they look. Most of the retry loops in early runs were
the agent re-attempting a fix that had already failed on an earlier page.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, asdict, field
from pathlib import Path


@dataclass
class Entry:
    rule: str
    technique: str
    worked: bool
    evidence: list[str] = field(default_factory=list)
    uses: int = 1

    def key(self) -> tuple[str, str]:
        return (self.rule, self.technique.strip().lower()[:120])


class FixMemory:
    """A small JSON-backed store of verified remediation techniques."""

    def __init__(self, path: Path, enabled: bool = True):
        self.path = Path(path)
        self.enabled = enabled
        self.entries: list[Entry] = []
        if self.enabled and self.path.exists():
            self._load()

    def _load(self) -> None:
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return
        self.entries = [Entry(**e) for e in raw.get("entries", [])]

    def save(self) -> None:
        if not self.enabled:
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"entries": [asdict(e) for e in self.entries]}
        self.path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def record(self, rule: str, technique: str, worked: bool, evidence: str) -> str:
        if not self.enabled:
            return "memory disabled for this configuration"
        candidate = Entry(rule=rule, technique=technique, worked=worked, evidence=[evidence])
        for existing in self.entries:
            if existing.key() == candidate.key() and existing.worked == worked:
                existing.uses += 1
                if evidence not in existing.evidence:
                    existing.evidence.append(evidence)
                self.save()
                return f"reinforced existing note for {rule} (now seen {existing.uses}x)"
        self.entries.append(candidate)
        self.save()
        return f"recorded {'working technique' if worked else 'dead end'} for {rule}"

    def recall(self, rule_ids: list[str]) -> list[Entry]:
        wanted = {r.strip() for r in rule_ids if r.strip()}
        if not wanted:
            return list(self.entries)
        return [e for e in self.entries if e.rule in wanted]

    def brief(self, rule_ids: list[str], limit: int = 24) -> str:
        """Format prior knowledge for injection into the agent's context."""
        if not self.enabled:
            return ""
        hits = self.recall(rule_ids)
        if not hits:
            return ""
        # Most-reinforced first, and surface dead ends prominently.
        hits.sort(key=lambda e: (e.worked, e.uses), reverse=True)
        worked = [e for e in hits if e.worked][:limit]
        failed = [e for e in hits if not e.worked][:limit]

        lines = ["## What earlier pages in this run already taught you", ""]
        if worked:
            lines.append("Techniques that passed verification on earlier pages:")
            for e in worked:
                seen = f" (held up on {len(e.evidence)} page{'s' if len(e.evidence) > 1 else ''})"
                lines.append(f"- **{e.rule}**: {e.technique}{seen}")
            lines.append("")
        if failed:
            lines.append("Dead ends already tried. Do not repeat these:")
            for e in failed:
                lines.append(f"- **{e.rule}**: {e.technique}")
            lines.append("")
        lines.append(
            "Treat these as a starting point, not gospel. This page may differ; "
            "verification still decides."
        )
        return "\n".join(lines)

    def stats(self) -> dict:
        return {
            "entries": len(self.entries),
            "working": sum(1 for e in self.entries if e.worked),
            "dead_ends": sum(1 for e in self.entries if not e.worked),
            "rules_covered": sorted({e.rule for e in self.entries}),
        }

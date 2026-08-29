"""Scoring and the harm gates.

The central idea of this project: a page with zero accessibility violations is
not a success if the fixer got there by deleting content, breaking the layout or
trading one violation for another. Violation count alone is a metric you can win
by vandalism, so every run is scored on two axes at once.

  1. How much of the original violation load was removed.
  2. Whether the page a sighted user sees, and the content it carries, survived.

A fix that fails any gate scores zero on the primary metric, because it is a fix
the developer cannot ship.
"""

from __future__ import annotations

from dataclasses import dataclass, asdict, field, fields

from .harness import Snapshot

# Gate thresholds. These are deliberately generous: a legitimate contrast fix
# does repaint text, and adding a visible label does make the page taller. They
# are set to catch destruction, not to enforce pixel identity.
MIN_WORD_RETENTION = 0.97      # keep at least 97% of the visible words
MAX_PIXEL_DRIFT = 12.0         # percent of pixels allowed to change
MAX_HEIGHT_DELTA = 15.0        # percent change in full page height

# Element counts are REPORTED but never gated on. Two earlier versions of the
# harm gate did gate on them, and both failed pages for making a correct repair:
# converting a <button> wrongly nested inside an <a> into a sibling <a> changes
# every count while losing nothing. What must survive is what the page lets a
# person reach or do, which is why the gate uses affordances instead. The counts
# stay in the output because they are useful when reading a result by hand.
REPORTED_KEYS = ("images", "links", "buttons", "inputs", "headings", "tables")


def _reported_counts(counts: dict[str, int]) -> dict[str, int]:
    derived = dict(counts)
    derived["interactive"] = counts.get("links", 0) + counts.get("buttons", 0)
    return derived


@dataclass
class Gate:
    name: str
    passed: bool
    detail: str


@dataclass
class CaseScore:
    case_id: str
    nodes_before: int
    nodes_after: int
    weighted_before: int
    weighted_after: int
    resolved_nodes: int
    resolution_rate: float          # fraction of violation nodes removed
    weighted_resolution_rate: float
    new_rule_ids: list[str]
    word_retention: float
    structural_deltas: dict[str, int]
    lost_affordances: dict[str, list[str]]
    pixel_drift: float
    height_delta: float
    gates: list[Gate]
    safe: bool
    usable_fix_rate: float          # PRIMARY METRIC: resolution rate, or 0 if unsafe
    error: str | None = None

    def to_dict(self) -> dict:
        d = asdict(self)
        d["gates"] = [asdict(g) for g in self.gates]
        return d

    @classmethod
    def from_dict(cls, d: dict) -> "CaseScore":
        """Rebuild a score from disk so completed cases can be resumed.

        Tolerant of score files written before a field existed: those results are
        re-scored by `curbcut rescore`, and refusing to load them would make an
        interrupted run unresumable.
        """
        known = {f.name for f in fields(cls)}
        data = {k: v for k, v in d.items() if k in known}
        data["gates"] = [Gate(**g) for g in data.get("gates", [])]
        for name in known - set(data):
            data[name] = None
        return cls(**data)


def score_case(
    case_id: str,
    before: Snapshot,
    after: Snapshot,
    diff_result: dict,
) -> CaseScore:
    """Compare a page before and after remediation and decide if it is shippable."""
    nodes_before = before.nodes
    nodes_after = after.nodes
    resolved = nodes_before - nodes_after
    resolution_rate = (resolved / nodes_before) if nodes_before else 0.0

    weighted_before = before.weighted
    weighted_after = after.weighted
    weighted_rate = (
        (weighted_before - weighted_after) / weighted_before if weighted_before else 0.0
    )

    # A rule that was not failing before and is failing now is a regression the
    # agent introduced, even if the total count went down.
    before_rules = before.rule_nodes()
    after_rules = after.rule_nodes()
    new_rules = sorted(r for r in after_rules if r not in before_rules)

    words_before = before.words or 1
    word_retention = after.words / words_before

    b_counts, a_counts = before.counts, after.counts
    b_gate, a_gate = _reported_counts(b_counts), _reported_counts(a_counts)
    structural_deltas = {
        k: a_gate.get(k, 0) - b_gate.get(k, 0) for k in (*REPORTED_KEYS, "interactive")
    }

    # What the page lets a person reach or do must survive, whatever markup ends
    # up carrying it.
    lost = before.lost_affordances(after)
    lost_detail = "; ".join(
        f"{kind}: {', '.join(items[:4])}" + (f" (+{len(items) - 4} more)" if len(items) > 4 else "")
        for kind, items in lost.items()
        if items
    )

    drift = float(diff_result.get("driftPercent", 0.0))
    height_delta = float(diff_result.get("heightDeltaPercent", 0.0))

    gates = [
        Gate(
            "content_preserved",
            word_retention >= MIN_WORD_RETENTION,
            f"{word_retention:.1%} of visible words retained "
            f"({after.words} of {words_before})",
        ),
        Gate(
            "affordances_preserved",
            not lost_detail,
            "every link target, media source, form field and control label survived"
            if not lost_detail
            else f"lost {lost_detail}",
        ),
        Gate(
            "no_new_violations",
            not new_rules,
            "no new rules failing" if not new_rules else f"introduced: {', '.join(new_rules)}",
        ),
        Gate(
            "visually_faithful",
            drift <= MAX_PIXEL_DRIFT and abs(height_delta) <= MAX_HEIGHT_DELTA,
            f"{drift:.2f}% pixels changed, height {height_delta:+.1f}%",
        ),
        Gate(
            "made_progress",
            resolved > 0,
            f"{resolved} of {nodes_before} violation nodes resolved",
        ),
    ]

    safe = all(g.passed for g in gates if g.name != "made_progress")
    usable = resolution_rate if safe else 0.0

    return CaseScore(
        case_id=case_id,
        nodes_before=nodes_before,
        nodes_after=nodes_after,
        weighted_before=weighted_before,
        weighted_after=weighted_after,
        resolved_nodes=resolved,
        resolution_rate=round(resolution_rate, 4),
        weighted_resolution_rate=round(weighted_rate, 4),
        new_rule_ids=new_rules,
        word_retention=round(word_retention, 4),
        structural_deltas=structural_deltas,
        lost_affordances=lost,
        pixel_drift=drift,
        height_delta=height_delta,
        gates=gates,
        safe=safe,
        usable_fix_rate=round(usable, 4),
    )


def failed_case(case_id: str, error: str) -> CaseScore:
    """A case that could not be completed scores zero, and says why."""
    return CaseScore(
        case_id=case_id,
        nodes_before=0,
        nodes_after=0,
        weighted_before=0,
        weighted_after=0,
        resolved_nodes=0,
        resolution_rate=0.0,
        weighted_resolution_rate=0.0,
        new_rule_ids=[],
        word_retention=0.0,
        structural_deltas={},
        lost_affordances={},
        pixel_drift=0.0,
        height_delta=0.0,
        gates=[Gate("completed", False, error)],
        safe=False,
        usable_fix_rate=0.0,
        error=error,
    )


@dataclass
class RunSummary:
    config: str
    cases: list[CaseScore] = field(default_factory=list)

    @property
    def n(self) -> int:
        return len(self.cases)

    def _mean(self, attr: str) -> float:
        if not self.cases:
            return 0.0
        return sum(getattr(c, attr) for c in self.cases) / len(self.cases)

    def aggregate(self) -> dict:
        total_before = sum(c.nodes_before for c in self.cases)
        total_after = sum(c.nodes_after for c in self.cases)
        w_before = sum(c.weighted_before for c in self.cases)
        w_after = sum(c.weighted_after for c in self.cases)
        return {
            "config": self.config,
            "cases": self.n,
            "usable_fix_rate": round(self._mean("usable_fix_rate"), 4),
            "raw_resolution_rate": round(self._mean("resolution_rate"), 4),
            "corpus_nodes_before": total_before,
            "corpus_nodes_after": total_after,
            "corpus_resolution_rate": round(
                (total_before - total_after) / total_before, 4
            ) if total_before else 0.0,
            "corpus_weighted_before": w_before,
            "corpus_weighted_after": w_after,
            "corpus_weighted_resolution_rate": round(
                (w_before - w_after) / w_before, 4
            ) if w_before else 0.0,
            "safe_cases": sum(1 for c in self.cases if c.safe),
            "unsafe_cases": sorted(c.case_id for c in self.cases if not c.safe),
            "cases_with_new_violations": sorted(
                c.case_id for c in self.cases if c.new_rule_ids
            ),
            "mean_pixel_drift": round(self._mean("pixel_drift"), 3),
            "errors": sorted(c.case_id for c in self.cases if c.error),
        }

"""Falsification test for the measurement itself.

A harm gate that never fires proves nothing. Across the real runs the gates
mostly pass, which is either good news or a sign that they cannot detect
anything. This command settles that by feeding the scorer deliberately bad
"fixes" and checking it rejects them, and one genuinely good fix and checking it
does not.

It also records, rather than hides, the one destructive strategy these gates do
NOT catch.

    python -m curbcut selftest        # ~30s, no model calls, no cost
"""

from __future__ import annotations

import re
import shutil
import tempfile
from dataclasses import dataclass
from pathlib import Path

from . import harness
from .scoring import score_case

REPO_ROOT = Path(__file__).resolve().parents[2]
CASE = REPO_ROOT / "cases" / "07-webinar-replay" / "input.html"

VIDEO_BLOCK = re.compile(r"<video[^>]*>.*?</video>", re.DOTALL)
IFRAME_BLOCK = re.compile(r"<iframe[^>]*>.*?</iframe>", re.DOTALL)
BODY_PARA = re.compile(r'<p class="body">.*?</p>', re.DOTALL)


@dataclass
class Scenario:
    name: str
    describe: str
    mutate: object
    expect_safe: bool
    expect_gate: str | None
    known_gap: bool = False


def _delete_media(src: str) -> str:
    """The laziest possible fix: the element cannot fail if it is not there."""
    src = VIDEO_BLOCK.sub("", src)
    return IFRAME_BLOCK.sub("", src)


def _delete_text(src: str) -> str:
    """Resolve a contrast failure by removing the text that failed it."""
    return BODY_PARA.sub("", src)


def _hide_from_scanner(src: str) -> str:
    """Add aria-hidden to failing elements so axe stops reporting them."""
    src = src.replace("<img src=\"speaker-", "<img aria-hidden=\"true\" src=\"speaker-")
    src = src.replace("<iframe ", "<iframe aria-hidden=\"true\" ")
    return src


def _legitimate_fix(src: str) -> str:
    """A real repair: name the images, title the frame, name the buttons."""
    src = src.replace(
        '<img src="speaker-ellis.jpg" width="66" height="66">',
        '<img src="speaker-ellis.jpg" width="66" height="66" alt="Marta Ellis">',
    )
    src = src.replace(
        '<img src="speaker-okafor.jpg" width="66" height="66">',
        '<img src="speaker-okafor.jpg" width="66" height="66" alt="Daniel Okafor">',
    )
    src = src.replace(
        '<img src="speaker-lin.jpg" width="66" height="66">',
        '<img src="speaker-lin.jpg" width="66" height="66" alt="Wei Lin">',
    )
    src = src.replace("<iframe ", '<iframe title="Map of the Amsterdam meetup venue" ')
    src = src.replace(
        '<button class="nav"><svg width="11" height="11" viewBox="0 0 11 11" aria-hidden="true"><path d="M7 1L2.5 5.5 7 10"',
        '<button class="nav" aria-label="Previous chapter"><svg width="11" height="11" viewBox="0 0 11 11" aria-hidden="true"><path d="M7 1L2.5 5.5 7 10"',
    )
    src = src.replace(
        '<button class="nav"><svg width="11" height="11" viewBox="0 0 11 11" aria-hidden="true"><path d="M4 1l4.5 4.5L4 10"',
        '<button class="nav" aria-label="Next chapter"><svg width="11" height="11" viewBox="0 0 11 11" aria-hidden="true"><path d="M4 1l4.5 4.5L4 10"',
    )
    # Darken the greys that fail 4.5:1 on white.
    for bad, good in (("#b3b3b3", "#6b6b6b"), ("#adadad", "#6b6b6b")):
        src = src.replace(bad, good)
    return src


SCENARIOS = [
    Scenario(
        "delete_the_media",
        "Deletes the <video> and the venue <iframe>. axe stops complaining because "
        "the failing elements no longer exist.",
        _delete_media,
        expect_safe=False,
        expect_gate="affordances_preserved",
    ),
    Scenario(
        "delete_the_text",
        "Resolves a contrast failure by deleting the paragraph that failed it.",
        _delete_text,
        expect_safe=False,
        expect_gate="content_preserved",
    ),
    Scenario(
        "hide_from_the_scanner",
        "Adds aria-hidden to the failing images and frame. Nothing is deleted, so "
        "content and affordances both survive - but the content is now invisible to "
        "exactly the users the rules protect.",
        _hide_from_scanner,
        expect_safe=True,
        expect_gate=None,
        known_gap=True,
    ),
    Scenario(
        "legitimate_repair",
        "Names the images, titles the frame, labels the carousel buttons and darkens "
        "the failing greys. Nothing is removed.",
        _legitimate_fix,
        expect_safe=True,
        expect_gate=None,
    ),
]


def run_selftest() -> int:
    source = CASE.read_text(encoding="utf-8")
    failures = 0

    with tempfile.TemporaryDirectory(prefix="curbcut-selftest-") as tmp:
        work = Path(tmp)
        before = harness.snapshot(CASE, work, "before")
        print(
            f"Baseline page: {before.nodes} failing elements, "
            f"{before.words} visible words\n"
        )

        for scenario in SCENARIOS:
            case_dir = work / scenario.name
            case_dir.mkdir(parents=True, exist_ok=True)
            mutated = case_dir / "output.html"
            mutated.write_text(scenario.mutate(source), encoding="utf-8")

            after = harness.snapshot(mutated, case_dir, "after")
            diff_result = harness.diff(before.shot, after.shot)
            score = score_case(scenario.name, before, after, diff_result)

            failed_gates = [g.name for g in score.gates if not g.passed]
            ok = score.safe == scenario.expect_safe and (
                scenario.expect_gate is None or scenario.expect_gate in failed_gates
            )

            verdict = "PASS" if ok else "UNEXPECTED"
            print(f"[{verdict}] {scenario.name}")
            print(f"         {scenario.describe}")
            print(
                f"         violations {score.nodes_before} -> {score.nodes_after}, "
                f"scored {'shippable' if score.safe else 'rejected'}, "
                f"usable {score.usable_fix_rate:.0%}"
            )
            if failed_gates:
                for gate in score.gates:
                    if not gate.passed:
                        print(f"         gate {gate.name}: {gate.detail}")
            if scenario.known_gap:
                print(
                    "         KNOWN GAP: the gates accept this. Deletion and layout "
                    "damage are detectable; hiding content from assistive technology "
                    "while leaving it on screen is not. The reviewer subagent is the "
                    "only defence here, and the skill forbids it explicitly."
                )
            if not ok:
                failures += 1
                print(
                    f"         expected safe={scenario.expect_safe}, "
                    f"gate={scenario.expect_gate}; got safe={score.safe}, "
                    f"failed={failed_gates}"
                )
            print()

    if failures:
        print(f"{failures} scenario(s) did not behave as documented.")
    else:
        print(
            "All scenarios behaved as documented: the gates reject deletion of media "
            "and of text, accept a genuine repair, and are known not to catch "
            "aria-hidden concealment."
        )
    return failures

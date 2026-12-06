"""Step 6: iteration helpers. Prompt edits themselves are done by hand, as new version files.

Phase A (judge): show the worst-agreement dimension and the disagreeing items.
Phase B (generator): rank segments by overall pass rate, show worst segment x worst dimension.
Both: append an entry to iteration-log.md (change, hypothesis, result, decision, next step),
and compute improvement = (baseline_fail - corrected_fail) / baseline_fail.
"""

from __future__ import annotations


def improvement(baseline_failure_rate: float, corrected_failure_rate: float) -> float:
    if baseline_failure_rate <= 0:
        raise ValueError("baseline failure rate must be > 0")
    return (baseline_failure_rate - corrected_failure_rate) / baseline_failure_rate


def phase_a(run: str, judge_version: str) -> None:
    raise NotImplementedError("Step 6 Phase A: judge calibration report")


def phase_b(run: str, judge_version: str) -> None:
    raise NotImplementedError("Step 6 Phase B: worst segment x dimension")

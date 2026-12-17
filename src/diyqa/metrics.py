"""Step 5 metrics: pass rates per dimension, human/judge agreement, and fails caught."""

from __future__ import annotations

from diyqa.schemas import DIMENSIONS, LabelRecord


def agreement(human: list[LabelRecord], judge: list[LabelRecord]) -> dict[str, float]:
    """For items labelled by both, return {dimension: share where the two labels match}.

    Pair labels by trace_id: the lists are in different orders, and the judge labelled items
    the human didn't. Raise ValueError if no item is shared.
    """
    judge_by_id = {label.trace_id: label for label in judge}

    matches = dict.fromkeys(DIMENSIONS, 0)
    num_shared = 0
    for human_label in human:
        judge_label = judge_by_id.get(human_label.trace_id)
        if judge_label is None:
            continue
        num_shared += 1
        for dimension in DIMENSIONS:
            matches[dimension] += getattr(human_label, dimension) == getattr(judge_label, dimension)

    if num_shared == 0:
        raise ValueError("no trace_id labelled by both the human and the judge")

    return {dimension: count / num_shared for dimension, count in matches.items()}


def pass_rates(labels: list[LabelRecord]) -> dict[str, float]:
    """labels: a list of LabelRecord (each has the 6 dimensions as 0/1 and overall_pass).
    Return {dimension: share passing, ..., "overall": share passing all six}; shares 0-1.
    Raise ValueError for an empty list."""
    if not labels:
        raise ValueError("no labels to compute a pass rate from")

    result: dict[str, float] = dict.fromkeys([*DIMENSIONS, "overall"], 0)
    num_records = len(labels)
    for label in labels:
        for dimension in DIMENSIONS:
            result[dimension] += getattr(label, dimension)
        result["overall"] += label.overall_pass

    return {key: count / num_records for key, count in result.items()}


def catch_counts(human: list[LabelRecord], judge: list[LabelRecord]) -> dict[str, dict[str, int]]:
    """For items labelled by both, count per dimension how the judge handles each human label.

    Returns {dimension: {"fails": human fails, "caught": of those, judge fails too,
    "passes": human passes, "kept": of those, judge passes too}}. Agreement alone can look
    good when the human passes most items: a judge that passes everything agrees on all of
    them but catches none of the fails.
    """
    judge_by_id = {label.trace_id: label for label in judge}

    counts = {d: {"fails": 0, "caught": 0, "passes": 0, "kept": 0} for d in DIMENSIONS}
    for human_label in human:
        judge_label = judge_by_id.get(human_label.trace_id)
        if judge_label is None:
            continue
        for dimension in DIMENSIONS:
            human_score = getattr(human_label, dimension)
            same = human_score == getattr(judge_label, dimension)
            if human_score == 0:
                counts[dimension]["fails"] += 1
                counts[dimension]["caught"] += same
            else:
                counts[dimension]["passes"] += 1
                counts[dimension]["kept"] += same
    return counts

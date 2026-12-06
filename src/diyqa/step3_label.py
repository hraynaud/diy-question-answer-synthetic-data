"""Step 3: human labeling CLI.

Shows each gated item, asks y/n for the 6 dimensions, appends a LabelRecord
(labeler="human") to step3_human_labels.jsonl. Resumable: skips items already labeled.
Label at least 20 items; label BEFORE looking at the judge's scores.

TODO: decide the holdout split here (e.g. 30% of human-labeled items, fixed seed) so Phase A
reports agreement on items the judge prompt was not tuned on.
"""

from __future__ import annotations


def run(run: str, limit: int = 20) -> None:
    raise NotImplementedError("Step 3: human labeling CLI")

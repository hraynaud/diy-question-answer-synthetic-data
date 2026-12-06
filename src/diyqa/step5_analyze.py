"""Step 5: analysis and charts.

Joins Steps 1-4 into traces.jsonl, then computes per segment (category, prompt variant):
per-dim pass rate (human and judge), per-dim agreement, overall pass rate.
Writes step5_metrics.json and PNGs in visualizations/:
- per-dimension pass rate (before/after)
- segment heatmap (segments x 6 dims; sequential colors)
- human vs LLM agreement per dim (diverging colors)
- category distribution vs benchmark
- before/after paired bars per dim
"""

from __future__ import annotations


def run(run: str, judge_version: str, compare_to: str | None = None) -> None:
    raise NotImplementedError("Step 5: analysis")

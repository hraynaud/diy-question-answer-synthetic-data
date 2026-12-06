"""Step 4: LLM-as-Judge.

Different prompt and lower temperature than the generator; structured output (DimScores).
Appends LabelRecord (labeler="llm_judge", judge_prompt_version) per gated item to
step4_judge_labels.jsonl. Re-runnable on the same items with a new judge version (Phase A).
"""

from __future__ import annotations


def run(run: str, judge_version: str) -> None:
    raise NotImplementedError("Step 4: LLM judge")

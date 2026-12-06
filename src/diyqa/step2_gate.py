"""Step 2: data-quality gate (first pass, before any labeling).

Per item (drop on fail): Pydantic schema check, then cheap pre-checks per dimension.
Per batch (regenerate on fail): dedup, and each category >= SETTINGS.min_category_share.
Writes step2_gate.jsonl (GateResult per item) and step2_report.json (GateReport).

TODO:
- dedup by normalized question first; embeddings later if needed
- compare category shares with the Hugging Face benchmark (load it once, cache counts)
"""

from __future__ import annotations

# Cheap filters. Not the full evaluation: the judge does that in Step 4.
GENERIC_SAFETY_PHRASES = ("be careful", "use caution", "stay safe", "be safe")  # D2
GENERIC_TIP_PHRASES = ("good luck", "take your time", "you've got this")  # D6
PRO_TOOL_MARKERS = ("professional-grade", "trade-only", "industrial")  # D3
MIN_SAFETY_CHARS = 80  # D2
MIN_TIP_CHARS = 30  # D6


def precheck(item_json: dict) -> dict[str, bool]:
    """Return check name -> passed, including 'schema'. One entry per check, for the report."""
    raise NotImplementedError("Step 2: per-item checks")


def run(run: str) -> None:
    raise NotImplementedError("Step 2: gate")

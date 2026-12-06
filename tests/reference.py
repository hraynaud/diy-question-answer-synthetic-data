"""Working versions of the owner's exercise functions, for testing the plumbing only.

SPOILER: the notebook and src/ never import this file. Don't read it if you want to solve
the exercises yourself.
"""

from __future__ import annotations

import re

from diyqa.schemas import QAItem

GENERIC_SAFETY = ("be careful", "use caution", "stay safe", "be safe")
GENERIC_TIPS = ("good luck", "take your time", "you've got this", "be patient")
PRO_TOOLS = ("professional-grade", "trade-only", "industrial")


def precheck(item: QAItem) -> dict[str, bool]:
    safety = item.safety_info.lower()
    return {
        "d1_answer_length": len(item.answer) >= 100,
        "d2_safety_length": len(item.safety_info) >= 80,
        "d2_safety_not_generic": not any(p in safety for p in GENERIC_SAFETY),
        "d3_no_pro_tools": not any(p in t.lower() for t in item.tools_required for p in PRO_TOOLS),
        "d4_steps_present": len(item.steps) >= 3,
        "d5_problem_named": bool(item.equipment_problem.strip()),
        "d6_tips_not_generic": not any(p in t.lower() for t in item.tips for p in GENERIC_TIPS),
        "d6_tips_length": all(len(t) >= 30 for t in item.tips),
    }


def normalize_question(q: str) -> str:
    return " ".join(re.sub(r"[^a-z0-9 ]", " ", q.lower()).split())


DIMS = (
    "answer_completeness",
    "safety_specificity",
    "tool_realism",
    "scope_appropriateness",
    "context_clarity",
    "tip_usefulness",
)


def pass_rates(labels):
    if not labels:
        raise ValueError("no labels")
    n = len(labels)
    out = {d: sum(getattr(r, d) for r in labels) / n for d in DIMS}
    out["overall"] = sum(r.overall_pass for r in labels) / n
    return out


def agreement(human, judge):
    j = {r.trace_id: r for r in judge}
    pairs = [(h, j[h.trace_id]) for h in human if h.trace_id in j]
    if not pairs:
        raise ValueError("no shared trace_ids")
    return {d: sum(getattr(h, d) == getattr(k, d) for h, k in pairs) / len(pairs) for d in DIMS}

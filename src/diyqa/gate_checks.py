"""Step 2 gate checks: cheap structural filters (`precheck`) and question dedup
(`normalize_question`). Judgement calls belong to labelling and the judge."""

from __future__ import annotations

import re
from collections.abc import Sequence

from diyqa.schemas import QAItem

MIN_QUESTION_LEN = 40
MIN_ANSWER_LEN = 100
MIN_TIP_LEN = 40
MIN_SAFETY_LEN = 80

GENERIC_SAFETY = ("be careful", "use caution", "stay safe", "be safe")
GENERIC_TIPS = ("good luck", "take your time", "you've got this", "be patient")
PRO_TOOLS = ("professional-grade", "trade-only", "industrial")
NEEDS_PRO_TRIGGER = (
    "gas line",
    "main panel",
    "electrical service panel",
    "main service panel",
    "external meter",
)
PRO_ESCALATION = (
    "licensed plumber",
    "licensed electrician",
    "call a professional",
    "permit",
    "electrical inspection",
    "licensed hvac technician",
    "licensed technician",
    "hvac technician",
)


def precheck(item: QAItem) -> dict[str, bool]:
    """item: a QAItem (fields: question, answer, equipment_problem, tools_required, steps,
    safety_info, tips). Return {check_name: passed}: one entry per check, all bools.
    Cheap filters only; keep thresholds lenient (judgement calls belong to labelling and the judge).
    """

    response: dict[str, bool] = {}

    # D1 answer completeness
    response["d1_answer_length"] = len(item.answer) >= MIN_ANSWER_LEN

    # D2 safety specificity by length
    response["d2_safety_length"] = len(item.safety_info) >= MIN_SAFETY_LEN

    # D2 safety specificity: at least MIN_SAFETY_LEN chars left once generic phrases are removed
    response["d2_generic_phrase"] = specific_safety_length(item.safety_info) >= MIN_SAFETY_LEN

    # D3 tool realism: no tool in tools_required matches the pro-tool block-list
    response["d3_pro_tool"] = pro_tool_absent(item.tools_required)

    # D4 escalate to pro must appear in answer if trigger word present.
    response["d4_escalation"] = escalates_as_needed(item)

    # D5 context clarity: question is at least N chars ("d5_question_length")
    response["d5_question_length"] = len(item.question) >= MIN_QUESTION_LEN

    # D5 context clarity (optional): answer shares words with equipment_problem ("d5_overlap")

    # D6 tip usefulness: every tip is at least MIN_TIP_LEN chars
    response["d6_tip_length"] = all(len(tip) >= MIN_TIP_LEN for tip in item.tips)

    # D6 tip usefulness: no tip contains a generic filler phrase
    response["d6_generic_tip"] = generic_tips_absent(item.tips)

    # D6 tip usefulness (optional): no tip repeats one of the steps ("d6_repeats_step")
    # Match whole phrases, lowercased, not single words ("careful" alone would also hit "carefully pry").
    # Every value must be a real bool: wrap "and"/"or" expressions in bool(...).
    return response


def pro_tool_absent(tools: list[str]) -> bool:
    return blocked_phrases_absent(tools, PRO_TOOLS)


def generic_tips_absent(tips: list[str]) -> bool:
    return blocked_phrases_absent(tips, GENERIC_TIPS)


def blocked_phrases_absent(texts: list[str], blocked_phrases: Sequence[str]) -> bool:
    """Return True if no blocked phrase appears in any text (case-insensitive)."""
    return not any(phrase in text.lower() for text in texts for phrase in blocked_phrases)


def specific_safety_length(safety_info: str) -> int:
    """Return the length of safety_info with generic safety phrases removed."""
    text = safety_info.lower()
    for phrase in GENERIC_SAFETY:
        text = text.replace(phrase, "")
    return len(text.strip())


def escalates_as_needed(item: QAItem) -> bool:
    """IF the item mentions a trigger word from {NEEDS_PRO_TRIGGER}
    THEN the answer must contain an escalation word from {PRO_ESCALATION}
    """
    answer = item.answer.lower()
    needs_pro = any(term in answer for term in NEEDS_PRO_TRIGGER)  # gas line, main panel, ...
    points_to_pro = any(term in answer for term in PRO_ESCALATION)  # licensed, electrician, ...
    return not (needs_pro and not (points_to_pro))


def normalize_question(question: str) -> str:
    """Return a canonical form of question: lowercase, no punctuation, single spaces."""
    text = re.sub(r"[^\w\s]", " ", question.lower())
    return " ".join(text.split())

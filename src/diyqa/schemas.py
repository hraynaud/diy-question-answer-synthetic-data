"""Pydantic models for every record the pipeline writes.

The Q&A item and the 6-dim label record follow the project description exactly.
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


def now_utc() -> datetime:
    return datetime.now(UTC)


class Category(StrEnum):
    APPLIANCE = "appliance"
    PLUMBING = "plumbing"
    ELECTRICAL = "electrical"
    HVAC = "hvac"
    GENERAL = "general"


DIMENSIONS: tuple[str, ...] = (
    "answer_completeness",  # D1
    "safety_specificity",  # D2
    "tool_realism",  # D3
    "scope_appropriateness",  # D4
    "context_clarity",  # D5
    "tip_usefulness",  # D6
)


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


# ---------- Step 1: the generated item ----------


class QAItem(_Strict):
    """The 7-field schema. Validation rules are enforced here (the Step 2 schema check)."""

    question: str = Field(min_length=1)
    answer: str = Field(min_length=1)
    equipment_problem: str = Field(min_length=1)
    tools_required: list[str] = Field(min_length=1)
    steps: list[str] = Field(min_length=3)
    safety_info: str = Field(min_length=1)
    tips: list[str] = Field(min_length=1)

    @field_validator("question", "answer", "equipment_problem", "safety_info")
    @classmethod
    def _not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("must not be blank")
        return v


class GenerationRecord(_Strict):
    """Step 1 log line: one per generation attempt, valid or not."""

    trace_id: str
    run: str
    prompt_variant: str
    category: Category
    topic: str | None = None  # the repair topic, when the prompt version takes one
    model: str
    timestamp: datetime = Field(default_factory=now_utc)
    raw_response: str
    item: QAItem | None = None  # None when the LLM output never validated
    error: str | None = None
    reasks: int = 0  # answers Instructor rejected before the valid one (0 in older runs)


# ---------- Step 2: the gate ----------


class GateResult(_Strict):
    """Per-item Step 2 result. `checks` maps check name -> passed."""

    trace_id: str
    checks: dict[str, bool]
    duplicate_of: str | None = None

    @property
    def passed(self) -> bool:
        return all(self.checks.values()) and self.duplicate_of is None


class GateReport(_Strict):
    """Batch-level Step 2 report."""

    run: str
    total: int
    passed: int
    dropped_per_check: dict[str, int]
    duplicates_removed: int
    category_counts: dict[Category, int]
    category_shares: dict[Category, float]
    min_share: float
    distribution_ok: bool


# ---------- Steps 3 and 4: labels ----------


class DimScores(_Strict):
    """The 6 binary dimensions. Also the LLM judge's response model."""

    answer_completeness: Literal[0, 1]
    safety_specificity: Literal[0, 1]
    tool_realism: Literal[0, 1]
    scope_appropriateness: Literal[0, 1]
    context_clarity: Literal[0, 1]
    tip_usefulness: Literal[0, 1]

    def as_dict(self) -> dict[str, int]:
        return {d: getattr(self, d) for d in DIMENSIONS}


class FailReason(_Strict):
    """Why the judge failed one dimension, in a sentence."""

    dimension: Literal[
        "answer_completeness",
        "safety_specificity",
        "tool_realism",
        "scope_appropriateness",
        "context_clarity",
        "tip_usefulness",
    ]
    reason: str


class JudgeVerdict(DimScores):
    """The judge's response model when its prompt asks for reasons: the scores plus one
    reason for each failed dimension, and none for a passing one."""

    reasons: list[FailReason]

    @model_validator(mode="after")
    def _one_reason_per_fail(self) -> JudgeVerdict:
        failed = [d for d in DIMENSIONS if getattr(self, d) == 0]
        given = [r.dimension for r in self.reasons]
        missing = [d for d in failed if d not in given]
        if missing:
            raise ValueError(f"give a reason for each failed dimension; missing {missing}")
        extra = [d for d in given if d not in failed or given.count(d) > 1]
        if extra:
            raise ValueError(f"give one reason per failed dimension only; unexpected {extra}")
        return self

    def reasons_by_dimension(self) -> dict[str, str]:
        return {r.dimension: r.reason for r in self.reasons}


class LabelRecord(DimScores):
    """Same shape for the human (Step 3) and the LLM judge (Step 4)."""

    trace_id: str
    labeler: Literal["human", "llm_judge"]
    judge_prompt_version: str | None = None
    split: Literal["tune", "holdout"] | None = None  # human labels only
    reasons: dict[str, str] | None = None  # judge labels from a prompt with ask_reasons
    overall_pass: bool
    timestamp: datetime = Field(default_factory=now_utc)

    @model_validator(mode="before")
    @classmethod
    def _fill_overall(cls, data: dict) -> dict:
        if isinstance(data, dict) and "overall_pass" not in data:
            data = {**data, "overall_pass": all(data.get(d) == 1 for d in DIMENSIONS)}
        return data

    @model_validator(mode="after")
    def _check(self) -> LabelRecord:
        if self.overall_pass != all(v == 1 for v in self.as_dict().values()):
            raise ValueError("overall_pass must equal 'all 6 dimensions pass'")
        if self.labeler == "llm_judge" and not self.judge_prompt_version:
            raise ValueError("llm_judge labels need judge_prompt_version")
        return self


# ---------- Cross-cutting: per-item trace ----------


class TraceRecord(_Strict):
    """One item's history across Steps 1-4, assembled for auditing and Step 5."""

    trace_id: str
    run: str
    category: Category
    prompt_variant: str
    generator_model: str
    generated_at: datetime
    gate: GateResult | None = None
    human: LabelRecord | None = None
    judge: LabelRecord | None = None
    agreement: dict[str, bool] | None = None  # per dim: human == judge

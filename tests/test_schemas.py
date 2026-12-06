import pytest
from pydantic import ValidationError

from diyqa.prompts import load
from diyqa.schemas import DIMENSIONS, LabelRecord, QAItem
from diyqa.step6_iterate import improvement

GOOD = {
    "question": "My ceiling light flickers. How can I fix it?",
    "answer": "Tools: ... 1. ... Safety warning: ...",
    "equipment_problem": "Ceiling light fixture flickering",
    "tools_required": ["voltage tester"],
    "steps": ["a", "b", "c"],
    "safety_info": "Turn off the breaker before touching fixture wiring.",
    "tips": ["If it flickers when the AC starts, call an electrician."],
}


def test_valid_item():
    assert QAItem.model_validate(GOOD).steps == ["a", "b", "c"]


@pytest.mark.parametrize(
    "change",
    [
        {"steps": ["a", "b"]},
        {"tools_required": []},
        {"tips": []},
        {"safety_info": "   "},
        {"question": ""},
        {"extra_field": "x"},
    ],
)
def test_invalid_item(change):
    with pytest.raises(ValidationError):
        QAItem.model_validate({**GOOD, **change})


def test_missing_field():
    data = dict(GOOD)
    del data["tips"]
    with pytest.raises(ValidationError):
        QAItem.model_validate(data)


def _scores(**over):
    return {d: 1 for d in DIMENSIONS} | over


def test_label_overall_pass_is_derived():
    rec = LabelRecord.model_validate({"trace_id": "t1", "labeler": "human", **_scores()})
    assert rec.overall_pass is True
    rec = LabelRecord.model_validate(
        {"trace_id": "t1", "labeler": "human", **_scores(tip_usefulness=0)}
    )
    assert rec.overall_pass is False


def test_label_rejects_inconsistent_overall():
    with pytest.raises(ValidationError):
        LabelRecord.model_validate(
            {"trace_id": "t1", "labeler": "human", "overall_pass": True, **_scores(tool_realism=0)}
        )


def test_judge_label_needs_prompt_version():
    with pytest.raises(ValidationError):
        LabelRecord.model_validate({"trace_id": "t1", "labeler": "llm_judge", **_scores()})


def test_improvement_ratio():
    assert improvement(0.32, 0.04) == pytest.approx(0.875)


def test_prompt_templates_load():
    gen = load("generator", "v1-baseline")
    assert "{category}" in gen.user
    assert "{item_json}" in load("judge", "v1").user


def test_human_label_split_optional():
    rec = LabelRecord.model_validate({"trace_id": "t", "labeler": "human", **_scores()})
    assert rec.split is None
    rec = LabelRecord.model_validate(
        {"trace_id": "t", "labeler": "human", "split": "holdout", **_scores()}
    )
    assert rec.split == "holdout"


def test_label_split_rejects_other_values():
    with pytest.raises(ValidationError):
        LabelRecord.model_validate(
            {"trace_id": "t", "labeler": "human", "split": "train", **_scores()}
        )


def test_run_paths_judge_file_per_version():
    from diyqa.config import RunPaths

    assert RunPaths("r").judge("v2").name == "step4_judge_labels.v2.jsonl"


def test_require_names_missing_file(tmp_path):
    from diyqa.config import RunPaths

    missing = tmp_path / "nope.jsonl"
    with pytest.raises(FileNotFoundError, match="nope.jsonl"):
        RunPaths("r").require(missing)

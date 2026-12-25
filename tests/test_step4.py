from dataclasses import replace

import pytest
from fakes import FakeClient
from helpers import make_gated_run

from diyqa import config
from diyqa.config import SETTINGS, RunPaths
from diyqa.schemas import DIMENSIONS, DimScores, FailReason, JudgeVerdict
from diyqa.step4_judge import judge, load_judge

S = replace(SETTINGS, request_delay_s=0.0, max_attempts=1)
PASS = DimScores(**{d: 1 for d in DIMENSIONS})


@pytest.fixture(autouse=True)
def runs_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "RUNS_DIR", tmp_path)


def test_labels_every_passed_item():
    make_gated_run("r", 3, S)
    summary = judge("r", "v1", FakeClient([PASS] * 3), "jm", S)
    assert summary.judged == 3 and summary.failed == []
    labels = load_judge("r", "v1")
    assert {r.trace_id for r in labels} == {"r-001", "r-002", "r-003"}
    assert all(r.labeler == "llm_judge" and r.judge_prompt_version == "v1" for r in labels)


def test_file_per_version(tmp_path, monkeypatch):
    import shutil

    from diyqa import prompts

    pdir = tmp_path / "prompts"
    shutil.copytree(config.PROMPTS_DIR / "generator", pdir / "generator")
    (pdir / "judge").mkdir(parents=True)
    for v in ("v1", "v2"):
        shutil.copy(config.PROMPTS_DIR / "judge" / "v1.yaml", pdir / "judge" / f"{v}.yaml")
    monkeypatch.setattr(prompts, "PROMPTS_DIR", pdir)
    make_gated_run("r", 2, S)
    judge("r", "v1", FakeClient([PASS] * 2), "jm", S)
    judge("r", "v2", FakeClient([PASS] * 2), "jm", S)
    assert RunPaths("r").judge("v1").exists() and RunPaths("r").judge("v2").exists()
    for v in ("v1", "v2"):
        labels = load_judge("r", v)
        assert len(labels) == 2
        assert {r.judge_prompt_version for r in labels} == {v}


def test_resume_skips_existing():
    make_gated_run("r", 3, S)
    first = judge("r", "v1", FakeClient([PASS, RuntimeError("down"), PASS]), "jm", S)
    assert first.failed == ["r-002"]
    second = judge("r", "v1", FakeClient([PASS]), "jm", S)
    assert second.judged == 1 and second.skipped_existing == 2
    ids = [r.trace_id for r in load_judge("r", "v1")]
    assert sorted(ids) == ["r-001", "r-002", "r-003"]
    assert len(ids) == len(set(ids))


def test_judge_uses_judge_effort():
    make_gated_run("r", 1, S)
    client = FakeClient([PASS])
    judge("r", "v1", client, "jm", S)
    assert client.calls[0]["output_config"] == {"effort": S.judge_effort}
    assert "temperature" not in client.calls[0]


def test_item_sent_to_judge():
    make_gated_run("r", 1, S)
    client = FakeClient([PASS])
    judge("r", "v1", client, "jm", S)
    user = next(m for m in client.calls[0]["messages"] if m["role"] == "user")["content"]
    assert "How do I fix problem number 0?" in user


def test_judge_before_gate_names_missing_file():
    with pytest.raises(FileNotFoundError, match="step2_gate"):
        judge("r", "v1", FakeClient([]), "jm", S)


def test_load_judge_missing_version_names_file():
    make_gated_run("r", 1, S)
    with pytest.raises(FileNotFoundError, match="v9"):
        load_judge("r", "v9")


def test_summary_counts_reasks():
    make_gated_run("r", 3, S)
    summary = judge("r", "v1", FakeClient([PASS] * 3, reasks=[1, 0, 2]), "fake", S)
    assert summary.reasks == 3


def _judge_prompts(tmp_path, monkeypatch, extra: str = "") -> None:
    """A prompts dir whose judge v1 is the real v1 plus `extra` YAML lines."""
    import shutil

    from diyqa import prompts

    pdir = tmp_path / "prompts"
    shutil.copytree(config.PROMPTS_DIR / "generator", pdir / "generator")
    (pdir / "judge").mkdir(parents=True)
    text = (config.PROMPTS_DIR / "judge" / "v1.yaml").read_text()
    (pdir / "judge" / "v1.yaml").write_text(text + extra)
    monkeypatch.setattr(prompts, "PROMPTS_DIR", pdir)


def _verdict(**fails: str) -> JudgeVerdict:
    scores = {d: 0 if d in fails else 1 for d in DIMENSIONS}
    reasons = [FailReason(dimension=d, reason=r) for d, r in fails.items()]
    return JudgeVerdict(**scores, reasons=reasons)


def test_verdict_needs_a_reason_for_each_failed_dimension():
    with pytest.raises(ValueError, match="tip_usefulness"):
        JudgeVerdict(**({d: 1 for d in DIMENSIONS} | {"tip_usefulness": 0}), reasons=[])


def test_verdict_rejects_a_reason_for_a_passing_dimension():
    reasons = [FailReason(dimension="tool_realism", reason="fine")]
    with pytest.raises(ValueError, match="tool_realism"):
        JudgeVerdict(**{d: 1 for d in DIMENSIONS}, reasons=reasons)


def test_prompt_asking_for_reasons_stores_them(tmp_path, monkeypatch):
    _judge_prompts(tmp_path, monkeypatch, extra="ask_reasons: true\n")
    make_gated_run("r", 1, S)
    client = FakeClient([_verdict(tip_usefulness="restates step 3")])

    judge("r", "v1", client, "jm", S)

    assert client.calls[0]["response_model"] is JudgeVerdict
    (label,) = load_judge("r", "v1")
    assert label.tip_usefulness == 0
    assert label.reasons == {"tip_usefulness": "restates step 3"}


def test_prompt_without_reasons_keeps_scores_only(tmp_path, monkeypatch):
    _judge_prompts(tmp_path, monkeypatch)
    make_gated_run("r", 1, S)
    client = FakeClient([PASS])

    judge("r", "v1", client, "jm", S)

    assert client.calls[0]["response_model"] is DimScores
    (label,) = load_judge("r", "v1")
    assert label.reasons is None


def test_judge_model_defaults_to_settings(tmp_path, monkeypatch):
    from diyqa.step4_judge import judge_model_for

    _judge_prompts(tmp_path, monkeypatch)
    assert judge_model_for("v1", S) == S.judge_model


def test_prompt_can_pin_its_own_judge_model(tmp_path, monkeypatch):
    from diyqa.step4_judge import judge_model_for

    _judge_prompts(tmp_path, monkeypatch, extra="model: anthropic/claude-opus-5-5\n")
    assert judge_model_for("v1", S) == "anthropic/claude-opus-5-5"


def test_v11_opus_is_v11_on_opus():
    from diyqa import prompts
    from diyqa.step4_judge import judge_model_for

    v11, opus = prompts.load("judge", "v11"), prompts.load("judge", "v11-opus")
    assert (opus.system, opus.user, opus.ask_reasons) == (v11.system, v11.user, v11.ask_reasons)
    assert judge_model_for("v11-opus") == "anthropic/claude-opus-5-5"
    assert judge_model_for("v11-opus") != SETTINGS.generator_model

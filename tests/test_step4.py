from dataclasses import replace

import pytest
from fakes import FakeClient
from helpers import make_gated_run

from diyqa import config
from diyqa.config import SETTINGS, RunPaths
from diyqa.schemas import DIMENSIONS, DimScores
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

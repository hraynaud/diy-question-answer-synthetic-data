"""`diyqa <command>` runs each step from the files the previous step wrote. No network."""

from dataclasses import replace

import pytest
from fakes import FakeClient
from helpers import item, make_gated_run

from diyqa import cli, config, jsonl, step3_label, step4_judge, step5_analyze, step6_iterate
from diyqa.config import SETTINGS, RunPaths
from diyqa.schemas import DIMENSIONS, DimScores, LabelRecord
from diyqa.step1_generate import GenerationJob, generate
from diyqa.step3_label import split_for
from diyqa.step4_judge import judge, load_judge

S = replace(SETTINGS, request_delay_s=0.0, max_attempts=1)
ALL = {d: 1 for d in DIMENSIONS}


@pytest.fixture(autouse=True)
def tmp_dirs(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "RUNS_DIR", tmp_path / "runs")
    monkeypatch.setattr(config, "VIZ_DIR", tmp_path / "viz")


def _judged_run(run: str, n: int = 10) -> None:
    """n gated items, judged (D2 fails on every fifth), all labelled by hand as passing."""
    make_gated_run(run, n, S)
    scores = [
        DimScores(**(ALL | ({"safety_specificity": 0} if i % 5 == 2 else {}))) for i in range(n)
    ]
    judge(run, "v1", FakeClient(scores), "jm", S)
    for i in range(1, n + 1):
        trace_id = f"{run}-{i:03d}"
        record = LabelRecord(trace_id=trace_id, labeler="human", split=split_for(trace_id), **ALL)
        jsonl.append(RunPaths(run).human, record)


def test_gate_uses_the_package_checks(capsys):
    questions = [f"How do I fix the leaking kitchen faucet in room number {i}?" for i in range(5)]
    items = [item(question=q) for q in questions]
    generate(GenerationJob.create("r", "v1-baseline", FakeClient(items), "m", S), 5)

    cli.main(["gate", "--run", "r"])

    assert RunPaths("r").gate_report.exists()
    assert "passed 5 of 5" in capsys.readouterr().out


def test_label_passes_the_target_and_split(monkeypatch):
    calls = []
    monkeypatch.setattr(
        step3_label,
        "label",
        lambda run, target, split=None: calls.append((run, target, split)),
    )

    cli.main(["label", "--run", "r", "--target", "5"])
    cli.main(["label", "--run", "r"])
    cli.main(["label", "--run", "r", "--target", "45", "--split", "holdout"])

    assert calls == [("r", 5, None), ("r", None, None), ("r", 45, "holdout")]


def test_judge_labels_the_gated_items(monkeypatch, capsys):
    make_gated_run("r", 1, S)
    monkeypatch.setattr(step4_judge, "client_for", lambda model: FakeClient([DimScores(**ALL)]))

    cli.main(["judge", "--run", "r", "--judge", "v1"])

    assert len(load_judge("r", "v1")) == 1
    assert "1 judged" in capsys.readouterr().out


def test_analyze_writes_metrics_and_charts(capsys):
    _judged_run("r")

    cli.main(["analyze", "--run", "r", "--judge", "v1"])

    assert RunPaths("r").metrics("v1").exists()
    charts = sorted(p.name for p in config.VIZ_DIR.iterdir())
    assert charts == [
        "r-distribution.png",
        "r-v1-agreement.png",
        "r-v1-pass-rates.png",
        "r-v1-segment-heatmap.png",
    ]
    out = capsys.readouterr().out
    assert "failure rate (judge): 20%" in out
    assert "safety_specificity" in out


def test_analyze_second_judge_version_keeps_first_versions_charts():
    _judged_run("r")
    judge("r", "v2", FakeClient([DimScores(**ALL)] * 10), "jm", S)

    cli.main(["analyze", "--run", "r", "--judge", "v1"])
    cli.main(["analyze", "--run", "r", "--judge", "v2"])

    charts = {p.name for p in config.VIZ_DIR.iterdir()}
    for version in ("v1", "v2"):
        assert RunPaths("r").metrics(version).exists()
        assert {
            f"r-{version}-agreement.png",
            f"r-{version}-pass-rates.png",
            f"r-{version}-segment-heatmap.png",
        } <= charts


def test_analyze_compare_to_reports_before_and_after(capsys):
    _judged_run("base")
    _judged_run("fix")

    cli.main(["analyze", "--run", "fix", "--judge", "v1", "--compare-to", "base"])

    assert (config.VIZ_DIR / "fix-v1-before-after.png").exists()
    assert "failure 20% -> 20%" in capsys.readouterr().out


def test_iterate_a_lists_worst_agreement_first(capsys):
    _judged_run("r")

    cli.main(["iterate", "a", "--run", "r", "--judge", "v1"])

    out = capsys.readouterr().out
    worst_line = out.splitlines()[-len(DIMENSIONS)]
    assert "safety_specificity" in worst_line


def test_iterate_b_lists_worst_segment_first(capsys):
    _judged_run("r")

    cli.main(["iterate", "b", "--run", "r", "--judge", "v1"])

    out = capsys.readouterr().out
    worst_line = out.splitlines()[-5]
    assert "category:" in worst_line and "safety_specificity" in worst_line


def test_judge_analyze_and_iterate_default_to_the_trusted_judge(monkeypatch):
    calls = []
    monkeypatch.setattr(step4_judge, "run", lambda run, version: calls.append(version))
    monkeypatch.setattr(step5_analyze, "run", lambda run, version: calls.append(version) or {})
    monkeypatch.setattr(step6_iterate, "phase_b", lambda run, version: calls.append(version))

    cli.main(["judge", "--run", "r"])
    cli.main(["analyze", "--run", "r"])
    cli.main(["iterate", "b", "--run", "r"])

    assert calls == [config.TRUSTED_JUDGE] * 3

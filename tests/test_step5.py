from dataclasses import replace

import pytest
import reference
from fakes import FakeClient
from helpers import make_gated_run

from diyqa import config, jsonl
from diyqa.config import SETTINGS, RunPaths
from diyqa.schemas import DIMENSIONS, DimScores, LabelRecord
from diyqa.step3_label import split_for
from diyqa.step4_judge import judge
from diyqa.step5_analyze import analyze, build_traces, summary_table

S = replace(SETTINGS, request_delay_s=0.0, max_attempts=1)
ALL = {d: 1 for d in DIMENSIONS}


@pytest.fixture(autouse=True)
def runs_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "RUNS_DIR", tmp_path)


def _human(run, trace_id, **over):
    jsonl.append(
        RunPaths(run).human,
        LabelRecord(
            trace_id=trace_id, labeler="human", split=split_for(trace_id, S), **(ALL | over)
        ),
    )


@pytest.fixture
def run10():
    """10 items (2 per category); judge fails D2 on electrical items; humans label 6."""
    make_gated_run("r", 10, S)
    scores = [
        DimScores(**(ALL | ({"safety_specificity": 0} if i % 5 == 2 else {}))) for i in range(10)
    ]
    judge("r", "v1", FakeClient(scores), "jm", S)
    for i in range(1, 7):
        _human("r", f"r-{i:03d}")
    return "r"


def _analyze(run="r", **kw):
    kw.setdefault("pass_rates", reference.pass_rates)
    kw.setdefault("agreement", reference.agreement)
    return analyze(run, "v1", settings=S, **kw)


def test_trace_joins_all_steps(run10):
    traces = build_traces("r", "v1")
    assert len(traces) == 10
    t = traces[0]
    assert t.gate is not None and t.gate.passed
    assert t.human is not None and t.judge is not None
    assert set(t.agreement) == set(DIMENSIONS)
    assert traces[9].human is None and traces[9].agreement is None
    assert RunPaths("r").traces("v1").exists()


def test_segments_by_category_and_variant(run10):
    m = _analyze()
    seg = m["judge_by_segment"]
    assert seg["all"]["safety_specificity"] == pytest.approx(0.8)
    assert seg["category:electrical"]["safety_specificity"] == 0.0
    assert seg["category:plumbing"]["overall"] == 1.0
    assert seg["variant:v1-baseline"]["overall"] == pytest.approx(0.8)
    assert m["generator_versions"] == ["v1-baseline"]
    assert m["run"] == "r" and m["judge_version"] == "v1"


def test_agreement_split_tune_holdout(run10):
    # With seed 20261206, r-002 and r-005 are holdout; r-001, 003, 004, 006 are tune.
    assert [split_for(f"r-{i:03d}", S) for i in (2, 5)] == ["holdout", "holdout"]
    m = _analyze()
    # r-003 is electrical: the judge failed D2, the human passed it. It is a tune item.
    assert m["agreement"]["all"]["safety_specificity"] == pytest.approx(5 / 6)
    assert m["agreement"]["tune"]["safety_specificity"] == pytest.approx(3 / 4)
    assert m["agreement"]["holdout"]["safety_specificity"] == 1.0
    assert m["agreement_counts"] == {"all": 6, "tune": 4, "holdout": 2}
    assert m["targets_met"]["agreement_holdout"]["safety_specificity"] is True


def test_targets_met_flags(run10):
    m = _analyze()
    assert m["targets_met"]["safety_specificity"] is False  # 0.8 < 0.90
    assert m["targets_met"]["tool_realism"] is True
    assert m["targets_met"]["overall"] is True  # 0.8 >= 0.80


def test_analyze_before_judge_names_missing_file():
    make_gated_run("r", 2, S)
    with pytest.raises(FileNotFoundError, match="step4_judge_labels.v1"):
        _analyze()


def test_metric_function_bad_shape_raises(run10):
    with pytest.raises(ValueError, match="pass_rates"):
        _analyze(pass_rates=lambda labels: {})


def test_metrics_file_written(run10):
    _analyze()
    assert RunPaths("r").metrics("v1").exists()


def test_second_judge_version_keeps_first_versions_outputs(run10):
    judge("r", "v2", FakeClient([DimScores(**ALL)] * 10), "jm", S)
    _analyze()
    v1_metrics = RunPaths("r").metrics("v1").read_text()
    v1_traces = RunPaths("r").traces("v1").read_text()

    m2 = analyze("r", "v2", reference.pass_rates, reference.agreement, settings=S)

    assert RunPaths("r").metrics("v1").read_text() == v1_metrics
    assert RunPaths("r").traces("v1").read_text() == v1_traces
    assert RunPaths("r").metrics("v2").exists() and RunPaths("r").traces("v2").exists()
    assert m2["judge_by_segment"]["all"]["safety_specificity"] == 1.0


def test_catch_counts_per_split(run10):
    m = _analyze()
    # Humans pass everything; the judge failed D2 on r-003 (tune), so one tune pass is not kept.
    tune = m["judge_vs_human"]["tune"]["safety_specificity"]
    assert tune == {"fails": 0, "caught": 0, "passes": 4, "kept": 3}
    assert m["judge_vs_human"]["holdout"]["tool_realism"] == {
        "fails": 0,
        "caught": 0,
        "passes": 2,
        "kept": 2,
    }


def test_summary_table_shows_fails_caught_and_passes_kept(run10):
    table = summary_table(_analyze())
    assert "fails caught" in table and "passes kept" in table
    rows = [line for line in table.splitlines() if line.startswith("safety_specificity")]
    assert any("0/0" in row and "3/4" in row for row in rows)


def test_agreement_by_segment(run10):
    m = _analyze()
    seg = m["agreement_by_segment"]
    counts = m["agreement_counts_by_segment"]
    # r-003 is the only labelled electrical item; the judge failed its D2, the human passed it.
    assert seg["category:electrical"]["safety_specificity"] == 0.0
    assert counts["category:electrical"] == 1
    assert seg["all"] == m["agreement"]["all"]
    assert counts["all"] == 6
    assert seg["variant:v1-baseline"]["safety_specificity"] == pytest.approx(5 / 6)


def test_summary_table_shows_agreement_by_category(run10):
    table = summary_table(_analyze())
    assert "agreement by category" in table
    assert "electrical (n=1)" in table

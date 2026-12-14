from dataclasses import replace

import pytest
import reference
from fakes import FakeClient
from helpers import item

from diyqa import config
from diyqa.config import SETTINGS
from diyqa.schemas import DIMENSIONS, DimScores
from diyqa.step6_iterate import (
    compare,
    failure_rate,
    log_iteration,
    rank_segments,
    rerun_auto,
    worst_agreement,
)

S = replace(SETTINGS, request_delay_s=0.0, max_attempts=1)


def _rates(overall, **dims):
    return dict.fromkeys(DIMENSIONS, 1.0) | dims | {"overall": overall}


def _metrics(run="r", overall=0.68, segs=None, holdout=None, human=None, judge_version="v2"):
    return {
        "run": run,
        "judge_version": judge_version,
        "judge_by_segment": {"all": _rates(overall)} | (segs or {}),
        "human_by_segment": {"all": human} if human else {},
        "agreement": {"all": None, "tune": None, "holdout": holdout},
    }


def test_worst_agreement_order():
    m = _metrics(
        holdout=dict.fromkeys(DIMENSIONS, 0.9) | {"context_clarity": 0.6, "tip_usefulness": 0.7}
    )
    order = worst_agreement(m)
    assert order[0] == ("context_clarity", 0.6)
    assert order[1] == ("tip_usefulness", 0.7)
    assert len(order) == 6


def test_worst_agreement_needs_holdout():
    with pytest.raises(ValueError, match="holdout"):
        worst_agreement(_metrics())


def test_rank_segments_lowest_first():
    segs = {
        "category:electrical": _rates(0.5, safety_specificity=0.55),
        "category:plumbing": _rates(0.9, tip_usefulness=0.9),
        "category:hvac": _rates(0.5, tool_realism=0.7),
        "variant:v1-baseline": _rates(0.1),
    }
    ranks = rank_segments(_metrics(segs=segs))
    assert [r.segment for r in ranks] == [
        "category:electrical",
        "category:hvac",
        "category:plumbing",
    ]
    assert ranks[0].worst_dim == "safety_specificity"
    assert ranks[0].worst_rate == pytest.approx(0.55)


def test_failure_rate():
    assert failure_rate(_metrics(overall=0.68)) == pytest.approx(0.32)


def test_compare_improvement():
    c = compare(_metrics("base", 0.68), _metrics("fix", 0.95))
    assert c["baseline_failure"] == pytest.approx(0.32)
    assert c["corrected_failure"] == pytest.approx(0.05)
    assert c["improvement"] == pytest.approx(0.84375)
    assert c["meets_target"] is True
    assert set(c["judge"]) == {*DIMENSIONS, "overall"}
    assert c["human"] is None


def test_compare_includes_human_when_both_have_labels():
    c = compare(_metrics("base", 0.6, human=_rates(0.5)), _metrics("fix", 0.95, human=_rates(0.9)))
    assert c["human"]["overall"] == {"before": 0.5, "after": 0.9}


def test_compare_reports_judge_versions():
    c = compare(_metrics("base", 0.68), _metrics("fix", 0.95))
    assert c["baseline_judge"] == c["corrected_judge"] == "v2"


def test_compare_refuses_different_judge_versions():
    # A different judge moves pass rates on its own; the ratio would not measure the generator.
    with pytest.raises(ValueError, match="v1.*v2"):
        compare(_metrics("base", 0.68, judge_version="v1"), _metrics("fix", 0.95))


# The header of iteration-log.md with no entries, so the real log's contents can't affect these tests.
EMPTY_LOG = """# Iteration log

| Iteration | Phase | Change | Min human/LLM agreement | Overall failure rate | Decision |
|---|---|---|---|---|---|
"""


def test_log_iteration_appends_block_and_row(tmp_path):
    path = tmp_path / "log.md"
    path.write_text(EMPTY_LOG)
    for n in (1, 3):
        log_iteration(
            n,
            "Add D5 examples",
            "A",
            "Added 3 examples",
            "D5 was 62%",
            "62%→86%",
            "Keep",
            "Phase B",
            0.86,
            0.32,
            path=path,
        )
    text = path.read_text()
    rows = [ln for ln in text.splitlines() if ln.startswith("| 3 |")]
    assert len(rows) == 1 and "86%" in rows[0] and "32%" in rows[0]
    assert text.index("| 1 |") < text.index("| 3 |") < text.index("### Iteration 1:")
    assert "### Iteration 3: Add D5 examples" in text
    assert "- **Hypothesis**: D5 was 62%" in text


def test_log_iteration_unknown_numbers_shown_as_dash(tmp_path):
    path = tmp_path / "log.md"
    path.write_text(EMPTY_LOG)
    log_iteration(1, "Baseline", "Baseline", "-", "-", "-", "Keep", "-", None, None, path=path)
    row = next(ln for ln in path.read_text().splitlines() if ln.startswith("| 1 |"))
    assert row.count("| - |") >= 1


def test_rerun_refuses_existing_run(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "RUNS_DIR", tmp_path)
    args = ("r", "v1-baseline", "v1", 5, reference.precheck, reference.normalize_question)
    ok = DimScores(**dict.fromkeys(DIMENSIONS, 1))
    items = [item(question=f"How do I fix problem {i}?") for i in range(5)]
    report = rerun_auto(*args, FakeClient(items), "gm", FakeClient([ok] * 5), "jm", settings=S)
    assert report.passed == 5
    with pytest.raises(ValueError, match="already"):
        rerun_auto(*args, FakeClient([]), "gm", FakeClient([]), "jm", settings=S)

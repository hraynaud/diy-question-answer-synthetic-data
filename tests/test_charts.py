import pytest

from diyqa import charts, config
from diyqa.schemas import DIMENSIONS

RATES = {d: 0.9 for d in DIMENSIONS} | {"overall": 0.8}
METRICS = {
    "run": "r",
    "judge_version": "v1",
    "judge_by_segment": {"all": RATES} | {f"category:{c}": RATES for c in config._CATEGORIES},
    "agreement": {
        "all": dict.fromkeys(DIMENSIONS, 0.85),
        "tune": None,
        "holdout": dict.fromkeys(DIMENSIONS, 0.75),
    },
    "gate": {"category_counts": dict.fromkeys(config._CATEGORIES, 11)},
}


@pytest.fixture(autouse=True)
def viz_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "VIZ_DIR", tmp_path)


def _ok(path):
    assert path.exists() and path.stat().st_size > 1000


def test_dimension_pass_rates():
    _ok(charts.dimension_pass_rates(METRICS))


def test_segment_heatmap():
    _ok(charts.segment_heatmap(METRICS))


def test_agreement_chart():
    _ok(charts.agreement_chart({"v1": METRICS, "v2": METRICS}))


def test_distribution_chart():
    _ok(charts.distribution_chart(METRICS))


def test_before_after():
    _ok(charts.before_after(METRICS, METRICS | {"run": "r2"}))

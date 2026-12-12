from dataclasses import replace

import pytest
import reference
from fakes import FakeClient
from helpers import item

from diyqa import config
from diyqa.config import SETTINGS
from diyqa.schemas import Category
from diyqa.step1_generate import GenerationJob, generate
from diyqa.step2_gate import passed_items, run_gate

S = replace(SETTINGS, request_delay_s=0.0, max_attempts=1)


@pytest.fixture(autouse=True)
def runs_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "RUNS_DIR", tmp_path)


def _items(n, **over):
    return [item(question=f"How do I fix problem number {i}?", **over) for i in range(n)]


def _gen(responses, cats=None):
    job = GenerationJob.create("r", "v1-baseline", FakeClient(responses), "m", S)
    generate(job, len(responses), cats)


def _gate(**kw):
    kw.setdefault("precheck", reference.precheck)
    return run_gate("r", normalize_question=reference.normalize_question, settings=S, **kw)


def test_schema_failure_counted():
    _gen([*_items(4), RuntimeError("bad")])
    report = _gate()
    assert report.dropped_per_check["schema"] == 1
    assert report.passed == 4
    assert report.total == 5


def test_precheck_failure_dropped():
    _gen([*_items(4), item(question="Q unique?", safety_info="Be careful.")])
    report = _gate()
    assert report.passed == 4
    assert report.dropped_per_check["d2_safety_length"] == 1


def test_duplicates_marked_after_first():
    _gen(
        [
            item(question="How do I fix a leaky faucet?"),
            item(question=" how do I fix a LEAKY faucet?? "),
        ]
    )
    report = _gate()
    assert report.duplicates_removed == 1
    ids = [r.trace_id for r in passed_items("r")]
    assert ids == ["r-001"]


def test_distribution_flags_short_category():
    cats = [c for c in Category for _ in range(5) if c != Category.HVAC] + [Category.HVAC]
    _gen(_items(len(cats)), cats)
    report = _gate()
    assert report.distribution_ok is False
    assert report.category_counts[Category.HVAC] == 1


def test_distribution_ok_when_balanced():
    _gen(_items(10))
    report = _gate()
    assert report.distribution_ok is True
    assert all(share == pytest.approx(0.2) for share in report.category_shares.values())


def test_precheck_bad_return_names_trace_id():
    _gen(_items(1))
    with pytest.raises(ValueError, match="r-001"):
        _gate(precheck=lambda it: {"x": "yes"})


def test_precheck_raising_names_trace_id():
    _gen(_items(1))

    def boom(it):
        raise KeyError("oops")

    with pytest.raises(ValueError, match="r-001"):
        _gate(precheck=boom)


def test_normalize_raising_names_trace_id():
    _gen(_items(1))

    def boom(q):
        raise AttributeError("oops")

    with pytest.raises(ValueError, match="r-001"):
        run_gate("r", reference.precheck, boom, S)


def test_normalize_must_return_str():
    _gen(_items(1))
    with pytest.raises(ValueError, match="r-001"):
        run_gate("r", reference.precheck, lambda q: None, S)


def test_passed_items_requires_gate_file():
    with pytest.raises(FileNotFoundError):
        passed_items("r")

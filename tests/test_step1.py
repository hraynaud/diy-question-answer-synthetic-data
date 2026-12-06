from collections import Counter
from dataclasses import replace

import pytest
from fakes import FakeClient
from helpers import item

from diyqa import config
from diyqa.config import SETTINGS
from diyqa.schemas import Category
from diyqa.step1_generate import CATEGORY_DESCRIPTIONS, generate, load_generated, top_up

S = replace(SETTINGS, request_delay_s=0.0, max_attempts=1)


@pytest.fixture(autouse=True)
def runs_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "RUNS_DIR", tmp_path)


def _gen(client, n, run="r", **kw):
    return generate(run, "v1-baseline", n, client, "fake-model", settings=S, **kw)


def test_round_robin_categories():
    recs = _gen(FakeClient([item()] * 10), 10)
    assert Counter(r.category for r in recs) == {c: 2 for c in Category}
    assert [r.category for r in recs[:5]] == list(Category)


def test_trace_ids_continue_across_calls():
    _gen(FakeClient([item()] * 3), 3)
    top_up("r", "v1-baseline", Category.HVAC, 2, FakeClient([item()] * 2), "fake-model", S)
    ids = [r.trace_id for r in load_generated("r")]
    assert ids == ["r-001", "r-002", "r-003", "r-004", "r-005"]


def test_top_up_uses_one_category():
    recs = top_up("r", "v1-baseline", Category.HVAC, 2, FakeClient([item()] * 2), "m", S)
    assert {r.category for r in recs} == {Category.HVAC}


def test_failed_item_recorded_and_run_continues():
    recs = _gen(FakeClient([item(), RuntimeError("bad"), item()]), 3)
    assert len(recs) == 3
    assert recs[1].item is None
    assert recs[1].error.startswith("RuntimeError")
    assert recs[0].item is not None and recs[2].item is not None
    assert len(load_generated("r")) == 3


def test_log_fields():
    rec = _gen(FakeClient([item()]), 1)[0]
    assert rec.prompt_variant == "v1-baseline"
    assert rec.category == Category.APPLIANCE
    assert rec.model == "fake-model"
    assert rec.timestamp is not None
    assert rec.raw_response


def test_prompt_rendered_with_category():
    client = FakeClient([item()])
    _gen(client, 1, categories=[Category.PLUMBING])
    user = next(m for m in client.calls[0]["messages"] if m["role"] == "user")["content"]
    assert CATEGORY_DESCRIPTIONS[Category.PLUMBING] in user
    assert client.calls[0]["output_config"] == {"effort": S.generator_effort}

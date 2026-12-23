from collections import Counter
from dataclasses import replace

import pytest
from fakes import FakeClient
from helpers import item

from diyqa import config
from diyqa.config import SETTINGS
from diyqa.schemas import Category
from diyqa.step1_generate import (
    CATEGORY_DESCRIPTIONS,
    CATEGORY_TOPICS,
    GenerationJob,
    generate,
    load_generated,
    top_up,
)

S = replace(SETTINGS, request_delay_s=0.0, max_attempts=1)


@pytest.fixture(autouse=True)
def runs_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "RUNS_DIR", tmp_path)


def _job(client, prompt_version="v1-baseline", run_name="r"):
    return GenerationJob.create(run_name, prompt_version, client, "fake-model", S)


def _gen(client, n, run="r", **kw):
    return generate(_job(client, run_name=run), n, **kw)


def test_round_robin_categories():
    recs = _gen(FakeClient([item()] * 10), 10)
    assert Counter(r.category for r in recs) == {c: 2 for c in Category}
    assert [r.category for r in recs[:5]] == list(Category)


def test_trace_ids_continue_across_calls():
    _gen(FakeClient([item()] * 3), 3)
    top_up(_job(FakeClient([item()] * 2)), Category.HVAC, 2)
    ids = [r.trace_id for r in load_generated("r")]
    assert ids == ["r-001", "r-002", "r-003", "r-004", "r-005"]


def test_top_up_uses_one_category():
    recs = top_up(_job(FakeClient([item()] * 2)), Category.HVAC, 2)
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


# ---------- topics (v1.1-baseline onward) ----------

TOPIC_PROMPT = "v1.1-baseline"


def _user_prompt(client, i):
    return next(m for m in client.calls[i]["messages"] if m["role"] == "user")["content"]


def test_topics_cover_every_category():
    assert set(CATEGORY_TOPICS) == set(Category)
    assert all(len(set(t)) == len(t) >= 12 for t in CATEGORY_TOPICS.values())


def test_topics_rotate_within_a_category():
    client = FakeClient([item()] * 3)
    recs = generate(_job(client, TOPIC_PROMPT), 3, [Category.ELECTRICAL])
    topics = CATEGORY_TOPICS[Category.ELECTRICAL]
    assert [r.topic for r in recs] == topics[:3]
    assert all(topics[i] in _user_prompt(client, i) for i in range(3))


def test_topics_advance_per_category_in_round_robin():
    recs = generate(_job(FakeClient([item()] * 10), TOPIC_PROMPT), 10)
    for cat in Category:
        assert [r.topic for r in recs if r.category == cat] == CATEGORY_TOPICS[cat][:2]


def test_top_up_continues_the_topic_rotation():
    generate(_job(FakeClient([item()] * 5), TOPIC_PROMPT), 5)
    recs = top_up(_job(FakeClient([item()] * 2), TOPIC_PROMPT), Category.HVAC, 2)
    assert [r.topic for r in recs] == CATEGORY_TOPICS[Category.HVAC][1:3]


def test_prompt_without_topic_records_no_topic():
    rec = _gen(FakeClient([item()]), 1)[0]
    assert rec.topic is None


def test_reasks_recorded_per_item():
    recs = _gen(FakeClient([item(), item()], reasks=[0, 3]), 2)
    assert [r.reasks for r in recs] == [0, 3]
    assert [r.reasks for r in load_generated("r")] == [0, 3]


# ---------- category notes (v8-category-notes onward) ----------


def test_category_notes_reach_only_their_category(tmp_path, monkeypatch):
    from diyqa import prompts

    gen_dir = tmp_path / "prompts" / "generator"
    gen_dir.mkdir(parents=True)
    (gen_dir / "notes.yaml").write_text(
        "system: SYS\n"
        "user: |\n"
        "  Repair: {category}.\n"
        "  {category_notes}\n"
        "category_notes:\n"
        "  plumbing: PLUMBING NOTE\n"
    )
    monkeypatch.setattr(prompts, "PROMPTS_DIR", tmp_path / "prompts")
    client = FakeClient([item()] * 2)
    generate(_job(client, "notes"), 2, [Category.PLUMBING, Category.HVAC])
    assert "PLUMBING NOTE" in _user_prompt(client, 0)
    assert "PLUMBING NOTE" not in _user_prompt(client, 1)


def test_prompt_without_category_notes_renders_unchanged():
    client = FakeClient([item()])
    generate(_job(client, TOPIC_PROMPT), 1, [Category.PLUMBING])
    assert "{category_notes}" not in _user_prompt(client, 0)

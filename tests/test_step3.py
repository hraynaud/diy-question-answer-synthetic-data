from dataclasses import replace

import pytest
from helpers import make_gated_run

from diyqa import config
from diyqa.config import SETTINGS
from diyqa.step3_label import label, labeling_order, load_human, split_for

S = replace(SETTINGS, request_delay_s=0.0, max_attempts=1)


@pytest.fixture(autouse=True)
def runs_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "RUNS_DIR", tmp_path)


def scripted(*answers):
    it = iter(answers)

    def ask(prompt):
        a = next(it)
        if isinstance(a, BaseException):
            raise a
        return a

    return ask


def test_split_is_stable_and_about_a_third():
    assert split_for("r-001", S) == split_for("r-001", S)
    splits = [split_for(f"r-{i:03d}", S) for i in range(1, 301)]
    share = splits.count("holdout") / len(splits)
    assert 0.25 <= share <= 0.42


def test_order_is_reproducible():
    make_gated_run("r", 10, S)
    a = [r.trace_id for r in labeling_order("r", S)]
    b = [r.trace_id for r in labeling_order("r", S)]
    assert a == b
    assert sorted(a) == [f"r-{i:03d}" for i in range(1, 11)]


def test_saves_six_answers():
    make_gated_run("r", 3, S)
    saved = label("r", scripted("y", "n", "y", "y", "y", "y"), target=1, settings=S)
    assert saved == 1
    (rec,) = load_human("r")
    assert rec.safety_specificity == 0
    assert rec.overall_pass is False
    assert rec.labeler == "human"
    assert rec.split == split_for(rec.trace_id, S)


def test_invalid_answer_asks_again():
    make_gated_run("r", 1, S)
    label("r", scripted("maybe", "y", "y", "y", "y", "y", "y"), target=1, settings=S)
    assert load_human("r")[0].answer_completeness == 1


def test_quit_mid_item_saves_nothing_and_resumes():
    make_gated_run("r", 3, S)
    first = labeling_order("r", S)[0].trace_id
    assert label("r", scripted("y", "y", "q"), target=3, settings=S) == 0
    assert load_human("r") == []
    label("r", scripted(*["y"] * 6, "q"), target=3, settings=S)
    assert [r.trace_id for r in load_human("r")] == [first]


def test_keyboard_interrupt_keeps_earlier_labels():
    make_gated_run("r", 3, S)
    saved = label("r", scripted(*["y"] * 6, "y", KeyboardInterrupt()), target=3, settings=S)
    assert saved == 1
    assert len(load_human("r")) == 1


def test_stops_at_target():
    make_gated_run("r", 5, S)
    label("r", scripted(*["y"] * 12), target=2, settings=S)
    assert len(load_human("r")) == 2
    assert label("r", scripted(), target=2, settings=S) == 0


def test_label_before_gate_names_missing_file():
    with pytest.raises(FileNotFoundError):
        label("r", scripted(), target=1, settings=S)

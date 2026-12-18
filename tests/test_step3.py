import inspect
import sys
from dataclasses import replace

import pytest
from helpers import make_gated_run

from diyqa import config
from diyqa.config import SETTINGS
from diyqa.step3_label import (
    label,
    labeling_order,
    load_human,
    review,
    review_dim,
    show_on_clear_screen,
    split_for,
)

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


def test_show_gets_one_item_at_a_time_with_progress():
    make_gated_run("r", 3, S)
    shown = []
    label("r", scripted(*["y"] * 12), target=2, settings=S, show=shown.append)
    order = [r.trace_id for r in labeling_order("r", S)]
    assert len(shown) == 2
    assert shown[0].startswith("[1/2]") and order[0] in shown[0] and order[1] not in shown[0]
    assert shown[1].startswith("[2/2]") and order[1] in shown[1]


def test_progress_counts_labels_from_earlier_sessions():
    make_gated_run("r", 3, S)
    label("r", scripted(*["y"] * 6), target=1, settings=S)
    shown = []
    label("r", scripted(*["y"] * 6), target=2, settings=S, show=shown.append)
    assert shown[0].startswith("[2/2]")


def test_review_changes_one_dim_and_keeps_the_rest():
    make_gated_run("r", 3, S)
    label("r", scripted(*["y"] * 12), target=2, settings=S)
    before = load_human("r")
    shown = []
    changed = review_dim("r", "safety_specificity", scripted("n", ""), show=shown.append)
    after = load_human("r")
    assert changed == 1
    assert [r.trace_id for r in after] == [r.trace_id for r in before]
    assert after[0].safety_specificity == 0 and after[0].overall_pass is False
    assert after[0].answer_completeness == 1 and after[0].split == before[0].split
    assert after[1] == before[1]
    assert shown[0].startswith("[1/2]") and before[0].trace_id in shown[0]
    assert "current: D2 pass" in shown[0]


def test_review_quit_keeps_changes_made_so_far():
    make_gated_run("r", 3, S)
    label("r", scripted(*["y"] * 12), target=2, settings=S)
    assert review_dim("r", "safety_specificity", scripted("n", "q"), show=lambda _: None) == 1
    assert [r.safety_specificity for r in load_human("r")] == [0, 1]


def test_review_rejects_unknown_dim():
    with pytest.raises(ValueError):
        review_dim("r", "safety", scripted())


def test_review_asks_every_dim_and_saves_per_item():
    make_gated_run("r", 3, S)
    label("r", scripted(*["y"] * 12), target=2, settings=S)
    before = load_human("r")
    shown = []
    # item 1: change D1 and D6, keep the rest; item 2: change D3, then quit before finishing
    changed = review(
        "r", ask=scripted("n", "", "", "", "", "n", "", "", "n", "q"), show=shown.append
    )
    after = load_human("r")
    assert changed == 2
    assert after[0].answer_completeness == 0 and after[0].tip_usefulness == 0
    assert after[0].safety_specificity == 1
    assert after[1] == before[1]  # quit mid-item discards that item's changes
    assert "current: D1 pass, D2 pass, D3 pass, D4 pass, D5 pass, D6 pass" in shown[0]


def test_review_can_start_partway():
    make_gated_run("r", 3, S)
    label("r", scripted(*["y"] * 18), target=3, settings=S)
    shown = []
    review("r", ask=scripted(*[""] * 6), show=shown.append, start=3)
    assert len(shown) == 1 and shown[0].startswith("[3/3]")


def test_clear_screen_show_clears_a_terminal_before_printing(monkeypatch, capsys):
    monkeypatch.setattr(sys.stdout, "isatty", lambda: True)
    show_on_clear_screen("item text")
    assert capsys.readouterr().out == "\033[2J\033[H" + "item text\n"


def test_clear_screen_show_only_prints_when_not_a_terminal(monkeypatch, capsys):
    monkeypatch.setattr(sys.stdout, "isatty", lambda: False)
    show_on_clear_screen("item text")
    assert capsys.readouterr().out == "item text\n"


def test_review_clears_the_screen_by_default():
    assert inspect.signature(review).parameters["show"].default is show_on_clear_screen
    assert inspect.signature(review_dim).parameters["show"].default is show_on_clear_screen
    assert inspect.signature(label).parameters["show"].default is show_on_clear_screen


def test_label_with_a_split_puts_every_new_label_in_it():
    make_gated_run("r", 6, S)
    label("r", scripted(*["y"] * 36), target=6, settings=S, show=lambda _: None, split="holdout")
    assert [r.split for r in load_human("r")] == ["holdout"] * 6


def test_label_without_a_split_uses_the_hash():
    make_gated_run("r", 6, S)
    label("r", scripted(*["y"] * 36), target=6, settings=S, show=lambda _: None)
    assert [r.split for r in load_human("r")] == [split_for(r.trace_id, S) for r in load_human("r")]


def test_review_only_shows_the_listed_items():
    make_gated_run("r", 3, S)
    label("r", scripted(*["y"] * 18), target=3, settings=S)
    before = load_human("r")
    last = before[2].trace_id.rsplit("-", 1)[1]
    shown = []
    changed = review_dim("r", "safety_specificity", scripted("n"), show=shown.append, only=[last])
    after = load_human("r")
    assert changed == 1
    assert len(shown) == 1 and shown[0].startswith("[3/3]")
    assert after[2].safety_specificity == 0
    assert after[:2] == before[:2]

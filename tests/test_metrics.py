from diyqa import exercises, metrics
from diyqa.schemas import DIMENSIONS, LabelRecord


def test_agreement_passes_its_check():
    assert exercises.check_agreement(metrics.agreement) == 0


def test_pass_rates_passes_its_check():
    assert exercises.check_pass_rates(metrics.pass_rates) == 0


def _label(trace_id, **scores):
    return LabelRecord(trace_id=trace_id, labeler="human", **({d: 1 for d in DIMENSIONS} | scores))


def test_catch_counts_fails_caught_and_passes_kept():
    human = [
        _label("a", tip_usefulness=0),
        _label("b", tip_usefulness=0),
        _label("c"),
        _label("d"),
        _label("e"),
    ]
    judge = [
        _label("a", tip_usefulness=0),  # fail caught
        _label("b"),  # fail missed
        _label("c", tip_usefulness=0),  # pass not kept
        _label("d"),
        _label("x", tip_usefulness=0),  # not labelled by the human: ignored
    ]
    counts = metrics.catch_counts(human, judge)
    assert counts["tip_usefulness"] == {"fails": 2, "caught": 1, "passes": 2, "kept": 1}
    assert counts["answer_completeness"] == {"fails": 0, "caught": 0, "passes": 4, "kept": 4}

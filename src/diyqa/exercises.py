"""Exercises: the hand-written functions, their contracts, and the check cells' worked examples.

These functions are written by hand (in the notebook first, now in
src/diyqa/gate_checks.py and src/diyqa/metrics.py):

    precheck(item: QAItem) -> dict[str, bool]
        Cheap rule checks screening each of the 6 dimensions before any labeling.
        One entry per check: key = check name (you choose), value = True if it passed.
        The brief's examples: safety_info >= 80 characters (D2); generic phrases such as
        "be careful", "stay safe", "good luck" (D2, D6); tools such as "professional-grade",
        "trade-only" (D3); tips shorter than N characters (D6).

    normalize_question(q: str) -> str
        A canonical form of a question, so near-identical questions compare equal (dedup).

    pass_rates(labels: list[LabelRecord]) -> dict[str, float]
        For a list of labels (human or judge): the share passing each of the 6 dimensions,
        plus "overall" (share passing all six). Shares are 0.0-1.0. Empty list: ValueError.

    agreement(human: list[LabelRecord], judge: list[LabelRecord]) -> dict[str, float]
        Per dimension, the share of items labelled by BOTH where the two labels match.
        Match items by trace_id (the lists may differ in order and length).
        No shared trace_id: ValueError.

check_*(fn) runs fn on the cases below and prints one line per case. It never raises:
an exception inside fn counts as a failed case, with its message.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

from diyqa.schemas import DIMENSIONS, LabelRecord, QAItem


@dataclass(frozen=True)
class Case:
    name: str
    args: tuple
    expect: Callable[[Any], bool] | None
    why: str
    raises: type[Exception] | None = None  # the case passes only if fn raises this


def check(fn: Callable, cases: Sequence[Case]) -> int:
    """Print one line per case; return the number of failed cases."""
    lines, failed = [], 0
    for case in cases:
        try:
            result = fn(*case.args)
            if case.raises is not None:
                ok, detail = False, f" — {case.why} (it returned {result!r})"
            else:
                ok = bool(case.expect(result))
                detail = "" if ok else f" — {case.why}"
        except Exception as e:  # noqa: BLE001 - a check cell reports, never crashes
            if case.raises is not None and isinstance(e, case.raises):
                ok, detail = True, ""
            else:
                ok, detail = False, f" — raised {type(e).__name__}: {e}"
        failed += not ok
        lines.append(f"  {'✔' if ok else '✘'} {case.name}{detail}")
    print(f"{getattr(fn, '__name__', 'function')} — {len(cases) - failed} of {len(cases)} pass")
    print("\n".join(lines))
    return failed


# ---------- precheck ----------

EXAMPLE_ITEM = {  # the brief's example item, shortened
    "question": "My ceiling light fixture is flickering intermittently — how can I fix this myself?",
    "answer": (
        "Tools: replacement bulb, voltage tester, stable ladder, wire nuts and a screwdriver. "
        "Check the bulb first; if it still flickers, turn off the breaker, lower the canopy "
        "and re-make each wire nut connection."
    ),
    "equipment_problem": "Ceiling light fixture flickering intermittently",
    "tools_required": ["replacement bulb", "voltage tester", "stable ladder", "wire nuts"],
    "steps": [
        "Turn off the light and check that the bulb is screwed in firmly",
        "Replace the bulb with a known working one to rule out a faulty bulb",
        "If flickering continues, turn off the breaker and verify power is off with a tester",
        "Remove the fixture mounting screws and re-twist each wire nut connection",
    ],
    "safety_info": (
        "Turn off the circuit breaker before accessing fixture wiring. Use a stable ladder "
        "on a flat surface — never stand on the top step."
    ),
    "tips": [
        (
            "If the fixture flickers only when the furnace or AC kicks on, you may have a loose "
            "neutral wire at the breaker panel — this requires an electrician."
        )
    ],
}


def _item(**over: Any) -> QAItem:
    return QAItem.model_validate({**EXAMPLE_ITEM, **over})


def _is_check_dict(r: Any) -> bool:
    return (
        isinstance(r, dict)
        and bool(r)
        and all(isinstance(k, str) and isinstance(v, bool) for k, v in r.items())
    )


def _all_pass(r: Any) -> bool:
    return _is_check_dict(r) and all(r.values())


def _some_fail(r: Any) -> bool:
    return _is_check_dict(r) and not all(r.values())


SAFETY_79 = "Turn off the breaker, then check with a voltage tester that the wires are dead."

PRECHECK_CASES = [
    Case(
        "returns a dict of check name -> bool",
        (_item(),),
        _is_check_dict,
        "expected a non-empty dict with str keys and bool values",
    ),
    Case(
        "the brief's good example passes every check",
        (_item(),),
        _all_pass,
        "a good item failed a check: a rule is too strict",
    ),
    Case(
        'safety "Be careful." fails (D2)',
        (_item(safety_info="Be careful."),),
        _some_fail,
        "generic safety text should fail",
    ),
    Case(
        "specific safety text of 79 characters fails (D2: >= 80)",
        (_item(safety_info=SAFETY_79),),
        _some_fail,
        "79 characters is under the 80 minimum",
    ),
    Case(
        'safety "Stay safe and use caution around the wiring at all times, please, ok?" fails',
        (
            _item(
                safety_info="Stay safe and use caution around the wiring at all times, please, ok? "
                "Thanks a lot."
            ),
        ),
        _some_fail,
        "long but generic safety text should still fail",
    ),
    Case(
        'a "professional-grade pipe threader" fails (D3)',
        (_item(tools_required=["adjustable wrench", "professional-grade pipe threader"]),),
        _some_fail,
        "a trade tool slipped through",
    ),
    Case(
        'tip "Good luck!" fails (D6)',
        (_item(tips=["Good luck!"]),),
        _some_fail,
        "generic encouragement is not a tip",
    ),
]


# ---------- normalize_question ----------

_LEAKY = "How do I fix a leaky faucet?"


def normalize_cases(fn: Callable) -> list[Case]:
    """Cases compare against fn's own normal form of the plain question."""
    try:
        base = fn(_LEAKY)
    except Exception:  # noqa: BLE001 - the first case reports it
        base = None

    def same(r: Any) -> bool:
        return isinstance(r, str) and base is not None and r == base

    return [
        Case("returns a string", (_LEAKY,), lambda r: isinstance(r, str), "expected a str"),
        Case(
            "case, extra spaces and punctuation ignored",
            ("  how do I fix a LEAKY faucet ?? ",),
            same,
            "should equal the normal form of the plain question",
        ),
        Case(
            "missing question mark ignored",
            ("How do I fix a leaky faucet",),
            same,
            "should equal the normal form of the plain question",
        ),
        Case(
            "a different question stays different",
            ("How do I fix a leaky toilet?",),
            lambda r: isinstance(r, str) and r != base,
            "two different questions became equal",
        ),
    ]


def check_precheck(fn: Callable) -> int:
    return check(fn, PRECHECK_CASES)


def check_normalize(fn: Callable) -> int:
    return check(fn, normalize_cases(fn))


# ---------- pass_rates and agreement ----------

_ALL_PASS = dict.fromkeys(DIMENSIONS, 1)


def _lab(trace_id: str, labeler: str = "human", **over: int) -> LabelRecord:
    extra = {"judge_prompt_version": "ex"} if labeler == "llm_judge" else {}
    return LabelRecord(trace_id=trace_id, labeler=labeler, **extra, **(_ALL_PASS | over))


def _close(expected: dict[str, float]) -> Callable[[Any], bool]:
    def ok(r: Any) -> bool:
        return (
            isinstance(r, dict)
            and set(r) == set(expected)
            and all(
                isinstance(r[k], int | float) and abs(r[k] - v) < 1e-9 for k, v in expected.items()
            )
        )

    return ok


_THREE = [
    _lab("a"),
    _lab("b", safety_specificity=0),
    _lab("c", safety_specificity=0, tip_usefulness=0),
]

PASS_RATE_CASES = [
    Case(
        "three labels: shares per dimension plus overall",
        (_THREE,),
        _close(
            dict.fromkeys(DIMENSIONS, 1.0)
            | {"safety_specificity": 1 / 3, "tip_usefulness": 2 / 3, "overall": 1 / 3}
        ),
        "expected D2 1/3, D6 2/3, others 1.0, overall 1/3 (only 'a' passes all six)",
    ),
    Case(
        "one label failing everything",
        ([_lab("x", **dict.fromkeys(DIMENSIONS, 0))],),
        _close(dict.fromkeys(DIMENSIONS, 0.0) | {"overall": 0.0}),
        "expected all 0.0",
    ),
    Case(
        "empty list raises ValueError",
        ([],),
        None,
        "an empty list has no pass rate",
        raises=ValueError,
    ),
]

_H = [_lab(t) for t in ("a", "b", "c", "d")]
_J = [
    _lab("d", "llm_judge"),
    _lab("c", "llm_judge", safety_specificity=0),
    _lab("e", "llm_judge", **dict.fromkeys(DIMENSIONS, 0)),  # not labelled by the human
    _lab("b", "llm_judge"),
    _lab("a", "llm_judge"),
]

AGREEMENT_CASES = [
    Case(
        "match by trace_id, ignore items only one side labelled",
        (_H, _J),
        _close(dict.fromkeys(DIMENSIONS, 1.0) | {"safety_specificity": 0.75}),
        "expected 0.75 on safety_specificity (c disagrees) and 1.0 elsewhere; "
        "pair labels by trace_id, not by position, and skip 'e'",
    ),
    Case(
        "total disagreement",
        ([_lab("a")], [_lab("a", "llm_judge", **dict.fromkeys(DIMENSIONS, 0))]),
        _close(dict.fromkeys(DIMENSIONS, 0.0)),
        "expected all 0.0",
    ),
    Case(
        "no shared trace_id raises ValueError",
        ([_lab("a")], [_lab("z", "llm_judge")]),
        None,
        "nothing to compare",
        raises=ValueError,
    ),
]


def check_pass_rates(fn: Callable) -> int:
    return check(fn, PASS_RATE_CASES)


def check_agreement(fn: Callable) -> int:
    return check(fn, AGREEMENT_CASES)

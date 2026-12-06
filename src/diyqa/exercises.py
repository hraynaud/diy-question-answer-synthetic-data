"""Exercises: the owner's functions, their contracts, and the check cells' worked examples.

The owner writes these functions (in the notebook first, later in src/diyqa/owner.py):

    precheck(item: QAItem) -> dict[str, bool]
        Cheap rule checks screening each of the 6 dimensions before any labeling.
        One entry per check: key = check name (you choose), value = True if it passed.
        The brief's examples: safety_info >= 80 characters (D2); generic phrases such as
        "be careful", "stay safe", "good luck" (D2, D6); tools such as "professional-grade",
        "trade-only" (D3); tips shorter than N characters (D6).

    normalize_question(q: str) -> str
        A canonical form of a question, so near-identical questions compare equal (dedup).

check_*(fn) runs fn on the cases below and prints one line per case. It never raises:
an exception inside fn counts as a failed case, with its message.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

from diyqa.schemas import QAItem


@dataclass(frozen=True)
class Case:
    name: str
    args: tuple
    expect: Callable[[Any], bool]
    why: str


def check(fn: Callable, cases: Sequence[Case]) -> int:
    """Print one line per case; return the number of failed cases."""
    lines, failed = [], 0
    for case in cases:
        try:
            ok = bool(case.expect(fn(*case.args)))
            detail = "" if ok else f" — {case.why}"
        except Exception as e:  # noqa: BLE001 - a check cell reports, never crashes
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

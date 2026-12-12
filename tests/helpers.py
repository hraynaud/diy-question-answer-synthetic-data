"""Shared test data."""

from diyqa.schemas import QAItem

GOOD_ITEM = {
    "question": "My ceiling light fixture is flickering intermittently — how can I fix this myself?",
    "answer": "Tools: replacement bulb, voltage tester, stable ladder, wire nuts, screwdriver set. "
    "Check the bulb, then turn off the breaker and re-make the wire nut connections.",
    "equipment_problem": "Ceiling light fixture flickering intermittently",
    "tools_required": ["replacement bulb", "voltage tester", "stable ladder", "wire nuts"],
    "steps": [
        "Turn off the light and check that the bulb is screwed in firmly",
        "Replace the bulb with a known working one to rule out a faulty bulb",
        "If flickering continues, turn off the breaker and verify power is off with a tester",
        "Remove the fixture mounting screws and re-twist each wire nut connection",
    ],
    "safety_info": "Turn off the circuit breaker before accessing fixture wiring. Use a stable "
    "ladder on a flat surface — never stand on the top step.",
    "tips": [
        (
            "If the fixture flickers only when the furnace or AC kicks on, you may have a loose "
            "neutral at the panel — that needs an electrician."
        )
    ],
}


def item(**over) -> QAItem:
    return QAItem.model_validate({**GOOD_ITEM, **over})


def make_gated_run(run: str, n: int, settings) -> None:
    """Generate n distinct items with a fake client and gate them with the references."""
    import reference
    from fakes import FakeClient

    from diyqa.step1_generate import GenerationJob, generate
    from diyqa.step2_gate import run_gate

    items = [item(question=f"How do I fix problem number {i}?") for i in range(n)]
    generate(GenerationJob.create(run, "v1-baseline", FakeClient(items), "m", settings), n)
    run_gate(run, reference.precheck, reference.normalize_question, settings)

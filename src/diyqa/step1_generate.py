"""Step 1: generation.

One structured prompt, parameterized by category, through Instructor -> QAItem.
Writes runs/<run>/step1_generated.jsonl: one GenerationRecord per attempt
(prompt variant, category, model, timestamp, raw response, item or error).

TODO:
- spread items_per_run evenly across the 5 categories (round-robin or weighted)
- trace_id = f"{run}-{n:03d}"
- capture the raw response (instructor create_with_completion) for the log
- never crash on one bad output: record the error and continue
- backoff on 429/5xx, sleep SETTINGS.request_delay_s between calls
"""

from __future__ import annotations

from diyqa.schemas import Category

CATEGORY_DESCRIPTIONS: dict[Category, str] = {
    Category.APPLIANCE: "refrigerators, washing machines, dryers, dishwashers, ovens",
    Category.PLUMBING: "leaks, clogs, fixture repairs, pipe problems",
    Category.ELECTRICAL: "outlet replacement, switch repair, light fixture installation "
    "(safe homeowner-level work only)",
    Category.HVAC: "filter changes, thermostat issues, vent cleaning, basic troubleshooting",
    Category.GENERAL: "drywall, doors/windows, flooring, basic carpentry",
}


def run(run: str, prompt_variant: str, n: int | None = None) -> None:
    raise NotImplementedError("Step 1: generation")

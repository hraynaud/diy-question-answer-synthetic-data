"""Step 1: generation.

One structured prompt, parameterized by category, through Instructor -> QAItem.
Appends one GenerationRecord per attempt to runs/<run>/step1_generated.jsonl
(prompt variant, category, model, timestamp, raw response, item or error).
A failed call is recorded and the run continues.
"""

from __future__ import annotations

from diyqa import jsonl, prompts
from diyqa.config import SETTINGS, RunPaths, Settings
from diyqa.llm import StructuredClient, call_structured
from diyqa.schemas import Category, GenerationRecord, QAItem

CATEGORY_DESCRIPTIONS: dict[Category, str] = {
    Category.APPLIANCE: "refrigerators, washing machines, dryers, dishwashers, ovens",
    Category.PLUMBING: "leaks, clogs, fixture repairs, pipe problems",
    Category.ELECTRICAL: "outlet replacement, switch repair, light fixture installation "
    "(safe homeowner-level work only)",
    Category.HVAC: "filter changes, thermostat issues, vent cleaning, basic troubleshooting",
    Category.GENERAL: "drywall, doors/windows, flooring, basic carpentry",
}


def load_generated(run: str) -> list[GenerationRecord]:
    return list(jsonl.read(RunPaths(run).generated, GenerationRecord))


def generate(
    run: str,
    prompt_version: str,
    n: int,
    client: StructuredClient,
    model: str,
    categories: list[Category] | None = None,
    settings: Settings = SETTINGS,
) -> list[GenerationRecord]:
    """Generate n items, categories in rotation, appending each record as it is made."""
    template = prompts.load("generator", prompt_version)
    cats = categories or list(Category)
    path = RunPaths(run).generated
    start = len(load_generated(run))
    out: list[GenerationRecord] = []
    for i in range(n):
        cat = cats[i % len(cats)]
        user = template.render_user(
            category=cat.value, category_description=CATEGORY_DESCRIPTIONS[cat]
        )
        fields = {
            "trace_id": f"{run}-{start + i + 1:03d}",
            "run": run,
            "prompt_variant": prompt_version,
            "category": cat,
            "model": model,
        }
        try:
            obj, raw = call_structured(
                client, QAItem, template.system, user, settings.generator_temperature, settings
            )
            rec = GenerationRecord(**fields, raw_response=raw, item=obj)
        except Exception as e:  # noqa: BLE001 - one bad item never stops the run
            rec = GenerationRecord(**fields, raw_response="", error=f"{type(e).__name__}: {e}")
        jsonl.append(path, rec)
        out.append(rec)
    return out


def top_up(
    run: str,
    prompt_version: str,
    category: Category,
    n: int,
    client: StructuredClient,
    model: str,
    settings: Settings = SETTINGS,
) -> list[GenerationRecord]:
    """More items for one short category (when the gate's distribution check fails)."""
    return generate(run, prompt_version, n, client, model, [category], settings)


def run(run: str, prompt_variant: str, n: int | None = None) -> None:
    raise NotImplementedError("CLI wiring comes after the notebook")

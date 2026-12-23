"""Step 1: generation.

One structured prompt, parameterized by category (and, from v1.1-baseline, a repair topic),
through Instructor -> QAItem.
Appends one GenerationRecord per attempt to runs/<run>/step1_generated.jsonl
(prompt variant, category, model, timestamp, raw response, item or error).
A failed call is recorded and the run continues.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

from diyqa import jsonl, prompts
from diyqa.config import SETTINGS, RunPaths, Settings
from diyqa.llm import LLMClient, ask_llm_for, generator_client
from diyqa.schemas import Category, GenerationRecord, QAItem

CATEGORY_DESCRIPTIONS: dict[Category, str] = {
    Category.APPLIANCE: "refrigerators, washing machines, dryers, dishwashers, ovens",
    Category.PLUMBING: "leaks, clogs, fixture repairs, pipe problems",
    Category.ELECTRICAL: "outlet replacement, switch repair, light fixture installation "
    "(safe homeowner-level work only)",
    Category.HVAC: "filter changes, thermostat issues, vent cleaning, basic troubleshooting",
    Category.GENERAL: "drywall, doors/windows, flooring, basic carpentry",
}

# One repair topic per item, rotated within each category, for prompt versions that use
# {topic}. Taken from the benchmark's equipment_problem values (dipenbhuva/home-diy-repair-qa),
# so generated items cover the same repairs. Without a topic the model repeats the most typical
# question per category (the v1-baseline run: 11 of 12 electrical items were two questions).
CATEGORY_TOPICS: dict[Category, list[str]] = {
    Category.APPLIANCE: [
        "Refrigerator not cooling properly",
        "Dishwasher not draining water at the end of a cycle",
        "Washing machine vibrating excessively during spin cycle",
        "Dryer takes too long to dry clothes",
        "Oven not heating to the correct temperature",
        "Refrigerator ice maker stopped producing ice",
        "Washing machine not filling with water",
        "Dishwasher leaving white film or residue on glasses",
        "Dryer drum not spinning but motor runs",
        "Refrigerator door seal is loose and not sealing properly",
        "Oven door not closing or sealing properly",
        "Washing machine has a musty mildew smell",
        "Refrigerator leaking water on the floor",
        "Dishwasher spray arms not spinning during cycle",
        "Dryer not producing heat",
        "Gas oven igniter clicking but not lighting the burner",
        "Refrigerator freezer has excessive frost buildup",
        "Washing machine leaking water from underneath",
        "Dryer making squealing or squeaking noise",
        "Electric oven bake element not heating or glowing red",
        "Refrigerator making loud humming or buzzing noise",
        "Dishwasher not cleaning dishes properly",
        "Dryer vent clogged with lint buildup",
        "Refrigerator compressor clicks on and off repeatedly",
        "Oven light burned out and needs replacement",
        "Washing machine not draining water",
        "Refrigerator light not turning on when door opens",
    ],
    Category.PLUMBING: [
        "Kitchen sink draining very slowly",
        "Toilet running continuously and won't stop filling",
        "Kitchen faucet dripping constantly when turned off",
        "Garbage disposal jammed and not spinning",
        "Shower head has very low water pressure",
        "Toilet leaking water at the base onto the floor",
        "P-trap under bathroom sink leaking at the joints",
        "Water heater not producing hot water",
        "Shower drain clogged with hair and soap buildup",
        "Bathroom faucet handle stiff and hard to turn",
        "Toilet fill valve making whistling or hissing noise",
        "Garden hose spigot leaking at the handle when turned on",
        "Faucet aerator clogged with mineral deposits causing low flow",
        "Toilet bowl draining slowly or flushing weakly",
        "Bathtub faucet dripping when fully turned off",
    ],
    Category.ELECTRICAL: [
        "Electrical outlet stopped working completely",
        "Light switch not turning on the ceiling light",
        "GFCI outlet keeps tripping repeatedly",
        "Ceiling light fixture flickering intermittently",
        "Dimmer switch flickering with LED bulbs",
        "Ceiling fan wobbling during operation",
        "Light switch making crackling or popping sounds",
        "Motion sensor porch light not detecting movement",
        "Three-way switch not working from one location",
        "Recessed light shuts off by itself after being on for a while",
        "Outlet cover plate is cracked and needs replacement",
        "Ceiling fan pull chain for the light broke off",
    ],
    Category.HVAC: [
        "HVAC air filter is dirty and needs replacement",
        "Thermostat not reaching the set temperature",
        "AC unit not blowing cold air",
        "Furnace not igniting when thermostat calls for heat",
        "One room is much warmer or cooler than the rest of the house",
        "Central AC freezing up with ice forming on the coils",
        "Thermostat display is blank and not responding",
        "Air vents have heavy dust buildup and reduced airflow",
        "Window AC unit leaking water inside the room",
        "Furnace pilot light keeps going out",
        "Smart thermostat lost its Wi-Fi connection",
        "Floor vent register rattling when the HVAC system runs",
        "Condensation forming on air vent grilles",
        "Flexible ductwork kinked or sagging in the attic",
    ],
    Category.GENERAL: [
        "Small hole in drywall from a doorknob impact",
        "Door squeaking when opening or closing",
        "Interior door sticking at the top or side of the frame",
        "Tile grout is cracked, missing, or stained",
        "Squeaky spot on hardwood floor",
        "Cold drafts coming from around window edges",
        "Caulk around bathtub is moldy and peeling",
        "Window won't stay open and slides down on its own",
        "Cabinet door hinge loose and door sagging",
        "Stair railing is wobbly and feels unsafe",
        "Crack in drywall along a seam or corner",
        "Deck board is cracked and splintering",
        "Hardwood floor has a deep scratch or gouge",
        "Door latch not catching in the strike plate",
        "Nail pop in drywall ceiling or wall",
        "Window screen has a small tear or hole",
        "Garage door bottom weatherstripping is torn and letting in drafts",
        "Toilet paper holder or towel bar pulled out of drywall",
        "Gutter sagging and pulling away from the fascia board",
    ],
}


def load_generated(run: str) -> list[GenerationRecord]:
    return list(jsonl.read(RunPaths(run).generated, GenerationRecord))


@dataclass(frozen=True)
class GenerationJob:
    """Everything about how a run's items are made: which run, prompt, client and model.

    The same job is reused for every call on that run (the full batch, then any top-ups).
    Build it with `GenerationJob.create`, which loads the prompt template for you.
    """

    run_name: str
    prompt_version: str
    template: prompts.PromptTemplate  # loaded from prompt_version
    client: LLMClient
    model: str
    settings: Settings

    @classmethod
    def create(
        cls,
        run_name: str,
        prompt_version: str,
        client: LLMClient,
        model: str,
        settings: Settings = SETTINGS,
    ) -> GenerationJob:
        template = prompts.load("generator", prompt_version)
        return cls(run_name, prompt_version, template, client, model, settings)


def generate(
    job: GenerationJob,
    num_items: int,
    categories: list[Category] | None = None,
) -> list[GenerationRecord]:
    """Make num_items items, rotating through the categories (all of them by
    default), and append each record to the run's file as soon as it is made.
    The run's file may already hold items (an earlier call, or a top-up): trace ids
    and each category's topic rotation carry on from there instead of starting over.
    """
    cats = categories or list(Category)
    output_file = RunPaths(job.run_name).generated
    existing = load_generated(job.run_name)
    start = len(existing)
    uses_topic = "{topic}" in job.template.user
    per_cat = Counter(r.category for r in existing)
    out: list[GenerationRecord] = []
    for i in range(num_items):
        trace_id = f"{job.run_name}-{start + i + 1:03d}"

        cat = cats[i % len(cats)]
        topic = _next_topic(cat, per_cat[cat]) if uses_topic else None
        per_cat[cat] += 1

        rec = _generate_one(job, trace_id=trace_id, category=cat, topic=topic)
        jsonl.append(output_file, rec)
        out.append(rec)
    return out


def run(run_name: str, prompt_version: str, num_items: int | None = None) -> None:
    job = GenerationJob.create(
        run_name, prompt_version, generator_client(), SETTINGS.generator_model
    )
    records = generate(job, num_items or SETTINGS.items_per_run)
    print(summarize(records))


def summarize(records: list[GenerationRecord]) -> str:
    """One line: how many items, how many failed, how many re-asks the valid ones needed."""
    failed = sum(r.item is None for r in records)
    reasks = sum(r.reasks for r in records)
    return (
        f"{len(records)} generated, {failed} failed validation, {reasks} re-asks on the valid ones"
    )


def top_up(job: GenerationJob, category: Category, num_items: int) -> list[GenerationRecord]:
    """More items for one short category (when the gate's distribution check fails)."""
    return generate(job, num_items, [category])


# Helper functions


def _generate_one(
    job: GenerationJob, *, trace_id: str, category: Category, topic: str | None
) -> GenerationRecord:
    """Ask the model for one item. A failed call still returns a record, with `error` set."""
    user = job.template.render_user(
        category=category.value,
        category_description=CATEGORY_DESCRIPTIONS[category],
        topic=topic or "",
        category_notes=job.template.category_notes.get(category, ""),
    )
    fields = {
        "trace_id": trace_id,
        "run": job.run_name,
        "prompt_variant": job.prompt_version,
        "category": category,
        "topic": topic,
        "model": job.model,
    }
    try:
        reply = ask_llm_for(
            job.client,
            QAItem,
            job.template.system,
            user,
            job.settings.generator_effort,
            job.settings,
        )
    except Exception as e:  # noqa: BLE001 - one bad item never stops the run
        return GenerationRecord(**fields, raw_response="", error=f"{type(e).__name__}: {e}")
    return GenerationRecord(
        **fields, raw_response=reply.raw_response, item=reply.parsed, reasks=reply.reasks
    )


def _next_topic(category: Category, items_so_far: int) -> str:
    """The category's next repair topic, starting over when its list runs out."""
    topics = CATEGORY_TOPICS[category]
    return topics[items_so_far % len(topics)]

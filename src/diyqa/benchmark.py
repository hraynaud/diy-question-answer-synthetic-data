"""The instructors' benchmark on Hugging Face: 5,000 curated items, 1,000 per category.

The brief uses it only as the Step 2 distribution reference, and suggests reading 20-30 items
before writing code. Rows come back as GenerationRecords, so `format_item` shows them and your
`precheck` can run on them like on generated items.
"""

from __future__ import annotations

import random
from collections import Counter

from diyqa.config import SETTINGS
from diyqa.schemas import Category, GenerationRecord, QAItem

DATASET_CATEGORY = {
    "appliance_repair": Category.APPLIANCE,
    "plumbing_repair": Category.PLUMBING,
    "electrical_repair": Category.ELECTRICAL,
    "hvac_maintenance": Category.HVAC,
    "general_home_repair": Category.GENERAL,
}
_ITEM_FIELDS = tuple(QAItem.model_fields)


def _category(name: str) -> Category:
    try:
        return DATASET_CATEGORY[name]
    except KeyError:
        raise ValueError(f"unknown benchmark category {name!r}") from None


def to_record(row: dict) -> GenerationRecord:
    return GenerationRecord(
        trace_id=row["id"],
        run="benchmark",
        prompt_variant="benchmark",
        category=_category(row["category"]),
        model=SETTINGS.benchmark_dataset,
        raw_response="",
        item=QAItem(**{f: row[f] for f in _ITEM_FIELDS}),
    )


def load_rows(dataset: str = SETTINGS.benchmark_dataset) -> list[dict]:
    """Every row from every split (train 4,000 + eval 1,000). Downloads once, then cached."""
    from datasets import load_dataset  # slow import; only needed here

    ds = load_dataset(dataset)
    return [row for split in ds.values() for row in split]


def category_counts(rows: list[dict]) -> dict[str, int]:
    counts = Counter(_category(r["category"]).value for r in rows)
    return {c.value: counts[c.value] for c in Category}


def sample(
    rows: list[dict], per_category: int, seed: int = SETTINGS.holdout_seed
) -> list[GenerationRecord]:
    rng = random.Random(seed)
    out: list[GenerationRecord] = []
    for c in Category:
        mine = [r for r in rows if _category(r["category"]) == c]
        out += [to_record(r) for r in rng.sample(mine, min(per_category, len(mine)))]
    return out

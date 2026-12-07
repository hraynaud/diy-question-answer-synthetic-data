import pytest

from diyqa.benchmark import category_counts, sample, to_record
from diyqa.config import SETTINGS
from diyqa.schemas import Category


def _row(i, category="plumbing_repair", **over):
    row = {
        "id": f"qa_{i:05d}",
        "category": category,
        "question": f"Why does my faucet drip ({i})?",
        "answer": "Replace the washer.",
        "equipment_problem": "Dripping faucet",
        "tools_required": ["wrench"],
        "steps": ["Shut off water", "Remove handle", "Replace washer"],
        "safety_info": "Shut off the supply valve before opening the faucet.",
        "tips": ["Take the old washer to the store"],
    }
    return row | over


ROWS = [
    _row(i, c)
    for i, c in enumerate(
        [
            "appliance_repair",
            "plumbing_repair",
            "electrical_repair",
            "hvac_maintenance",
            "general_home_repair",
        ]
        * 4
    )
]


def test_dataset_categories_map_to_ours():
    rec = to_record(_row(7, "hvac_maintenance"))
    assert rec.category == Category.HVAC
    assert rec.trace_id == "qa_00007"
    assert rec.item.steps[0] == "Shut off water"


def test_unknown_category_named():
    with pytest.raises(ValueError, match="roofing"):
        to_record(_row(1, "roofing"))


def test_counts_use_our_category_names():
    assert category_counts(ROWS) == {c.value: 4 for c in Category}


def test_sample_per_category_and_repeatable():
    a = sample(ROWS, per_category=2, seed=1)
    assert [r.category for r in a].count(Category.PLUMBING) == 2
    assert len(a) == 10
    assert [r.trace_id for r in a] == [r.trace_id for r in sample(ROWS, 2, seed=1)]


def test_settings_name_the_dataset():
    assert SETTINGS.benchmark_dataset == "dipenbhuva/home-diy-repair-qa"
    assert sum(SETTINGS.benchmark_counts.values()) == 5000

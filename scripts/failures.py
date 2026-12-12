"""Write runs/<run>/failures.md: every item I failed, shown once, with my labels next to the judge's.

Usage: uv run python scripts/failures.py gen-v1.1-baseline [--judge v1]
"""

import argparse
import json
from pathlib import Path

DIMENSIONS = [
    ("answer_completeness", "D1 Answer completeness"),
    ("safety_specificity", "D2 Safety specificity"),
    ("tool_realism", "D3 Tool realism"),
    ("scope_appropriateness", "D4 Scope"),
    ("context_clarity", "D5 Context clarity"),
    ("tip_usefulness", "D6 Tip usefulness"),
]
FIELDS = [
    ("question", "Question"),
    ("equipment_problem", "Problem"),
    ("answer", "Answer"),
    ("tools_required", "Tools"),
    ("steps", "Steps"),
    ("safety_info", "Safety"),
    ("tips", "Tips"),
]
DIMENSIONS_LEGEND = [title for _, title in DIMENSIONS]
WORD = {0: "fail", 1: "pass", None: "–"}


def load(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    return {r["trace_id"]: r for r in map(json.loads, path.read_text().splitlines()) if r}


def render(value) -> str:
    if isinstance(value, list):
        return "\n".join(f"{i}. {v}" for i, v in enumerate(value, 1))
    return str(value)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run")
    parser.add_argument("--judge", default="v1")
    args = parser.parse_args()

    run_dir = Path("runs") / args.run
    items = load(run_dir / "step1_generated.jsonl")
    human = load(run_dir / "step3_human_labels.jsonl")
    judge = load(run_dir / f"step4_judge_labels.{args.judge}.jsonl")
    failed = sorted(t for t, label in human.items() if not label["overall_pass"])

    out = [
        f"# Items I failed: {args.run}",
        "",
        f"{len(failed)} of the {len(human)} items I labelled fail at least one dimension. "
        f"Each is shown once, in full. Judge: `{args.judge}`.",
        "",
        "✗ = I fail it. " + " · ".join(DIMENSIONS_LEGEND),
        "",
        "| Item | Category | " + " | ".join(t.split()[0] for _, t in DIMENSIONS) + " |",
        "|---|---|" + "---|" * len(DIMENSIONS),
    ]
    for trace_id in failed:
        marks = ["✗" if human[trace_id][key] == 0 else "" for key, _ in DIMENSIONS]
        out.append(f"| {trace_id[-3:]} | {items[trace_id]['category']} | " + " | ".join(marks) + " |")
    totals = [str(sum(human[t][key] == 0 for t in failed)) for key, _ in DIMENSIONS]
    out += [f"| **Total** | {len(failed)} items | " + " | ".join(f"**{n}**" for n in totals) + " |", ""]

    for trace_id in failed:
        record, mine, theirs = items[trace_id], human[trace_id], judge.get(trace_id, {})
        out += [f"## {trace_id[-3:]} · {record['category']} · {record.get('topic', '')}", ""]
        out += ["| Dimension | Me | Judge |", "|---|---|---|"]
        for key, title in DIMENSIONS:
            me, them = mine[key], theirs.get(key)
            flag = " ⚠" if them is not None and me != them else ""
            out.append(f"| {title} | {WORD[me]} | {WORD[them]}{flag} |")
        out.append("")
        for key, label in FIELDS:
            out += [f"**{label}:**", "", render(record["item"].get(key)), ""]
        out += ["---", ""]

    path = run_dir / "failures.md"
    path.write_text("\n".join(out))
    print(f"wrote {path}")


if __name__ == "__main__":
    main()

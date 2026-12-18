"""Step 3: human labeling.

Shows each gated item and asks pass/fail for the 6 dimensions. Resumable: items already
labeled are skipped, and `q` or Ctrl-C stops without saving the half-done item.
Each label gets a fixed split ("tune" or "holdout") from its trace_id and a seed, so
Phase A can tune the judge on one part and report agreement on the other.
Label before looking at the judge's scores.
"""

from __future__ import annotations

import hashlib
import random
import sys
from collections.abc import Callable, Collection
from typing import Literal

from diyqa import jsonl
from diyqa.config import SETTINGS, RunPaths, Settings
from diyqa.schemas import DIMENSIONS, GenerationRecord, LabelRecord
from diyqa.step2_gate import passed_items


class _Quit(Exception):
    pass


def show_on_clear_screen(text: str) -> None:
    """Print `text` on a cleared terminal, so only the current item is on screen.

    Clears only when stdout is a terminal; piped or captured output gets plain text.
    """
    if sys.stdout.isatty():
        print("\033[2J\033[H", end="")
    print(text)


def split_for(trace_id: str, settings: Settings = SETTINGS) -> Literal["tune", "holdout"]:
    digest = hashlib.sha256(f"{settings.holdout_seed}:{trace_id}".encode()).hexdigest()
    return "holdout" if int(digest, 16) % 1000 < settings.holdout_fraction * 1000 else "tune"


def labeling_order(run: str, settings: Settings = SETTINGS) -> list[GenerationRecord]:
    """Passed items in a fixed shuffled order, so the first 30 spread across categories."""
    items = passed_items(run)
    random.Random(settings.holdout_seed).shuffle(items)
    return items


def format_item(rec: GenerationRecord) -> str:
    it = rec.item
    assert it is not None

    def numbered(xs: list[str]) -> str:
        return "\n".join(f"  {i}. {x}" for i, x in enumerate(xs, 1))

    return (
        f"── {rec.trace_id} · {rec.category.value} ──\n"
        f"QUESTION: {it.question}\n"
        f"PROBLEM:  {it.equipment_problem}\n\n"
        f"ANSWER:\n{it.answer}\n\n"
        f"TOOLS:\n{numbered(it.tools_required)}\n"
        f"STEPS:\n{numbered(it.steps)}\n"
        f"SAFETY:\n  {it.safety_info}\n"
        f"TIPS:\n{numbered(it.tips)}\n"
    )


def load_human(run: str) -> list[LabelRecord]:
    return list(jsonl.read(RunPaths(run).human, LabelRecord))


def _ask_dim(ask: Callable[[str], str], i: int, dim: str) -> int:
    while True:
        a = ask(f"D{i} {dim} — pass? [y/n/q] ").strip().lower()
        if a == "q":
            raise _Quit
        if a in ("y", "n"):
            return int(a == "y")


def label(
    run: str,
    ask: Callable[[str], str] = input,
    target: int | None = None,
    settings: Settings = SETTINGS,
    show: Callable[[str], None] = show_on_clear_screen,
    split: Literal["tune", "holdout"] | None = None,
) -> int:
    """Label until the run has `target` human labels; returns how many were saved now.

    Each item goes to `show` with a `[n/target]` prefix. The notebook passes a function
    that clears the cell first, so only the item being labelled is on screen.
    `split` puts every new label in that split (e.g. a fresh holdout set after the old one
    has shaped the rubric); by default each label's split comes from `split_for`.
    """
    target = settings.human_label_target if target is None else target
    path = RunPaths(run).human
    done = {r.trace_id for r in load_human(run)}
    saved = 0
    try:
        for rec in labeling_order(run, settings):
            if len(done) >= target:
                break
            if rec.trace_id in done:
                continue
            show(f"[{len(done) + 1}/{target}] {format_item(rec)}")
            scores = {d: _ask_dim(ask, i, d) for i, d in enumerate(DIMENSIONS, 1)}
            jsonl.append(
                path,
                LabelRecord(
                    trace_id=rec.trace_id,
                    labeler="human",
                    split=split or split_for(rec.trace_id, settings),
                    **scores,
                ),
            )
            done.add(rec.trace_id)
            saved += 1
    except (_Quit, KeyboardInterrupt):
        print("stopped; the current item was not saved")
    labels = load_human(run)
    holdout = sum(r.split == "holdout" for r in labels)
    print(f"{run}: {len(labels)}/{target} labelled ({holdout} holdout)")
    return saved


def review(
    run: str,
    dims: tuple[str, ...] = DIMENSIONS,
    ask: Callable[[str], str] = input,
    show: Callable[[str], None] = show_on_clear_screen,
    view: Callable[[GenerationRecord], str] = format_item,
    start: int = 1,
    only: Collection[str] | None = None,
) -> int:
    """Re-check items already labelled, on `dims`; returns how many scores changed.

    For a second, more careful pass or after a rubric rule changes. Each item is shown
    through `view` with its current scores, then each dim is asked in turn: y/n sets it,
    Enter keeps it, q stops. An item's changes are saved when its last dim is answered,
    so q discards only the item in progress. `start` resumes at item n (1-based). `only`
    limits the review to items whose number ("041", the end of the trace ID) is listed.
    Splits and dims not reviewed are left as they were.
    """
    unknown = [d for d in dims if d not in DIMENSIONS]
    if unknown:
        raise ValueError(f"unknown dimension(s) {unknown}; expected some of {DIMENSIONS}")
    number = {d: i for i, d in enumerate(DIMENSIONS, 1)}
    path = RunPaths(run).human
    labels = load_human(run)
    items = {r.trace_id: r for r in passed_items(run)}
    changed = 0
    try:
        for n, lab in enumerate(labels, 1):
            if n < start:
                continue
            if only is not None and lab.trace_id.rsplit("-", 1)[1] not in only:
                continue
            word = {d: "pass" if getattr(lab, d) == 1 else "fail" for d in dims}
            current = ", ".join(f"D{number[d]} {word[d]}" for d in dims)
            show(f"[{n}/{len(labels)}] {view(items[lab.trace_id])}\ncurrent: {current}")
            updates = {}
            for d in dims:
                prompt = f"D{number[d]} {d} — pass? [y/n, Enter keeps {word[d]}, q stops] "
                while (a := ask(prompt).strip().lower()) not in ("y", "n", "", "q"):
                    pass
                if a == "q":
                    raise _Quit
                if a and int(a == "y") != getattr(lab, d):
                    updates[d] = int(a == "y")
            if updates:
                data = lab.model_dump(exclude={"overall_pass"})
                labels[n - 1] = LabelRecord.model_validate({**data, **updates})
                jsonl.write_all(path, labels)
                changed += len(updates)
    except (_Quit, KeyboardInterrupt):
        print(f"stopped at item {n}; its changes were not saved")
    print(f"{run}: {changed} score(s) changed")
    return changed


def review_dim(
    run: str,
    dim: str,
    ask: Callable[[str], str] = input,
    show: Callable[[str], None] = show_on_clear_screen,
    view: Callable[[GenerationRecord], str] = format_item,
    only: Collection[str] | None = None,
) -> int:
    """`review` on one dimension, e.g. after a rule for that dimension changes."""
    return review(run, (dim,), ask=ask, show=show, view=view, only=only)


def run(
    run_name: str, target: int | None = None, split: Literal["tune", "holdout"] | None = None
) -> None:
    """Label until the run has `target` human labels (default: Settings.human_label_target).

    `split` puts every new label in that split instead of the hashed one.
    """
    label(run_name, target=target, split=split)

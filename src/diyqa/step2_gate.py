"""Step 2: data-quality gate (first pass, before any labeling).

Per item (dropped on fail): the schema check (did Step 1 get a valid QAItem?) and the
`gate_checks.precheck`. Per batch: dedup with `gate_checks.normalize_question`, and each
category's share of the passed items >= Settings.min_category_share.
Writes step2_gate.jsonl (one GateResult per generated record) and step2_report.json.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable

from diyqa import gate_checks, jsonl
from diyqa.config import SETTINGS, RunPaths, Settings
from diyqa.schemas import Category, GateReport, GateResult, GenerationRecord, QAItem
from diyqa.step1_generate import load_generated

Precheck = Callable[[QAItem], dict[str, bool]]
Normalize = Callable[[str], str]


def _checks(rec: GenerationRecord, precheck: Precheck) -> dict[str, bool]:
    if rec.item is None:
        return {"schema": False}
    try:
        result = precheck(rec.item)
    except Exception as e:
        raise ValueError(f"precheck raised on {rec.trace_id}: {type(e).__name__}: {e}") from e
    if not isinstance(result, dict) or not all(
        isinstance(k, str) and isinstance(v, bool) for k, v in result.items()
    ):
        raise ValueError(f"precheck must return dict[str, bool]; got {result!r} for {rec.trace_id}")
    return {"schema": True, **result}


def _key(rec: GenerationRecord, normalize_question: Normalize) -> str:
    try:
        key = normalize_question(rec.item.question)
    except Exception as e:
        raise ValueError(
            f"normalize_question raised on {rec.trace_id}: {type(e).__name__}: {e}"
        ) from e
    if not isinstance(key, str):
        raise ValueError(  # noqa: TRY004 — one error type for every bad check function
            f"normalize_question must return str; got {key!r} for {rec.trace_id}"
        )
    return key


def run_gate(
    run: str, precheck: Precheck, normalize_question: Normalize, settings: Settings = SETTINGS
) -> GateReport:
    paths = RunPaths(run)
    records = load_generated(run)
    if not records:
        paths.require(paths.generated)
    results: list[GateResult] = []
    seen: dict[str, str] = {}
    dropped: Counter[str] = Counter()
    kept: list[GenerationRecord] = []
    for rec in records:
        checks = _checks(rec, precheck)
        dropped.update(name for name, ok in checks.items() if not ok)
        duplicate_of = None
        if all(checks.values()):
            key = _key(rec, normalize_question)
            duplicate_of = seen.get(key)
            if duplicate_of is None:
                seen[key] = rec.trace_id
                kept.append(rec)
        results.append(GateResult(trace_id=rec.trace_id, checks=checks, duplicate_of=duplicate_of))
    counts = {c: sum(r.category == c for r in kept) for c in Category}
    shares = {c: (counts[c] / len(kept) if kept else 0.0) for c in Category}
    report = GateReport(
        run=run,
        total=len(records),
        passed=len(kept),
        dropped_per_check=dict(dropped) | {"schema": dropped.get("schema", 0)},
        duplicates_removed=sum(r.duplicate_of is not None for r in results),
        category_counts=counts,
        category_shares=shares,
        min_share=settings.min_category_share,
        distribution_ok=bool(kept)
        and all(s >= settings.min_category_share for s in shares.values()),
    )
    jsonl.write_all(paths.gate, results)
    paths.gate_report.write_text(report.model_dump_json(indent=2), encoding="utf-8")
    return report


def load_gate(run: str) -> list[GateResult]:
    paths = RunPaths(run)
    return list(jsonl.read(paths.require(paths.gate), GateResult))


def passed_items(run: str) -> list[GenerationRecord]:
    """Generated records that cleared the gate, in file order."""
    ok = {g.trace_id for g in load_gate(run) if g.passed}
    return [r for r in load_generated(run) if r.trace_id in ok]


def run(run_name: str) -> None:
    report = run_gate(run_name, gate_checks.precheck, gate_checks.normalize_question)
    print(
        f"passed {report.passed} of {report.total} · duplicates {report.duplicates_removed} "
        f"· distribution ok: {report.distribution_ok}"
    )
    for check, dropped in sorted(report.dropped_per_check.items()):
        if dropped:
            print(f"  dropped by {check}: {dropped}")

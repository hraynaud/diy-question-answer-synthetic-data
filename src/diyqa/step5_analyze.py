"""Step 5: analysis.

Joins Steps 1-4 into one trace record per item (traces.jsonl), then computes, per segment
(all, each category, each generator prompt version): judge and human pass rates with the
owner's `pass_rates`, and human/judge agreement with the owner's `agreement`, reported
for all human labels, the tune split and the holdout split. Writes step5_metrics.json.
Charts are in diyqa.charts.
"""

from __future__ import annotations

import json
from collections import defaultdict
from collections.abc import Callable
from typing import Any

from diyqa import jsonl
from diyqa.config import SETTINGS, RunPaths, Settings
from diyqa.schemas import DIMENSIONS, GateReport, GenerationRecord, LabelRecord, TraceRecord
from diyqa.step1_generate import load_generated
from diyqa.step2_gate import load_gate
from diyqa.step3_label import load_human
from diyqa.step4_judge import load_judge

PassRates = Callable[[list[LabelRecord]], dict[str, float]]
Agreement = Callable[[list[LabelRecord], list[LabelRecord]], dict[str, float]]


def build_traces(run: str, judge_version: str) -> list[TraceRecord]:
    gates = {g.trace_id: g for g in load_gate(run)}
    judged = {r.trace_id: r for r in load_judge(run, judge_version)}
    humans = {r.trace_id: r for r in load_human(run)}
    traces = []
    for rec in load_generated(run):
        h, j = humans.get(rec.trace_id), judged.get(rec.trace_id)
        agree = {d: getattr(h, d) == getattr(j, d) for d in DIMENSIONS} if h and j else None
        traces.append(
            TraceRecord(
                trace_id=rec.trace_id,
                run=run,
                category=rec.category,
                prompt_variant=rec.prompt_variant,
                generator_model=rec.model,
                generated_at=rec.timestamp,
                gate=gates.get(rec.trace_id),
                human=h,
                judge=j,
                agreement=agree,
            )
        )
    jsonl.write_all(RunPaths(run).traces, traces)
    return traces


def _checked(name: str, result: Any, keys: set[str]) -> dict[str, float]:
    ok = (
        isinstance(result, dict)
        and set(result) == keys
        and all(isinstance(v, int | float) and 0 <= v <= 1 for v in result.values())
    )
    if not ok:
        raise ValueError(
            f"{name} must return a dict with keys {sorted(keys)} and values 0-1; got {result!r}"
        )
    return {k: float(v) for k, v in result.items()}


def _segments(
    labels: list[LabelRecord], recs: dict[str, GenerationRecord]
) -> dict[str, list[LabelRecord]]:
    groups: dict[str, list[LabelRecord]] = defaultdict(list)
    for lab in labels:
        rec = recs[lab.trace_id]
        for seg in ("all", f"category:{rec.category.value}", f"variant:{rec.prompt_variant}"):
            groups[seg].append(lab)
    return dict(groups)


def analyze(
    run: str,
    judge_version: str,
    pass_rates: PassRates,
    agreement: Agreement,
    settings: Settings = SETTINGS,
) -> dict:
    paths = RunPaths(run)
    judged = load_judge(run, judge_version)
    traces = build_traces(run, judge_version)
    passed = {t.trace_id for t in traces if t.gate is not None and t.gate.passed}
    recs = {r.trace_id: r for r in load_generated(run)}
    judged = [r for r in judged if r.trace_id in passed]
    humans = [r for r in load_human(run) if r.trace_id in passed]
    rate_keys = {*DIMENSIONS, "overall"}

    def rates(groups: dict[str, list[LabelRecord]]) -> dict[str, dict[str, float]]:
        return {s: _checked("pass_rates", pass_rates(ls), rate_keys) for s, ls in groups.items()}

    judged_ids = {r.trace_id for r in judged}
    splits = {
        "all": humans,
        "tune": [h for h in humans if h.split == "tune"],
        "holdout": [h for h in humans if h.split == "holdout"],
    }
    agree: dict[str, dict[str, float] | None] = {}
    for name, hs in splits.items():
        shared = [h for h in hs if h.trace_id in judged_ids]
        agree[name] = (
            _checked("agreement", agreement(shared, judged), set(DIMENSIONS)) if shared else None
        )

    judge_seg = rates(_segments(judged, recs)) if judged else {}
    holdout = agree["holdout"]
    targets = {
        d: judge_seg.get("all", {}).get(d, 0.0) >= settings.dim_targets[d] for d in DIMENSIONS
    }
    targets["overall"] = judge_seg.get("all", {}).get("overall", 0.0) >= 0.80
    targets["agreement_holdout"] = (
        {d: holdout[d] >= settings.agreement_target for d in DIMENSIONS} if holdout else None
    )
    gate = GateReport.model_validate_json(paths.require(paths.gate_report).read_text())
    metrics = {
        "run": run,
        "judge_version": judge_version,
        "generator_versions": sorted({recs[t].prompt_variant for t in passed}),
        "gate": json.loads(gate.model_dump_json()),
        "judge_by_segment": judge_seg,
        "human_by_segment": rates(_segments(humans, recs)) if humans else {},
        "agreement": agree,
        "agreement_counts": {
            k: sum(h.trace_id in judged_ids for h in v) for k, v in splits.items()
        },
        "targets_met": targets,
    }
    paths.metrics.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(f"{run} · judge {judge_version}: {len(judged)} judged, {len(humans)} human labels")
    return metrics


def run(run_name: str, judge_version: str, compare_to: str | None = None) -> None:
    raise NotImplementedError("CLI wiring comes after the notebook")

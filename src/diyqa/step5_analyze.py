"""Step 5: analysis.

Joins Steps 1-4 into one trace record per item (traces.<judge version>.jsonl), then computes, per segment
(all, each category, each generator prompt version): judge and human pass rates with the
`metrics.pass_rates`, and human/judge agreement with `metrics.agreement`, reported
for all human labels, the tune split and the holdout split, with `metrics.catch_counts`
(fails caught, passes kept) per split. Agreement is also reported per segment, over all
human labels. Writes step5_metrics.<judge version>.json.
Charts are in diyqa.charts.
"""

from __future__ import annotations

import json
from collections import defaultdict
from collections.abc import Callable
from typing import Any

from diyqa import charts, jsonl
from diyqa.config import SETTINGS, RunPaths, Settings
from diyqa.metrics import agreement, catch_counts, pass_rates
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
    jsonl.write_all(RunPaths(run).traces(judge_version), traces)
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
    caught: dict[str, dict[str, dict[str, int]]] = {}
    for name, hs in splits.items():
        shared = [h for h in hs if h.trace_id in judged_ids]
        agree[name] = (
            _checked("agreement", agreement(shared, judged), set(DIMENSIONS)) if shared else None
        )
        caught[name] = catch_counts(shared, judged)

    agree_seg: dict[str, dict[str, float]] = {}
    agree_seg_counts: dict[str, int] = {}
    shared_all = [h for h in humans if h.trace_id in judged_ids]
    for seg, hs in _segments(shared_all, recs).items():
        agree_seg[seg] = _checked("agreement", agreement(hs, judged), set(DIMENSIONS))
        agree_seg_counts[seg] = len(hs)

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
        "agreement_by_segment": agree_seg,
        "agreement_counts_by_segment": agree_seg_counts,
        "judge_vs_human": caught,
        "targets_met": targets,
    }
    paths.metrics(judge_version).write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(f"{run} · judge {judge_version}: {len(judged)} judged, {len(humans)} human labels")
    return metrics


def run(run_name: str, judge_version: str) -> dict:
    """Analyze the run, print the summary table and save the charts. Returns the metrics."""
    metrics = analyze(run_name, judge_version, pass_rates, agreement)
    print(f"failure rate (judge): {1 - metrics['judge_by_segment']['all']['overall']:.0%}")
    print(summary_table(metrics))
    chart_paths = (
        charts.dimension_pass_rates(metrics),
        charts.segment_heatmap(metrics),
        charts.agreement_chart({judge_version: metrics}),
        charts.distribution_chart(metrics),
    )
    for path in chart_paths:
        print(f"chart: {path}")
    return metrics


def summary_table(metrics: dict) -> str:
    """Rows: the 6 dimensions and overall. Columns: judge and human pass rates (all items),
    and human/judge agreement on the tune and holdout labels. "-" where there is no value."""
    columns = {
        "judge": metrics["judge_by_segment"].get("all"),
        "human": metrics["human_by_segment"].get("all"),
        "agree tune": metrics["agreement"]["tune"],
        "agree holdout": metrics["agreement"]["holdout"],
    }
    lines = [f"{'dimension':<24}" + "".join(f"{name:>15}" for name in columns)]
    for row in (*DIMENSIONS, "overall"):
        cells = ""
        for values in columns.values():
            value = values.get(row) if values else None
            cells += f"{'-' if value is None else f'{value:.0%}':>15}"
        lines.append(f"{row:<24}{cells}")
    counts = metrics["agreement_counts"]
    lines.append(f"agreement labels: tune {counts['tune']}, holdout {counts['holdout']}")
    lines.append("")
    lines.append(catch_table(metrics))
    lines.append("")
    lines.append(segment_agreement_table(metrics))
    return "\n".join(lines)


def segment_agreement_table(metrics: dict) -> str:
    """Rows: the 6 dimensions. Columns: human/judge agreement per category, over all human
    labels; each header gives the number of items labelled by both."""
    agree = metrics.get("agreement_by_segment", {})
    counts = metrics.get("agreement_counts_by_segment", {})
    categories = sorted(seg for seg in agree if seg.startswith("category:"))
    headers = [f"{seg.removeprefix('category:')} (n={counts[seg]})" for seg in categories]
    lines = ["agreement by category (all human labels)"]
    lines.append(f"{'dimension':<24}" + "".join(f"{h:>20}" for h in headers))
    for dimension in DIMENSIONS:
        cells = "".join(f"{agree[seg][dimension]:>20.0%}" for seg in categories)
        lines.append(f"{dimension:<24}{cells}")
    return "\n".join(lines)


def catch_table(metrics: dict) -> str:
    """Rows: the 6 dimensions. Columns, for tune then holdout: of the human's fails, how many
    the judge also fails ("fails caught"); of the human's passes, how many it also passes
    ("passes kept"). Shown as caught/total."""
    columns = []
    for split in ("tune", "holdout"):
        counts = metrics["judge_vs_human"][split]
        columns.append((f"{split} fails caught", counts, "caught", "fails"))
        columns.append((f"{split} passes kept", counts, "kept", "passes"))
    lines = [f"{'dimension':<24}" + "".join(f"{name:>22}" for name, *_ in columns)]
    for dimension in DIMENSIONS:
        cells = ""
        for _, counts, hit, total in columns:
            cell = counts[dimension]
            cells += f"{f'{cell[hit]}/{cell[total]}':>22}"
        lines.append(f"{dimension:<24}{cells}")
    return "\n".join(lines)

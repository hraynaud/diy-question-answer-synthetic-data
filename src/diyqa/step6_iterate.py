"""Step 6: iteration helpers. The prompt changes themselves are made by hand, as new files.

Phase A (judge): `worst_agreement` lists dimensions by holdout agreement, lowest first.
Phase B (generator): `rank_segments` lists categories by overall pass rate, lowest first,
with each one's worst dimension. `compare` gives the before/after improvement ratio,
`log_iteration` records each change, and `rerun_auto` generates, gates and judges a new run
(labeling stays a separate, interactive step).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path

from diyqa import charts
from diyqa.config import ITERATION_LOG, SETTINGS, RunPaths, Settings
from diyqa.llm import LLMClient
from diyqa.metrics import agreement, pass_rates
from diyqa.schemas import DIMENSIONS, GateReport
from diyqa.step1_generate import GenerationJob, generate
from diyqa.step2_gate import Normalize, Precheck, run_gate
from diyqa.step4_judge import judge
from diyqa.step5_analyze import analyze


def improvement(baseline_failure_rate: float, corrected_failure_rate: float) -> float:
    if baseline_failure_rate <= 0:
        raise ValueError("baseline failure rate must be > 0")
    return (baseline_failure_rate - corrected_failure_rate) / baseline_failure_rate


@dataclass(frozen=True)
class SegmentRank:
    segment: str
    overall: float
    worst_dim: str
    worst_rate: float


def worst_agreement(metrics: dict) -> list[tuple[str, float]]:
    holdout = metrics["agreement"].get("holdout")
    if not holdout:
        raise ValueError("no holdout agreement yet: label more items (Section 3) and analyze")
    return sorted(((d, holdout[d]) for d in DIMENSIONS), key=lambda p: (p[1], p[0]))


def rank_segments(metrics: dict) -> list[SegmentRank]:
    ranks = []
    for seg, rates in metrics["judge_by_segment"].items():
        if not seg.startswith("category:"):
            continue
        worst = min(DIMENSIONS, key=lambda d: rates[d])
        ranks.append(SegmentRank(seg, rates["overall"], worst, rates[worst]))
    return sorted(ranks, key=lambda r: (r.overall, r.worst_rate))


def failure_rate(metrics: dict) -> float:
    return 1 - metrics["judge_by_segment"]["all"]["overall"]


def _before_after(before: dict, after: dict) -> dict[str, dict[str, float]]:
    return {k: {"before": before[k], "after": after[k]} for k in (*DIMENSIONS, "overall")}


def compare(baseline_metrics: dict, corrected_metrics: dict) -> dict:
    """Before/after for the generator fix. Both runs must be scored by the same judge version."""
    jb, jc = baseline_metrics.get("judge_version"), corrected_metrics.get("judge_version")
    if jb != jc:
        raise ValueError(
            f"judge versions differ: baseline {jb}, corrected {jc}; "
            f"re-judge the baseline with {jc} (section 4) before comparing"
        )
    base, fix = failure_rate(baseline_metrics), failure_rate(corrected_metrics)
    ratio = improvement(base, fix)
    hb = baseline_metrics.get("human_by_segment", {}).get("all")
    hc = corrected_metrics.get("human_by_segment", {}).get("all")
    return {
        "baseline_run": baseline_metrics["run"],
        "corrected_run": corrected_metrics["run"],
        "baseline_judge": jb,
        "corrected_judge": jc,
        "baseline_failure": base,
        "corrected_failure": fix,
        "improvement": ratio,
        "meets_target": ratio >= 0.80,
        "judge": _before_after(
            baseline_metrics["judge_by_segment"]["all"],
            corrected_metrics["judge_by_segment"]["all"],
        ),
        "human": _before_after(hb, hc) if hb and hc else None,
    }


def _pct(x: float | None) -> str:
    return "-" if x is None else f"{x:.0%}"


def log_iteration(
    iteration_number: int,
    title: str,
    phase: str,
    change: str,
    hypothesis: str,
    result: str,
    decision: str,
    next_step: str,
    min_agreement: float | None,
    failure_rate: float | None,
    path: Path = ITERATION_LOG,
) -> None:
    """Add a row to the summary table and an `### Iteration N` block (the brief's format)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    sep = next(i for i, ln in enumerate(lines) if ln.startswith("|---"))
    end = sep + 1
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    row = f"| {iteration_number} | {phase} | {change} | {_pct(min_agreement)} | {_pct(failure_rate)} | {decision} |"
    lines.insert(end, row)
    block = [
        "",
        f"### Iteration {iteration_number}: {title}",
        f"- **Date**: {date.today().isoformat()}",
        f"- **Change**: {change}",
        f"- **Hypothesis**: {hypothesis}",
        f"- **Result**: {result}",
        f"- **Decision**: {decision}",
        f"- **Next step**: {next_step}",
    ]
    path.write_text("\n".join(lines + block) + "\n", encoding="utf-8")


def rerun_auto(
    run: str,
    prompt_version: str,
    judge_version: str,
    num_items_to_generate: int,
    precheck: Precheck,
    normalize_question: Normalize,
    gen_client: LLMClient,
    gen_model: str,
    judge_client: LLMClient,
    judge_model: str,
    settings: Settings = SETTINGS,
) -> GateReport:
    """Steps 1, 2 and 4 on a new run. Label it (Section 3), then analyze it (Section 5)."""
    if RunPaths(run).generated.exists():
        raise ValueError(f"run {run!r} already has generated items: pick a new run name")
    generate(
        GenerationJob.create(run, prompt_version, gen_client, gen_model, settings),
        num_items_to_generate,
    )
    report = run_gate(run, precheck, normalize_question, settings)
    judge(run, judge_version, judge_client, judge_model, settings)
    return report


def phase_a(run: str, judge_version: str) -> None:
    """Print the dimensions by holdout agreement, lowest first: fix the judge there."""
    metrics = analyze(run, judge_version, pass_rates, agreement)
    print("holdout agreement, lowest first:")
    for dimension, rate in worst_agreement(metrics):
        print(f"  {dimension:<24}{rate:>6.0%}")


def phase_b(run: str, judge_version: str) -> None:
    """Print the categories by judge overall pass rate, lowest first, with each worst dimension."""
    metrics = analyze(run, judge_version, pass_rates, agreement)
    print("categories by overall pass rate (judge), lowest first:")
    for rank in rank_segments(metrics):
        print(
            f"  {rank.segment:<28} overall {rank.overall:>4.0%} · "
            f"worst {rank.worst_dim} {rank.worst_rate:.0%}"
        )


def report_comparison(baseline_run: str, corrected_metrics: dict) -> dict:
    """Score the baseline with the corrected run's judge version, print before/after and
    save the before/after chart."""
    baseline = analyze(baseline_run, corrected_metrics["judge_version"], pass_rates, agreement)
    result = compare(baseline, corrected_metrics)
    print(
        f"failure {result['baseline_failure']:.0%} -> {result['corrected_failure']:.0%} · "
        f"improvement {result['improvement']:.2f} · meets target: {result['meets_target']}"
    )
    print(f"chart: {charts.before_after(baseline, corrected_metrics)}")
    return result

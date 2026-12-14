"""The brief's charts. Each saves a PNG under visualizations/ and returns its path.

Charts built from judge labels carry the judge version in the file name, so Phase A
reruns never overwrite an earlier version's charts. The distribution chart doesn't use
the judge, so it is named by run only.

Rates use a sequential colour scale; agreement uses a diverging one centred on the
0.80 target.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from matplotlib.colors import TwoSlopeNorm

from diyqa import config
from diyqa.config import SETTINGS, Settings
from diyqa.schemas import DIMENSIONS

SHORT = {
    "answer_completeness": "D1 completeness",
    "safety_specificity": "D2 safety",
    "tool_realism": "D3 tools",
    "scope_appropriateness": "D4 scope",
    "context_clarity": "D5 context",
    "tip_usefulness": "D6 tips",
}
LABELS = [SHORT[d] for d in DIMENSIONS]
HATCHES = ("", "//", "..", "xx", "\\\\")  # tells judge versions apart; colour shows the value


def _save(fig, name: str) -> Path:
    config.VIZ_DIR.mkdir(parents=True, exist_ok=True)
    path = config.VIZ_DIR / name
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def dimension_pass_rates(metrics: dict) -> Path:
    rates = metrics["judge_by_segment"]["all"]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    vals = [rates[d] for d in DIMENSIONS]
    bars = ax.bar(LABELS, vals, color=plt.cm.Blues(np.array(vals) * 0.6 + 0.35))
    ax.bar_label(bars, fmt="%.0f%%", labels=[f"{v:.0%}" for v in vals])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Pass rate (LLM judge)")
    ax.set_title(
        f"Pass rate per dimension — run {metrics['run']}, judge {metrics['judge_version']}"
        f" · overall {rates['overall']:.0%}"
    )
    return _save(fig, f"{metrics['run']}-{metrics['judge_version']}-pass-rates.png")


def segment_heatmap(metrics: dict) -> Path:
    segs = sorted(s for s in metrics["judge_by_segment"] if s.startswith("category:"))
    data = np.array([[metrics["judge_by_segment"][s][d] for d in DIMENSIONS] for s in segs])
    fig, ax = plt.subplots(figsize=(9, 0.6 * len(segs) + 2))
    sns.heatmap(
        data,
        annot=True,
        fmt=".0%",
        cmap="Blues",
        vmin=0,
        vmax=1,
        ax=ax,
        xticklabels=LABELS,
        yticklabels=[s.split(":", 1)[1] for s in segs],
        cbar_kws={"label": "Pass rate"},
    )
    ax.tick_params(axis="y", rotation=0)
    ax.set_xlabel("Dimension")
    ax.set_ylabel("Category")
    ax.set_title(f"Pass rate by category and dimension — run {metrics['run']} (LLM judge)")
    return _save(fig, f"{metrics['run']}-{metrics['judge_version']}-segment-heatmap.png")


def agreement_chart(metrics_by_version: dict[str, dict], split: str = "holdout") -> Path:
    versions = list(metrics_by_version)
    fig, ax = plt.subplots(figsize=(10, 4.5))
    width = 0.8 / len(versions)
    norm = TwoSlopeNorm(vmin=0.4, vcenter=SETTINGS.agreement_target, vmax=1.0)
    x = np.arange(len(DIMENSIONS))
    for i, v in enumerate(versions):
        agree = metrics_by_version[v]["agreement"].get(split) or dict.fromkeys(DIMENSIONS, 0.0)
        vals = np.array([agree[d] for d in DIMENSIONS])
        bars = ax.bar(
            x + i * width,
            vals,
            width,
            label=f"judge {v}",
            color=plt.cm.RdYlGn(norm(np.clip(vals, 0.4, 1.0))),
            edgecolor="black",
            hatch=HATCHES[i % len(HATCHES)],
        )
        ax.bar_label(bars, labels=[f"{a:.0%}" for a in vals], fontsize=8)
    ax.axhline(SETTINGS.agreement_target, ls="--", color="grey", label="80% target")
    ax.set_xticks(x + width * (len(versions) - 1) / 2, LABELS)
    ax.set_ylim(0, 1.12)
    ax.set_ylabel(f"Human/judge agreement ({split})")
    run = next(iter(metrics_by_version.values()))["run"]
    ax.set_title(f"Human vs LLM agreement per dimension — run {run}, {split} labels")
    ax.legend(loc="lower right")
    versions_tag = "-".join(versions)
    return _save(fig, f"{run}-{versions_tag}-agreement.png")


def distribution_chart(metrics: dict, settings: Settings = SETTINGS) -> Path:
    cats = list(settings.benchmark_counts)
    gen = [metrics["gate"]["category_counts"].get(c, 0) for c in cats]
    bench = [settings.benchmark_counts[c] for c in cats]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    for ax, vals, title in (
        (axes[0], gen, f"Generated (run {metrics['run']}, after gate)"),
        (axes[1], bench, "Benchmark"),
    ):
        total = sum(vals) or 1
        bars = ax.bar(cats, vals, color=sns.color_palette("Blues", len(cats)))
        ax.bar_label(bars, labels=[f"{v}\n{v / total:.0%}" for v in vals])
        ax.axhline(total * 0.2, ls="--", color="grey")
        ax.set_title(title)
        ax.set_xlabel("Category")
        ax.set_ylabel("Items")
        ax.set_ylim(0, max(vals) * 1.3 if max(vals) else 1)
    fig.suptitle(
        f"Category distribution vs benchmark (dashed = 20%) · Benchmark: "
        f"{settings.benchmark_source}"
    )
    return _save(fig, f"{metrics['run']}-distribution.png")


def before_after(baseline: dict, corrected: dict) -> Path:
    b = baseline["judge_by_segment"]["all"]
    c = corrected["judge_by_segment"]["all"]
    keys = [*DIMENSIONS, "overall"]
    x = np.arange(len(keys))
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.bar(
        x - 0.2, [b[k] for k in keys], 0.4, label=f"baseline ({baseline['run']})", color="#9ecae1"
    )
    ax.bar(
        x + 0.2, [c[k] for k in keys], 0.4, label=f"corrected ({corrected['run']})", color="#08519c"
    )
    ax.set_xticks(x, [*LABELS, "overall"])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Pass rate (LLM judge)")
    ax.set_title("Before / after correction, per dimension")
    ax.legend(loc="lower right")
    return _save(fig, f"{corrected['run']}-{corrected['judge_version']}-before-after.png")

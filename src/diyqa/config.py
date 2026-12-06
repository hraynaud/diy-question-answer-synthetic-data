"""Settings and file layout. Change models and thresholds here, not in step code."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROMPTS_DIR = ROOT / "prompts"
RUNS_DIR = ROOT / "runs"
VIZ_DIR = ROOT / "visualizations"
ITERATION_LOG = ROOT / "iteration-log.md"


@dataclass(frozen=True)
class Settings:
    # instructor.from_provider strings, e.g. "anthropic/claude-sonnet-5-5"
    generator_model: str = "anthropic/claude-haiku-5-5"
    judge_model: str = "anthropic/claude-sonnet-5-5"
    generator_temperature: float = 0.9
    judge_temperature: float = 0.0  # must stay below the generator's
    max_retries: int = 3
    request_delay_s: float = 0.5  # simple rate limiting between calls

    items_per_run: int = 60  # >= 50 after the gate
    min_category_share: float = 0.18  # 20% benchmark split, with tolerance
    dedup_threshold: float = 0.92  # similarity above this = duplicate

    # TODO: the description leaves the dataset id blank; fill in from the course page.
    benchmark_dataset: str = ""

    agreement_target: float = 0.80
    dim_targets: dict[str, float] = field(
        default_factory=lambda: {
            "answer_completeness": 0.85,
            "safety_specificity": 0.90,
            "tool_realism": 0.95,
            "scope_appropriateness": 0.95,
            "context_clarity": 0.90,
            "tip_usefulness": 0.85,
        }
    )


SETTINGS = Settings()


@dataclass(frozen=True)
class RunPaths:
    """Every file one run writes. Baseline and corrected runs live in separate folders."""

    run: str

    @property
    def dir(self) -> Path:
        return RUNS_DIR / self.run

    @property
    def generated(self) -> Path:
        return self.dir / "step1_generated.jsonl"

    @property
    def gate(self) -> Path:
        return self.dir / "step2_gate.jsonl"

    @property
    def gate_report(self) -> Path:
        return self.dir / "step2_report.json"

    @property
    def human(self) -> Path:
        return self.dir / "step3_human_labels.jsonl"

    @property
    def judge(self) -> Path:
        return self.dir / "step4_judge_labels.jsonl"

    @property
    def metrics(self) -> Path:
        return self.dir / "step5_metrics.json"

    @property
    def traces(self) -> Path:
        return self.dir / "traces.jsonl"

"""Settings and file layout. Change models and thresholds here, not in step code."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROMPTS_DIR = ROOT / "prompts"
RUNS_DIR = ROOT / "runs"
VIZ_DIR = ROOT / "visualizations"
ITERATION_LOG = ROOT / "iteration-log.md"
_CATEGORIES = ("appliance", "plumbing", "electrical", "hvac", "general")  # = schemas.Category
# The judge prompt frozen at the end of Phase A (D-017); judge, analyze and iterate default to it.
TRUSTED_JUDGE = "v11"


@dataclass(frozen=True)
class Settings:
    # instructor.from_provider strings, e.g. "anthropic/claude-sonnet-5-5"
    # Haiku 5.5 through B6; Opus 5.5 from B7, after two prompt rounds stalled at 25-27%
    # failure. The generator must stay a different model from the judge (Sonnet 5.5).
    generator_model: str = "anthropic/claude-opus-5-5"
    judge_model: str = "anthropic/claude-sonnet-5-5"
    # These models reject a non-default temperature, so the brief's "judge at a lower
    # temperature" can't be set. Effort (low|medium|high|xhigh|max) is the knob they take:
    # how hard the model thinks before answering. The judge's consistency comes from its
    # rubric and structured output; it gets more effort so it reads each item carefully.
    temperature: int = None
    generator_effort: str = "medium"
    judge_effort: str = "high"
    # Room for thinking plus the answer. Raised from 16000 for B6 (3 of 60 B5 items were cut
    # off). The SDK refuses non-streaming calls above about 21333 (its 10-minute estimate).
    max_tokens: int = 21000
    max_retries: int = 3  # Instructor's re-asks when output fails validation
    request_delay_s: float = 0.5  # simple rate limiting between calls
    max_attempts: int = 4  # tries on rate limits and server errors
    backoff_base_s: float = 2.0  # sleep base * 2**attempt between tries

    items_per_run: int = 60  # >= 50 after the gate
    min_category_share: float = 0.18  # 20% benchmark split, with tolerance
    dedup_threshold: float = 0.92  # similarity above this = duplicate

    # Counts checked against the dataset on 2026-12-07 (train + eval): 1,000 per category.
    benchmark_dataset: str = "dipenbhuva/home-diy-repair-qa"
    benchmark_counts: dict[str, int] = field(default_factory=lambda: {c: 1000 for c in _CATEGORIES})
    benchmark_source: str = "dipenbhuva/home-diy-repair-qa (5,000 items)"

    human_label_target: int = 30
    holdout_fraction: float = 1 / 3
    holdout_seed: int = 20261206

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
        return RUNS_DIR / self.run  # module global, read at call time (tests monkeypatch it)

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

    def judge(self, version: str) -> Path:
        """One file per judge prompt version, so Phase A reruns never overwrite."""
        return self.dir / f"step4_judge_labels.{version}.jsonl"

    @staticmethod
    def require(path: Path) -> Path:
        if not path.exists():
            raise FileNotFoundError(f"{path} not found: run the step that writes it first")
        return path

    def metrics(self, judge_version: str) -> Path:
        """One file per judge prompt version, like the judge labels."""
        return self.dir / f"step5_metrics.{judge_version}.json"

    def traces(self, judge_version: str) -> Path:
        """One file per judge prompt version, like the judge labels."""
        return self.dir / f"traces.{judge_version}.jsonl"

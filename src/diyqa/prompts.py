"""Load versioned prompt templates from prompts/ (never hardcode prompts in step code)."""

from __future__ import annotations

from dataclasses import dataclass, field

import yaml

from diyqa.config import PROMPTS_DIR


@dataclass(frozen=True)
class PromptTemplate:
    kind: str  # "generator" or "judge"
    version: str  # file stem, e.g. "v1-baseline"
    system: str
    user: str
    notes: str = ""
    ask_reasons: bool = False  # judge only: also return a reason for each failed dimension
    # generator only: extra text for one category, filled in where the user prompt has
    # {category_notes} (empty for categories without a note)
    category_notes: dict[str, str] = field(default_factory=dict)
    # judge only: the model this prompt runs on, if not settings.judge_model. Lets the same
    # rubric be re-measured on another model under its own version (and its own label file).
    model: str = ""

    def render_user(self, **params: str) -> str:
        return self.user.format(**params)


def load(kind: str, version: str) -> PromptTemplate:
    path = PROMPTS_DIR / kind / f"{version}.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return PromptTemplate(kind=kind, version=version, **data)


def versions(kind: str) -> list[str]:
    return sorted(p.stem for p in (PROMPTS_DIR / kind).glob("*.yaml"))

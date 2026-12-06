"""One place that builds Instructor clients for the generator and the judge.

Instructor retries when the output fails Pydantic validation (max_retries).
TODO (Step 1): add backoff on 429/5xx and the request delay from Settings.
"""

from __future__ import annotations

import instructor

from diyqa.config import SETTINGS


def client_for(model: str) -> instructor.Instructor:
    """`model` is an instructor provider string, e.g. "anthropic/claude-sonnet-5-5"."""
    return instructor.from_provider(model)


def generator_client() -> instructor.Instructor:
    return client_for(SETTINGS.generator_model)


def judge_client() -> instructor.Instructor:
    return client_for(SETTINGS.judge_model)

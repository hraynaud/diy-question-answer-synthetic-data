"""Model calls: one place that builds Instructor clients and makes structured calls.

Instructor re-asks the model when its output fails Pydantic validation (`max_retries`).
`call_structured` adds retries with backoff on rate limits and server errors.
"""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import Any, Protocol

import instructor
from pydantic import BaseModel

from diyqa.config import SETTINGS, Settings


class StructuredClient(Protocol):
    def create_with_completion(self, **kwargs: Any) -> tuple[Any, Any]: ...


def client_for(model: str) -> instructor.Instructor:
    """`model` is an instructor provider string, e.g. "anthropic/claude-sonnet-5-5"."""
    return instructor.from_provider(model)


def generator_client() -> instructor.Instructor:
    return client_for(SETTINGS.generator_model)


def judge_client() -> instructor.Instructor:
    return client_for(SETTINGS.judge_model)


_TRANSIENT_NAMES = ("RateLimit", "Connection", "Timeout")


def is_transient(e: BaseException) -> bool:
    status = getattr(e, "status_code", None)
    if isinstance(status, int) and (status == 429 or status >= 500):
        return True
    return any(n in type(e).__name__ for n in _TRANSIENT_NAMES)


def _raw_text(completion: Any) -> str:
    dump = getattr(completion, "model_dump_json", None)
    return dump() if callable(dump) else repr(completion)


def call_structured[M: BaseModel](
    client: StructuredClient,
    response_model: type[M],
    system: str,
    user: str,
    temperature: float,
    settings: Settings = SETTINGS,
    sleep: Callable[[float], None] = time.sleep,
) -> tuple[M, str]:
    """The parsed object and the raw completion as text."""
    messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    for attempt in range(settings.max_attempts):
        try:
            obj, completion = client.create_with_completion(
                messages=messages,
                response_model=response_model,
                temperature=temperature,
                max_retries=settings.max_retries,
                max_tokens=4096,
            )
        except Exception as e:
            if not is_transient(e) or attempt == settings.max_attempts - 1:
                raise
            sleep(settings.backoff_base_s * 2**attempt)
            continue
        if settings.request_delay_s:
            sleep(settings.request_delay_s)
        return obj, _raw_text(completion)
    raise AssertionError("unreachable")

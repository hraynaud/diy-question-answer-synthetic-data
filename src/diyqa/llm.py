"""Model calls: one place that builds Instructor clients and makes structured calls.

Instructor re-asks the model when its output fails Pydantic validation (`max_retries`).
`ask_llm_for` adds retries with backoff on rate limits and server errors.
"""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Protocol

import instructor
from pydantic import BaseModel

from diyqa.config import SETTINGS, Settings


class LLMClient(Protocol):
    """Anything `ask_llm_for` can send a request to.

    In the pipeline it's an Instructor client (`generator_client()`, `judge_client()`). In tests
    it's `FakeClient`, which returns canned answers, so no test calls the API. Only the one
    method `ask_llm_for` uses is required. If the client also has Instructor's `on`/`off`
    hook methods, `ask_llm_for` uses them to count re-asks; without them the count is 0.
    """

    def create_with_completion(self, **kwargs: Any) -> tuple[Any, Any]: ...


def client_for(model: str) -> instructor.Instructor:
    """`model` is an instructor provider string, e.g. "anthropic/claude-sonnet-5-5"."""
    # JSON_SCHEMA = the API's native structured output; it keeps our output_config.effort.
    return instructor.from_provider(model, mode=instructor.Mode.JSON_SCHEMA)


def generator_client() -> instructor.Instructor:
    return client_for(SETTINGS.generator_model)


def judge_client() -> instructor.Instructor:
    return client_for(SETTINGS.judge_model)


_TRANSIENT_NAMES = ("RateLimit", "Connection", "Timeout")


def _is_transient_one(e: BaseException) -> bool:
    status = getattr(e, "status_code", None)
    if isinstance(status, int) and (status == 429 or status >= 500):
        return True
    return any(n in type(e).__name__ for n in _TRANSIENT_NAMES)


def is_transient(e: BaseException) -> bool:
    """True for rate limits, server errors and network errors, also when Instructor wraps them."""
    seen: set[int] = set()
    cur: BaseException | None = e
    while cur is not None and id(cur) not in seen:
        if _is_transient_one(cur):
            return True
        seen.add(id(cur))
        cur = cur.__cause__ or cur.__context__
    return False


def _raw_text(completion: Any) -> str:
    dump = getattr(completion, "model_dump_json", None)
    return dump() if callable(dump) else repr(completion)


@dataclass(frozen=True)
class LLMReply[M: BaseModel]:
    """What `ask_llm_for` returns: read the fields by name (`reply.parsed`)."""

    parsed: M  # an instance of the response_model class, validated by Pydantic
    raw_response: str  # the full API response as JSON (content, thinking, usage), for the trace
    reasks: int = 0  # answers that failed validation first; each was a billed model call


def ask_llm_for[M: BaseModel](
    client: LLMClient,
    response_model: type[M],
    system: str,
    user: str,
    effort: str,
    settings: Settings = SETTINGS,
    sleep: Callable[[float], None] = time.sleep,
) -> LLMReply[M]:
    """Ask the model for an instance of `response_model`, retrying transient API errors.

    Instructor fires its "parse:error" hook each time an answer fails validation and it
    re-asks; a handler counts those for this call only and the count comes back in the reply.
    """
    reasks = 0

    def count_reask(*_args: Any, **_kwargs: Any) -> None:
        nonlocal reasks
        reasks += 1

    has_hooks = callable(getattr(client, "on", None))
    if has_hooks:
        client.on("parse:error", count_reask)
    try:
        messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        for attempt in range(settings.max_attempts):
            try:
                obj, completion = client.create_with_completion(
                    messages=messages,
                    response_model=response_model,
                    output_config={"effort": effort},
                    max_retries=settings.max_retries,
                    max_tokens=settings.max_tokens,
                )
            except Exception as e:
                if not is_transient(e) or attempt == settings.max_attempts - 1:
                    raise
                sleep(settings.backoff_base_s * 2**attempt)
                continue
            if settings.request_delay_s:
                sleep(settings.request_delay_s)
            return LLMReply(parsed=obj, raw_response=_raw_text(completion), reasks=reasks)
        raise AssertionError("unreachable")
    finally:
        if has_hooks:
            client.off("parse:error", count_reask)

"""Test doubles for model calls. No network."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from pydantic import BaseModel


class FakeStatusError(Exception):
    def __init__(self, status_code: int):
        super().__init__(f"status {status_code}")
        self.status_code = status_code


class FakeCompletion:
    def __init__(self, obj: BaseModel):
        self.obj = obj

    def model_dump_json(self) -> str:
        return '{"fake_completion": ' + self.obj.model_dump_json() + "}"


class FakeClient:
    """Returns or raises the scripted responses in order; records every call's kwargs.

    `reasks[i]` is how many answers call i pretends failed validation before its response:
    it fires Instructor's "parse:error" hook that many times, as the real client would.
    """

    def __init__(self, responses: list[BaseModel | Exception], reasks: list[int] | None = None):
        self.responses = list(responses)
        self.reasks = list(reasks or [])
        self.calls: list[dict[str, Any]] = []
        self.handlers: dict[str, list[Callable[..., None]]] = {}

    def on(self, hook_name: str, handler: Callable[..., None]) -> None:
        self.handlers.setdefault(hook_name, []).append(handler)

    def off(self, hook_name: str, handler: Callable[..., None]) -> None:
        self.handlers[hook_name].remove(handler)

    def create_with_completion(self, **kwargs: Any):
        self.calls.append(kwargs)
        if not self.responses:
            raise AssertionError("FakeClient ran out of scripted responses")
        for _ in range(self.reasks.pop(0) if self.reasks else 0):
            for handler in self.handlers.get("parse:error", []):
                handler(ValueError("fake validation error"), attempt_number=1)
        r = self.responses.pop(0)
        if isinstance(r, Exception):
            raise r
        return r, FakeCompletion(r)

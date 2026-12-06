"""Test doubles for model calls. No network."""

from __future__ import annotations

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
    """Returns or raises the scripted responses in order; records every call's kwargs."""

    def __init__(self, responses: list[BaseModel | Exception]):
        self.responses = list(responses)
        self.calls: list[dict[str, Any]] = []

    def create_with_completion(self, **kwargs: Any):
        self.calls.append(kwargs)
        if not self.responses:
            raise AssertionError("FakeClient ran out of scripted responses")
        r = self.responses.pop(0)
        if isinstance(r, Exception):
            raise r
        return r, FakeCompletion(r)

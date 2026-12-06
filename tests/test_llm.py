from dataclasses import replace

import instructor
import pytest
from fakes import FakeClient, FakeStatusError

from diyqa.config import SETTINGS
from diyqa.llm import call_structured, client_for
from diyqa.schemas import DIMENSIONS, DimScores

FAST = replace(SETTINGS, request_delay_s=0.0)
OBJ = DimScores(**{d: 1 for d in DIMENSIONS})


def _call(client, sleeps=None, settings=FAST):
    rec = sleeps if sleeps is not None else []
    return call_structured(
        client, DimScores, "SYS", "USER", "high", settings=settings, sleep=rec.append
    )


def test_returns_object_and_raw():
    obj, raw = _call(FakeClient([OBJ]))
    assert obj == OBJ
    assert isinstance(raw, str) and raw


def test_retries_429_then_succeeds():
    sleeps: list[float] = []
    client = FakeClient([FakeStatusError(429), OBJ])
    obj, _ = _call(client, sleeps)
    assert obj == OBJ
    assert sleeps == [2.0]


def test_gives_up_after_max_attempts():
    sleeps: list[float] = []
    client = FakeClient([FakeStatusError(503)] * 4)
    with pytest.raises(FakeStatusError):
        _call(client, sleeps)
    assert len(client.calls) == 4
    assert len(sleeps) == 3


def test_non_transient_error_not_retried():
    client = FakeClient([ValueError("bad"), OBJ])
    with pytest.raises(ValueError):
        _call(client)
    assert len(client.calls) == 1


def test_system_and_user_sent():
    client = FakeClient([OBJ])
    _call(client)
    msgs = client.calls[0]["messages"]
    assert {"role": "system", "content": "SYS"} in msgs
    assert {"role": "user", "content": "USER"} in msgs
    assert client.calls[0]["response_model"] is DimScores


def test_sends_effort_and_max_tokens_not_temperature():
    # Sonnet 5.5 / Haiku 5.5 reject non-default temperature; effort is the knob left.
    client = FakeClient([OBJ])
    _call(client)
    kw = client.calls[0]
    assert "temperature" not in kw
    assert kw["output_config"] == {"effort": "high"}
    assert kw["max_tokens"] == FAST.max_tokens == 16000


def test_retries_transient_error_wrapped_by_instructor():
    # Instructor raises its own exception with the API error as the cause.
    wrapped = RuntimeError("InstructorRetryException")
    wrapped.__cause__ = FakeStatusError(429)
    sleeps: list[float] = []
    obj, _ = _call(FakeClient([wrapped, OBJ]), sleeps)
    assert obj == OBJ
    assert sleeps == [2.0]


def test_client_uses_native_structured_output(monkeypatch):
    # JSON_SCHEMA mode merges our output_config.effort with the schema.
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-not-a-key")
    assert client_for("anthropic/claude-sonnet-5-5").mode == instructor.Mode.JSON_SCHEMA

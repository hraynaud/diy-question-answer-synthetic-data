from dataclasses import replace

import pytest
from fakes import FakeClient, FakeStatusError

from diyqa.config import SETTINGS
from diyqa.llm import call_structured
from diyqa.schemas import DIMENSIONS, DimScores

FAST = replace(SETTINGS, request_delay_s=0.0)
OBJ = DimScores(**{d: 1 for d in DIMENSIONS})


def _call(client, sleeps=None, settings=FAST):
    rec = sleeps if sleeps is not None else []
    return call_structured(
        client, DimScores, "SYS", "USER", 0.0, settings=settings, sleep=rec.append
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
    assert client.calls[0]["temperature"] == 0.0
    assert client.calls[0]["response_model"] is DimScores

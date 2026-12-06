import ast
import json

import pytest

from diyqa.config import ROOT

NB = ROOT / "pipeline.ipynb"
OWNER = ("precheck", "normalize_question", "pass_rates", "agreement")


def _code_cells():
    nb = json.loads(NB.read_text())
    return ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]


def _parse(src):
    lines = [ln for ln in src.splitlines() if not ln.lstrip().startswith(("%", "!"))]
    return ast.parse("\n".join(lines))


def test_notebook_cells_parse():
    for src in _code_cells():
        _parse(src)


@pytest.mark.parametrize("name", OWNER)
def test_owner_functions_left_empty(name):
    defs = [
        node
        for src in _code_cells()
        for node in ast.walk(_parse(src))
        if isinstance(node, ast.FunctionDef) and node.name == name
    ]
    assert len(defs) == 1, f"{name} must be defined in exactly one cell"
    body = defs[0].body
    if (
        isinstance(body[0], ast.Expr)
        and isinstance(body[0].value, ast.Constant)
        and isinstance(body[0].value.value, str)
    ):
        body = body[1:]
    assert len(body) == 1
    stmt = body[0]
    is_ellipsis = isinstance(stmt, ast.Expr) and getattr(stmt.value, "value", None) is Ellipsis
    is_raise = isinstance(stmt, ast.Raise)
    assert is_ellipsis or is_raise, f"{name} must be delivered empty"


def test_no_reference_import():
    assert not any("reference" in src for src in _code_cells())


def test_every_owner_function_has_a_check_cell():
    joined = "\n".join(_code_cells())
    for check in (
        "check_precheck(precheck)",
        "check_normalize(normalize_question)",
        "check_pass_rates(pass_rates)",
        "check_agreement(agreement)",
    ):
        assert check in joined

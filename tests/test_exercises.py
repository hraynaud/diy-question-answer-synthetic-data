import reference

from diyqa.exercises import PRECHECK_CASES, check_normalize, check_precheck


def test_reference_precheck_passes_all_cases():
    assert check_precheck(reference.precheck) == 0


def test_reference_normalize_passes_all_cases():
    assert check_normalize(reference.normalize_question) == 0


def test_naive_precheck_fails_some():
    def precheck(item):
        return {"ok": True}

    assert check_precheck(precheck) > 0


def test_raising_function_reported_not_raised(capsys):
    def precheck(item):
        raise RuntimeError("not written yet")

    assert check_precheck(precheck) == len(PRECHECK_CASES)
    assert "not written yet" in capsys.readouterr().out


def test_79_char_case_is_79_chars():
    case = next(c for c in PRECHECK_CASES if "79" in c.name)
    assert len(case.args[0].safety_info) == 79


def test_identity_normalize_fails_some():
    def normalize_question(q):
        return q

    assert check_normalize(normalize_question) > 0

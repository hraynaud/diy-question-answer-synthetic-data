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


def test_reference_pass_rates_passes_all_cases():
    from diyqa.exercises import check_pass_rates

    assert check_pass_rates(reference.pass_rates) == 0


def test_reference_agreement_passes_all_cases():
    from diyqa.exercises import check_agreement

    assert check_agreement(reference.agreement) == 0


def test_agreement_without_overlap_case_present():
    from diyqa.exercises import AGREEMENT_CASES

    assert any(c.raises is ValueError for c in AGREEMENT_CASES)


def test_naive_zip_agreement_fails_some():
    from diyqa.exercises import check_agreement
    from diyqa.schemas import DIMENSIONS

    def agreement(human, judge):
        pairs = list(zip(human, judge, strict=False))
        return {
            d: sum(getattr(h, d) == getattr(j, d) for h, j in pairs) / len(pairs)
            for d in DIMENSIONS
        }

    assert check_agreement(agreement) > 0


def test_expected_raise_passes_only_when_raised():
    from diyqa.exercises import check_pass_rates

    def pass_rates(labels):
        return {}

    assert check_pass_rates(pass_rates) > 0

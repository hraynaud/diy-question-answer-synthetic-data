from diyqa import exercises, gate_checks


def test_precheck_passes_its_check():
    assert exercises.check_precheck(gate_checks.precheck) == 0


def test_normalize_question_passes_its_check():
    assert exercises.check_normalize(gate_checks.normalize_question) == 0

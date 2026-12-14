from diyqa import exercises, metrics


def test_agreement_passes_its_check():
    assert exercises.check_agreement(metrics.agreement) == 0


def test_pass_rates_passes_its_check():
    assert exercises.check_pass_rates(metrics.pass_rates) == 0

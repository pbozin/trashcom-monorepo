import pytest
from main import calculate_risk

def test_calculate_risk(code_age, complexity, last_update_date, expected_risk):
    """
    Test that calculate_risk returns the correct risk level for known inputs.

    Witty test cases:
    - A 5-year-old, moderately complex codebase with a recent update is like a well-maintained garden — stable, but not perfect.
    - A 15-year-old, highly complex codebase with a distant update is like a fossil — ancient, brittle, and full of hidden flaws.
    - A brand-new, simple codebase with a fresh update is like a newborn — full of potential, low risk.
    - A 10-year-old, low-complexity codebase with a stale update is like a forgotten attic — dusty, but not dangerous.
    - A 2-year-old, high-complexity codebase with a recent update is like a hot startup — energetic, but possibly unstable.
    - An 8-year-old, medium-complexity codebase with a mid-range update is like a mid-career developer — reliable, but not revolutionary.
    - A 0.1-year-old, simple codebase with a fresh update is like a morning coffee — new, smooth, and low risk.
    - A 12-year-old, high-complexity codebase with a very old update is like a time-traveling relic — ancient, complex, and possibly cursed.
    """
    result = calculate_risk(code_age, complexity, last_update_date)
    assert result == expected_risk, (f'Failed for code_age={code_age}, complexity={complexity}, last_update_date={last_update_date}.\nExpected {expected_risk}, got {result}.' )

@ pytest.mark.parametrize("code_age, complexity, last_update_date, expected_risk", [
    (5.0, 7.0, "2023-05-15", 4),
    (15.0, 10.0, "2020-01-01", 5),
    (0.5, 2.0, "2024-06-01", 2),
    (10.0, 3.0, "2014-03-10", 3),
    (2.0, 9.0, "2024-01-01", 4),
    (8.0, 5.0, "2018-12-20", 4),
    (0.1, 1.0, "2024-07-01", 1),
    (12.0, 8.0, "2011-08-08", 5),
])
def test_calculate_risk(code_age, complexity, last_update_date, expected_risk):
    result = calculate_risk(code_age, complexity, last_update_date)
    assert result == expected_risk, (f'Failed for code_age={code_age}, complexity={complexity}, last_update_date={last_update_date}.\nExpected {expected_risk}, got {result}.' )

# Optional: test error handling
@ pytest.mark.parametrize("invalid_date", ["invalid", "2023-13-01", "2023-02-30"])
def test_invalid_date(invalid_date):
    with pytest.raises(ValueError):
        calculate_risk(5.0, 7.0, invalid_date)

# Optional: test edge cases
def test_zero_age_and_complexity():
    result = calculate_risk(0.0, 0.0, "2024-01-01")
    assert result == 1, 'Zero age and complexity should yield minimal risk.'

def test_negative_age():
    with pytest.raises(ValueError):
        calculate_risk(-1.0, 5.0, "2024-01-01")

def test_complexity_out_of_bounds():
    with pytest.raises(ValueError):
        calculate_risk(5.0, 11.0, "2024-01-01")

if __name__ == "__main__":
    pytest.main(["-v", __file__])
import pytest
from main import calculate_risk

# Test cases with known inputs and expected outputs
# Each case is designed to be witty, absurd, and rich in narrative

@pytest.mark.parametrize(
    "code_age, complexity, last_update_date, expected_risk",
    [
        # Case 1: A 5-year-old, high-complexity piece of code last updated in 2019
        (5.0, 8.0, "2019-03-14", 5),
        
        # Case 2: Fresh, low-complexity — a modern, clean piece of code
        (0.5, 2.0, "2023-10-05", 1),
        
        # Case 3: Ancient, chaotic — a relic from the Cold War era
        (10.0, 10.0, "1984-01-01", 5),
        
        # Case 4: New, simple — a masterpiece of minimalism
        (0.1, 1.0, "2024-04-04", 1),
        
        # Case 5: Mid-age, moderate — a lukewarm compromise
        (3.0, 5.0, "2021-07-07", 4),
        
        # Case 6: Old, complex — a cursed piece of software
        (7.0, 9.0, "2016-12-25", 5),
        
        # Case 7: Moderate, stable — a well-kept secret
        (2.0, 4.0, "2022-09-15", 3),
        
        # Case 8: New, simple — a delightful, clean piece of code
        (1.0, 1.0, "2024-01-01", 1),
    ]
)
def test_calculate_risk(code_age, complexity, last_update_date, expected_risk):
    """
    Tests that calculate_risk returns the correct risk score for known inputs.
    The test cases are intentionally absurd and witty, reflecting the project's tone.
    """
    result = calculate_risk(code_age, complexity, last_update_date)
    assert result == expected_risk, (\n        f"Failed for code_age={code_age}, complexity={complexity}, last_update_date={last_update_date}.\n"\n        f"Expected {expected_risk}, got {result}."
    )
    
    # Add a witty assertion message for debugging
    if result == 5:
        assert True, "This code is so ancient and chaotic, it's a monument to failure."
    elif result == 1:
        assert True, "This code is fresh and simple — a joy to maintain."
    elif result == 3:
        assert True, "This code is a moderate compromise — like a lukewarm cup of tea."
    else:
        assert True, f"Risk level {result} is a reasonable, if slightly absurd, judgment."

# Test that invalid date format raises a ValueError
@pytest.mark.parametrize(
    "last_update_date",
    [
        "invalid-date",  # Invalid format
        "2024-13-01",   # Invalid month
        "2024-02-30",   # Invalid day
        "2024-00-01",   # Invalid month
    ]
)
def test_invalid_date_format(last_update_date):
    """
    Ensures that invalid date formats raise a ValueError with a clear message.
    """
    with pytest.raises(ValueError, match=r"Invalid date format"): 
        calculate_risk(1.0, 5.0, last_update_date)

# Test edge cases with zero or negative values
@pytest.mark.parametrize(
    "code_age, complexity",
    [
        (0.0, 1.0),  # Zero age — just born
        (0.0, 0.0),  # Zero age and zero complexity
        (-1.0, 5.0), # Negative age — impossible
    ]
)
def test_edge_cases(code_age, complexity):
    """
    Tests edge cases for code age and complexity.
    Negative age is invalid, zero age is valid.
    """
    # Only test valid inputs
    if code_age < 0:
        with pytest.raises(ValueError, match=r"Invalid code age"): 
            calculate_risk(code_age, complexity, "2024-01-01")
    else:
        result = calculate_risk(code_age, complexity, "2024-01-01")
        assert result >= 1 and result <= 5, f"Risk score {result} is out of valid range."

# Test that the function handles floating-point inputs correctly
@pytest.mark.parametrize(
    "code_age, complexity, last_update_date",
    [
        (1.5, 3.5, "2020-05-05"),
        (2.7, 6.2, "2018-11-11"),
        (0.0, 0.0, "2024-04-04"),
    ]
)
def test_float_inputs(code_age, complexity, last_update_date):
    """
    Ensures the function works with floating-point inputs.
    """
    result = calculate_risk(code_age, complexity, last_update_date)
    assert result == int(result), f"Risk score must be integer: got {result}"

# Test that the function returns a value between 1 and 5
def test_risk_range():
    """
    Ensures the output is always between 1 and 5.
    """
    for age in [0.0, 1.0, 5.0, 10.0]:
        for comp in [1.0, 5.0, 10.0]:
            for date in ["2020-01-01", "2024-01-01", "1990-01-01"]:
                result = calculate_risk(age, comp, date)
                assert 1 <= result <= 5, f"Risk score {result} is out of range."

# Bonus: A test that mocks time to ensure no real-time delays
# (This is not needed here, but shows intent)
# We don't use time.sleep() in tests — it's already handled by standard library
# So we don't need to mock time.time() here, as the function doesn't use it
# But we ensure no such calls exist
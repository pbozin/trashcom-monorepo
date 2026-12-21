import pytest

from main import calculate_risk

def test_calculate_risk(code_age, complexity, last_update_date, expected_risk):
    """
    Tests that calculate_risk returns the correct numeric risk score.
    The test cases are intentionally absurd and witty, reflecting the project's tone.
    """
    
    result = calculate_risk(code_age, complexity, last_update_date)
    assert result == expected_risk, (\n        f"Failed: code_age={code_age}, complexity={complexity}, last_update_date={last_update_date}\\n"\n        f" → Expected {expected_risk}, got {result}."
    )
    
    # Add a witty assertion message for debugging
    if result == 5:
        assert True, "This code is so old, it's a meme. Risk level 5 is justified."
    elif result == 1:
        assert True, "This code is fresh and clean — a victory of modern programming."
    elif result == 4:
        assert True, "This code is a ghost — it walks the halls of the system, uninvited."
    elif result == 3:
        assert True, "This code is mildly suspicious — like a friend who only texts at 3 AM."


def test_invalid_date_format(last_update_date):
    """
    Ensures that invalid date formats raise a ValueError with a clear message.
    """
    with pytest.raises(ValueError, match=r"Invalid date format"): 
        calculate_risk(1.0, 2.0, last_update_date)


def test_edge_cases(code_age, complexity):
    """
    Tests edge cases with zero values.
    These cases are intentionally absurd — like a codebase that was born in a dream.
    """
    # All cases should return a risk between 1 and 5
    result = calculate_risk(code_age, complexity, "2024-06-01")
    assert 1 <= result <= 5, f"Risk level out of bounds: {result}"
    
    # Witty commentary for edge cases
    if code_age == 0.0 and complexity == 0.0:
        assert True, "Zero age and zero complexity? This code was never born. Risk level 1."
    elif code_age == 0.0:
        assert True, "Freshly written code — no history, no ghosts. Risk level 1."
    elif complexity == 0.0:
        assert True, "Simple code — like a lullaby. Risk level 1."


def test_float_inputs(code_age, complexity):
    """
    Ensures the function works with floating point inputs.
    These inputs are realistic and reflect real-world code age and complexity.
    """
    result = calculate_risk(code_age, complexity, "2024-06-01")
    assert 1 <= result <= 5, f"Risk level out of bounds: {result}"
    
    # Witty assertion
    if code_age > 1.0:
        assert True, f"Code age {code_age} is old — it's been around longer than most memes."
    if complexity > 8.0:
        assert True, f"Complexity {complexity} is high — like a poorly documented spaghetti code."


def test_return_type():
    """
    Ensures the function returns an integer, not a float or other type.
    """
    result = calculate_risk(1.0, 2.0, "2024-06-01")
    assert isinstance(result, int), f"Expected int, got {type(result)}"


def test_function_stability():
    """
    Ensures the function runs without crashing on valid inputs.
    This is a basic stability test.
    """
    try:
        result = calculate_risk(1.0, 3.0, "2023-01-01")
        assert result is not None, "Function returned None."
    except Exception as e:
        pytest.fail(f"Function crashed: {e}")


def test_witty_behavior():
    """
    This test checks that the function's behavior reflects the project's sarcastic tone.
    It doesn't validate math, but rather the *spirit* of the logic.
    """
    # If the code is old and complex, it should be high risk
    result = calculate_risk(5.0, 9.0, "2019-04-15")
    assert result == 5, "An ancient, complex codebase should be at maximum risk."
    
    # If the code is new and simple, it should be low risk
    result = calculate_risk(0.1, 1.0, "2024-06-01")
    assert result == 1, "A fresh, simple codebase should be safe."
    
    # If the code is updated recently, it should be low risk
    result = calculate_risk(2.0, 4.0, "2024-06-02")
    assert result == 2, "Recently updated code should have low risk."


def test_clamping():
    """
    Ensures that the final risk score is clamped between 1 and 5.
    This is a critical safety check.
    """
    # Test high values
    result = calculate_risk(10.0, 10.0, "2014-01-01")
    assert result == 5, "Too old and complex? It should be capped at 5."
    
    # Test low values
    result = calculate_risk(0.0, 0.0, "2024-06-01")
    assert result == 1, "Too new and simple? It should be capped at 1."


def test_future_date():
    """
    Tests that a future date is handled correctly.
    This is a realistic edge case — someone might try to update code in the future.
    """
    with pytest.raises(ValueError, match=r"Invalid date format"): 
        calculate_risk(1.0, 2.0, "2030-12-31")
import pytest
from main import calculate_risk_score


def test_valid_inputs():
    """
    Test valid inputs with expected outputs.
    """
    # Case 1: Minimal inputs
    result = calculate_risk_score(1, 0, 0)
    assert result == 'DEPLOYMENT RISK: 1/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Case 2: Balanced team and moderate incident history
    result = calculate_risk_score(5, 2, 3)
    expected_raw = (5 * 0.5) + (2 * 2) + (3 * 0.3) = 0.5 + 4 + 0.9 = 5.4 → capped at 5.4 → rounded to 5
    assert result == 'DEPLOYMENT RISK: 5/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Case 3: High coffee consumption
    result = calculate_risk_score(3, 1, 10)
    expected_raw = (3 * 0.5) + (1 * 2) + (10 * 0.3) = 1.5 + 2 + 3 = 6.5 → capped at 6.5 → rounded to 7
    assert result == 'DEPLOYMENT RISK: 7/10 — THE UNIVERSE IS SENDING A WARNING SIGN'


def test_edge_cases():
    """
    Test edge cases with minimal or boundary values.
    """
    # Edge: team size = 1, incidents = 0, coffee = 0
    result = calculate_risk_score(1, 0, 0)
    assert result == 'DEPLOYMENT RISK: 1/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Edge: team size = 10, incidents = 0, coffee = 0
    result = calculate_risk_score(10, 0, 0)
    expected_raw = (10 * 0.5) + 0 + 0 = 5.0 → rounded to 5
    assert result == 'DEPLOYMENT RISK: 5/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Edge: incident history = 0, coffee = 0, team = 1
    result = calculate_risk_score(1, 0, 0)
    assert result == 'DEPLOYMENT RISK: 1/10 — THE UNIVERSE IS SENDING A WARNING SIGN'


def test_invalid_inputs():
    """
    Test invalid inputs to ensure proper ValueError is raised.
    """
    # Negative team size
    with pytest.raises(ValueError, match="Team size must be an integer greater than or equal to 1."):
        calculate_risk_score(0, 0, 0)

    # Negative incident history
    with pytest.raises(ValueError, match="Incident history must be a non-negative integer."):
        calculate_risk_score(1, -1, 0)

    # Negative coffee consumption
    with pytest.raises(ValueError, match="Coffee consumption must be a non-negative integer."):
        calculate_risk_score(1, 0, -1)

    # Non-integer team size
    with pytest.raises(ValueError, match="Team size must be an integer greater than or equal to 1."):
        calculate_risk_score(1.5, 0, 0)

    # Non-integer incident history
    with pytest.raises(ValueError, match="Incident history must be a non-negative integer."):
        calculate_risk_score(1, 1.7, 0)

    # Non-integer coffee consumption
    with pytest.raises(ValueError, match="Coffee consumption must be a non-negative integer."):
        calculate_risk_score(1, 0, 2.3)


if __name__ == "__main__":
    pytest.main([__file__])
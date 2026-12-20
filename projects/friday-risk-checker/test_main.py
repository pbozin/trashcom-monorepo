import pytest
from main import calculate_risk_score

def test_valid_inputs():
    """
    Test valid inputs with expected outputs.
    """
    # Full team, high incidents, high coffee
    result = calculate_risk_score(10, 5, 10)
    assert result == 'DEPLOYMENT RISK: 10/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Balanced team, moderate incidents, moderate coffee
    result = calculate_risk_score(5, 2, 5)
    assert result == 'DEPLOYMENT RISK: 7/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Minimal inputs: team=1, incidents=0, coffee=0
    result = calculate_risk_score(1, 0, 0)
    assert result == 'DEPLOYMENT RISK: 1/10 — THE UNIVERSE IS SENDING A WARNING SIGN'


def test_edge_cases():
    """
    Test edge cases where inputs are at minimum or boundary values.
    """
    # Team size = 1 (minimum)
    result = calculate_risk_score(1, 0, 0)
    assert result == 'DEPLOYMENT RISK: 1/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Incident history = 0 (no past incidents)
    result = calculate_risk_score(5, 0, 0)
    assert result == 'DEPLOYMENT RISK: 2/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Coffee consumption = 0 (no coffee)
    result = calculate_risk_score(3, 1, 0)
    assert result == 'DEPLOYMENT RISK: 3/10 — THE UNIVERSE IS SENDING A WARNING SIGN'


def test_invalid_inputs():
    """
    Test invalid inputs to ensure proper ValueError is raised.
    """
    with pytest.raises(ValueError, match="Team size must be an integer greater than or equal to 1."): 
        calculate_risk_score(0, 0, 0)

    with pytest.raises(ValueError, match="Incident history must be a non-negative integer."): 
        calculate_risk_score(2, -1, 0)

    with pytest.raises(ValueError, match="Coffee consumption must be a non-negative integer."): 
        calculate_risk_score(3, 0, -5)

    with pytest.raises(ValueError, match="Team size must be an integer greater than or equal to 1."): 
        calculate_risk_score(-1, 0, 0)

    with pytest.raises(ValueError, match="Team size must be an integer greater than or equal to 1."): 
        calculate_risk_score(1, 0, 'abc')

    with pytest.raises(ValueError, match="Incident history must be a non-negative integer."): 
        calculate_risk_score(2, 3.5, 0)

def test_capping_logic():
    """
    Test that the score is capped at 10.0 and rounded correctly.
    """
    # Should cap at 10.0
    result = calculate_risk_score(20, 10, 20)
    assert result == 'DEPLOYMENT RISK: 10/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Should still cap at 10.0
    result = calculate_risk_score(15, 8, 15)
    assert result == 'DEPLOYMENT RISK: 10/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

def test_rounding_behavior():
    """
    Test that rounding happens after capping, and that values like 0.5 round up.
    """
    # Raw score of 0.5 should round to 1
    result = calculate_risk_score(1, 0, 0)
    assert result == 'DEPLOYMENT RISK: 1/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Raw score of 4.5 should round to 5
    result = calculate_risk_score(5, 0, 5)
    assert result == 'DEPLOYMENT RISK: 5/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

    # Raw score of 9.5 should round to 10
    result = calculate_risk_score(10, 4, 10)
    assert result == 'DEPLOYMENT RISK: 10/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

def test_type_consistency():
    """
    Test that non-integer inputs raise ValueError.
    """
    with pytest.raises(ValueError, match="Team size must be an integer greater than or equal to 1."): 
        calculate_risk_score(1, 0, 0.5)

    with pytest.raises(ValueError, match="Incident history must be a non-negative integer."): 
        calculate_risk_score(2, '5', 0)

    with pytest.raises(ValueError, match="Coffee consumption must be a non-negative integer."): 
        calculate_risk_score(3, 0, 1.7)

if __name__ == "__main__":
    pytest.main([__file__])
import pytest
from main import calculate_risk


def test_valid_inputs():
    """
    Test valid inputs: team_size=3, incident_history=1, coffee_consumption=2
    Expected: (3*0.5) + (1*2) + (2*0.3) = 1.5 + 2 + 0.6 = 4.1 → rounded to 4
    """
    result = calculate_risk(3, 1, 2)
    assert result == 'DEPLOYMENT RISK: 4/10 — THE UNIVERSE IS SENDING A WARNING SIGN'


def test_edge_case_all_zero():
    """
    Test edge case: minimal team (1), no incidents, minimal coffee.
    Expected: (1*0.5) + (0*2) + (0*0.3) = 0.5 → rounded to 1
    """
    result = calculate_risk(1, 0, 0)
    assert result == 'DEPLOYMENT RISK: 1/10 — THE UNIVERSE IS SENDING A WARNING SIGN'


def test_invalid_negative_team_size():
    """
    Test invalid input: team_size = -1 (negative)
    Should raise ValueError.
    """
    with pytest.raises(ValueError, match="Team size must be an integer >= 1"):
        calculate_risk(-1, 0, 0)


def test_invalid_negative_incident_history():
    """
    Test invalid input: incident_history = -1
    Should raise ValueError.
    """
    with pytest.raises(ValueError, match="Incident history must be an integer >= 0"):
        calculate_risk(2, -1, 0)


def test_invalid_negative_coffee_consumption():
    """
    Test invalid input: coffee_consumption = -1
    Should raise ValueError.
    """
    with pytest.raises(ValueError, match="Coffee consumption must be an integer >= 0"):
        calculate_risk(2, 0, -1)


def test_invalid_non_integer_team_size():
    """
    Test invalid input: team_size = 2.5 (float)
    Should raise ValueError.
    """
    with pytest.raises(ValueError, match="Team size must be an integer >= 1"):
        calculate_risk(2.5, 0, 0)


def test_invalid_non_integer_incident_history():
    """
    Test invalid input: incident_history = 1.7
    Should raise ValueError.
    """
    with pytest.raises(ValueError, match="Incident history must be an integer >= 0"):
        calculate_risk(2, 1.7, 0)


def test_invalid_non_integer_coffee_consumption():
    """
    Test invalid input: coffee_consumption = 3.2
    Should raise ValueError.
    """
    with pytest.raises(ValueError, match="Coffee consumption must be an integer >= 0"):
        calculate_risk(2, 0, 3.2)


def test_high_risk_case():
    """
    Test high-risk scenario: large team, many incidents, high coffee.
    Expected: (10*0.5) + (5*2) + (10*0.3) = 5 + 10 + 3 = 18 → capped at 10 → rounded to 10
    """
    result = calculate_risk(10, 5, 10)
    assert result == 'DEPLOYMENT RISK: 10/10 — THE UNIVERSE IS SENDING A WARNING SIGN'


def test_team_size_1_incident_0_coffee():
    """
    Test specific edge: team=1, incidents=0, coffee=0 → minimal risk
    Expected: 0.5 → rounded to 1
    """
    result = calculate_risk(1, 0, 0)
    assert result == 'DEPLOYMENT RISK: 1/10 — THE UNIVERSE IS SENDING A WARNING SIGN'


def test_team_size_5_incident_3_coffee():
    """
    Test balanced case: team=5, incidents=3, coffee=3
    Expected: (5*0.5) + (3*2) + (3*0.3) = 2.5 + 6 + 0.9 = 9.4 → rounded to 9
    """
    result = calculate_risk(5, 3, 3)
    assert result == 'DEPLOYMENT RISK: 9/10 — THE UNIVERSE IS SENDING A WARNING SIGN'


def test_team_size_10_incident_0_coffee():
    """
    Test large team, no incidents, no coffee → moderate risk
    Expected: (10*0.5) = 5 → rounded to 5
    """
    result = calculate_risk(10, 0, 0)
    assert result == 'DEPLOYMENT RISK: 5/10 — THE UNIVERSE IS SENDING A WARNING SIGN'
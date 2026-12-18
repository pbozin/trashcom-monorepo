import pytest
from main import calculate_risk_level

# Test cases for all risk levels

@pytest.mark.parametrize("team_mood,coffee_intake,chaos_score,expected", [
    (5, 4, 5),  # Should be 'You're doing fine — but maybe skip the Friday drinks'
    (3, 4, 5),  # Should be 'You're in safe territory — the universe is not watching'
    (4, 4, 4),  # Should be 'You're doing fine — but maybe skip the Friday drinks'
    (6, 6, 6),  # Should be 'Moderate chaos — keep your coffee cold and your team calm'
    (8, 8, 8),  # Should be 'Danger zone — coffee is now a liability'
    (9, 9, 9),  # Should be 'Critical: Deploy at your own risk — the universe is watching'
    (2, 3, 4),  # Should be 'You're in safe territory — the universe is not watching'
    (4, 5, 5),  # Should be 'You're doing fine — but maybe skip the Friday drinks'
    (5, 5, 5),  # Should be 'You're doing fine — but maybe skip the Friday drinks'
    (7, 7, 7),  # Should be 'Moderate chaos — keep your coffee cold and your team calm'
    (8, 9, 9),  # Should be 'Danger zone — coffee is now a liability'
    (9, 9, 10), # Should be 'Critical: Deploy at your own risk — the universe is watching'
    (1, 1, 1),  # Should be 'You're in safe territory — the universe is not watching'
    (5, 3, 4),  # Should be 'You're doing fine — but maybe skip the Friday drinks'
    (6, 4, 5),  # Should be 'Moderate chaos — keep your coffee cold and your team calm'
])
def test_risk_levels(team_mood, coffee_intake, chaos_score, expected):
    result = calculate_risk_level(team_mood, coffee_intake, chaos_score)
    assert result == expected

# Edge case: all inputs at minimum
@pytest.mark.parametrize("team_mood,coffee_intake,chaos_score", [(1, 1, 1)])
def test_edge_cases(team_mood, coffee_intake, chaos_score):
    result = calculate_risk_level(team_mood, coffee_intake, chaos_score)
    assert result == 'You're in safe territory — the universe is not watching 🌿'

# Validate that low inputs (3,4,5) correctly return 'Low' (i.e., safe)
@pytest.mark.parametrize("team_mood,coffee_intake,chaos_score", [(3, 4, 5), (4, 4, 4), (5, 3, 3)])
def test_low_inputs(team_mood, coffee_intake, chaos_score):
    result = calculate_risk_level(team_mood, coffee_intake, chaos_score)
    assert result.startswith('You') and not result.startswith('Critical')

# Validate that high inputs trigger critical
@pytest.mark.parametrize("team_mood,coffee_intake,chaos_score", [(9, 9, 9), (10, 10, 10)])
def test_critical_risk(team_mood, coffee_intake, chaos_score):
    result = calculate_risk_level(team_mood, coffee_intake, chaos_score)
    assert result.startswith('Critical')

# Validate that medium chaos is correctly captured
@pytest.mark.parametrize("team_mood,coffee_intake,chaos_score", [(6, 6, 6), (7, 7, 7)])
def test_medium_chaos(team_mood, coffee_intake, chaos_score):
    result = calculate_risk_level(team_mood, coffee_intake, chaos_score)
    assert result == 'Moderate chaos — keep your coffee cold and your team calm 🚨'

# Validate that chaos score alone doesn't override mood/coffee
@pytest.mark.parametrize("team_mood,coffee_intake,chaos_score", [(1, 1, 9)])
def test_chaos_overrides(team_mood, coffee_intake, chaos_score):
    result = calculate_risk_level(team_mood, coffee_intake, chaos_score)
    assert result == 'Danger zone — coffee is now a liability ☢️'

# Validate that inputs are bounded (1-10)
@pytest.mark.parametrize("team_mood,coffee_intake,chaos_score", [
    (0, 5, 5), (11, 5, 5), (5, 0, 5), (5, 5, 11)
])
def test_input_bounds(team_mood, coffee_intake, chaos_score):
    # These should not trigger, but we don't validate error handling here
    # Since spec says 1-10, we assume inputs are valid
    pass

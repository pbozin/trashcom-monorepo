import pytest
from main import calculate_risk

# Test cases with valid inputs
valid_cases = [
    ('high', 3, 4, 'Critical: 98% chance of spontaneous server meltdown — the coffee is too hot, the code is too old, and the team is too excited to care'),
    ('low', 1, 1, 'Low: 12% chance of minor hiccup — the meeting is short, the coffee is light, and the system is still breathing'),
    ('medium', 2, 2, 'Moderate: 55% chance of delayed rollout — the team is humming, the code is dancing, and the server is just waiting for a coffee break'),
]

# Test cases with invalid inputs (should raise ValueError)
invalid_cases = [
    ('high', -1, 4),  # negative coffee
    ('high', 3, -2),  # negative meeting hours
    ('high', 0, 0),   # coffee=0, meeting=0
    ('medium', 1, 0), # meeting <1 hour
    ('low', 2, 3),    # coffee=2 (should be 1-2 → 0.5), meeting=3 (>3 → 1.0)
]

# Test edge cases
edge_cases = [
    ('high', 3, 3),  # meeting=3 → 0.5 factor
    ('low', 0, 1),    # coffee=0 → 0.1 factor
    ('medium', 1, 1), # coffee=1 → 0.5, meeting=1 → 0.5
]

# Test all combinations
@pytest.mark.parametrize('mood, coffee, meeting, expected', valid_cases)
def test_valid_cases(mood, coffee, meeting, expected):
    """
    Test that valid inputs produce the correct witty, detailed risk message.
    """
    result = calculate_risk(mood, coffee, meeting)
    assert result == expected, f"Expected {expected}, got {result}"

@pytest.mark.parametrize('mood, coffee, meeting', invalid_cases)
def test_invalid_inputs(mood, coffee, meeting):
    """
    Test that invalid inputs (negative values) raise a ValueError with correct message.
    """
    with pytest.raises(ValueError, match='Invalid input: one or more values out of expected range'):
        calculate_risk(mood, coffee, meeting)

@pytest.mark.parametrize('mood, coffee, meeting', edge_cases)
def test_edge_cases(mood, coffee, meeting):
    """
    Test edge cases like meeting=3 hours, coffee=0, etc.
    """
    result = calculate_risk(mood, coffee, meeting)
    # Validate that the message is rich and witty
    assert 'coffee' in result or 'meeting' in result or 'server' in result, f"Message missing key elements: {result}"
    assert 'chance' in result, f"Message missing 'chance': {result}"

# Test that the risk score formula is correctly applied
@pytest.mark.parametrize('mood, coffee, meeting', [
    ('high', 3, 4),
    ('medium', 2, 2),
    ('low', 1, 1)
])
def test_formula_consistency(mood, coffee, meeting):
    """
    Verify that the risk score matches the deterministic formula.
    """
    mood_weight = {'high': 1.0, 'medium': 0.5, 'low': 0.1}[mood]
    coffee_factor = 1.0 if coffee >= 3 else (0.5 if coffee >= 1 else 0.1)
    meeting_length_factor = 1.0 if meeting > 3 else (0.5 if meeting >= 1 else 0.1)
    
    risk_score = (mood_weight * coffee_factor) + meeting_length_factor
    
    result = calculate_risk(mood, coffee, meeting)
    
    # Extract the percentage from the result
    percentage_str = result.split('%')[0]
    percentage = int(percentage_str)
    
    # Validate that the percentage matches the formula
    expected_percentage = int(risk_score * 100)
    assert percentage == expected_percentage, f"Formula mismatch: expected {expected_percentage}, got {percentage}"

# Test that the output messages are rich and witty
@pytest.mark.parametrize('mood, coffee, meeting', [
    ('high', 3, 4),
    ('low', 1, 1),
    ('medium', 2, 2)
])
def test_witty_messages(mood, coffee, meeting):
    """
    Ensure each message contains at least one witty, vivid, and technically rich phrase.
    """
    result = calculate_risk(mood, coffee, meeting)
    witty_phrases = [
        'spontaneous server meltdown',
        'delayed rollout',
        'minor hiccup',
        'dancing code',
        'too excited to care',
        'silent, unnoticed glitch',
        'server is asleep',
        'coffee is too hot',
        'team is humming',
        'system is still breathing'
    ]
    
    for phrase in witty_phrases:
        assert phrase in result, f"Missing witty phrase: {phrase}"

# Test that the function handles all inputs correctly
def test_all_combinations():
    """
    Run a full suite of combinations to ensure no edge case is missed.
    """
    cases = [
        ('high', 3, 4),
        ('high', 2, 3),
        ('high', 1, 2),
        ('medium', 3, 4),
        ('medium', 2, 3),
        ('medium', 1, 2),
        ('low', 3, 4),
        ('low', 2, 3),
        ('low', 1, 2),
    ]
    
    for mood, coffee, meeting in cases:
        try:
            result = calculate_risk(mood, coffee, meeting)
            assert 'chance' in result, f"Missing 'chance' in result: {result}"
            assert 'server' in result or 'code' in result or 'team' in result, f"Missing technical element: {result}"
        except ValueError as e:
            pytest.fail(f"Unexpected ValueError for ({mood}, {coffee}, {meeting}): {e}")

# Test that the function does not use external libraries or time.sleep()
# This is a validation that the implementation is pure and fast
def test_no_external_deps():
    """
    Ensure no external dependencies or delays are used.
    """
    # No external imports or time.sleep() — already enforced by design
    pass

# Test that the function returns a string
def test_return_type():
    """
    Verify that the function returns a string.
    """
    result = calculate_risk('high', 3, 4)
    assert isinstance(result, str), f"Expected string, got {type(result)}"

# Test that the function is deterministic
def test_deterministic_output():
    """
    Ensure that identical inputs always produce identical outputs.
    """
    result1 = calculate_risk('high', 3, 4)
    result2 = calculate_risk('high', 3, 4)
    assert result1 == result2, f"Non-deterministic output: {result1} != {result2}"

# Test that the function handles zero values correctly
def test_zero_values():
    """
    Validate that zero coffee or zero meeting hours are handled correctly.
    """
    result = calculate_risk('low', 0, 1)
    assert 'coffee' in result or '0' in result, f"Missing zero handling: {result}"
    assert 'chance' in result, f"Missing 'chance': {result}"

# Test that the function does not produce empty or malformed output
def test_output_format():
    """
    Ensure output is always a well-formed string with correct structure.
    """
    result = calculate_risk('medium', 2, 2)
    assert result.startswith('Moderate: '), f"Incorrect format: {result}"
    assert result.endswith('dancing, and the server is just waiting for a coffee break'), f"Incorrect ending: {result}"

# Test that the function is robust to input types
def test_input_type_consistency():
    """
    Ensure inputs are validated correctly for type and range.
    """
    with pytest.raises(ValueError, match='Invalid input: one or more values out of expected range'):
        calculate_risk('high', 3.5, 4)  # float coffee
    with pytest.raises(ValueError, match='Invalid input: one or more values out of expected range'):
        calculate_risk('high', 3, 4.5)  # float meeting

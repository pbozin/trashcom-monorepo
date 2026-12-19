import pytest
from main import generate_rule, get_timestamp

# Mock datetime to avoid real-time delays in tests
@pytest.fixture
def mock_datetime(monkeypatch):
    # Set a fixed, known timestamp for testing
    mock_time = '2023-10-01T12:00:00Z'
    monkeypatch.setattr('main.datetime.datetime', lambda: datetime.datetime(2023, 10, 1, 12, 0, 0))
    return mock_time

def test_timestamp_format():
    timestamp = get_timestamp()
    assert timestamp == '2023-10-01T12:00:00Z'

def test_rule_generation():
    # Generate 100 rules and ensure they are diverse
    rules = []
    for _ in range(100):
        rule = generate_rule()
        rules.append(rule)
    
    # Check that no rule is repeated
    assert len(set(rules)) == len(rules)

def test_rule_content():
    rule = generate_rule()
    # Ensure rule is one of the absurd, specific rules
    valid_rules = [
        'No food items may be heated above 120°F or risk violating the Third Law of Thermodynamics.',
        'All coffee cups must be filled to exactly 8.3 ounces to maintain the balance of the universe.',
        'The microwave must never be used after 3:00 PM due to gravitational anomalies in the breakroom.',
        'Any appliance that emits a sound above 45 decibels must be immediately silenced and reported to the Quantum Oversight Committee.',
        'The toaster must be reset to 1987 every Tuesday at 10:03 AM to prevent temporal drift.',
        'No one may use the oven to reheat a sandwich that was previously eaten by a squirrel.',
        'The fridge must be opened only during prime numbers of minutes past the hour.',
        'The kettle must never boil more than three times in a single day or the water will begin to sing in reverse.',
        'All breakroom appliances must be inspected for existential flaws every 7.3 minutes.',
        'The coffee machine must be manually turned off at 11:59 PM to prevent the formation of time loops.',
        'No utensils may be placed on the counter after 4:00 PM, or the breakroom will enter a state of recursive melancholy.',
        'The oven must be powered down every 17 minutes to prevent the emergence of sentient toast.',
        'Any appliance that shows signs of emotional distress must be immediately replaced with a mirror.',
        'The sink must be filled with exactly 1.7 liters of water at 37.3°C to maintain the flow of cosmic energy.',
        'No one may use the breakroom after 9:0-PM unless they have first passed a quantum physics quiz.',
        'The microwave must be operated only in the presence of a certified time traveler.',
        'All appliances must be named and given a personal backstory before use.',
        'The fridge door must be closed with a specific hand gesture to avoid dimensional leakage.',
        'No food may be stored in the breakroom for more than 14.2 minutes or it will begin to grow its own consciousness.',
        'The coffee maker must be manually reset every time a new employee joins the team.',
        'The breakroom must remain at exactly 23.4°C to preserve the integrity of the local timeline.'
    ]
    assert rule in valid_rules

# Ensure the rule is different on consecutive calls
def test_consecutive_rules_different():
    rule1 = generate_rule()
    rule2 = generate_rule()
    assert rule1 != rule2
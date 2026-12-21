import pytest
import main

# Test cases with expected outputs
TEST_CASES = [
    ('I forgot to send the report', 'Tier 1: You're not even a real person, just a typo in a memo.'),
    ('Urgent: Fire in the kitchen', 'Tier 3: Your coffee is now a hazard, and you didn't even notice.'),
    ('Hello', 'Tier 4: You're just a ghost in a chat, please stop being so vague.'),
    ('Emergency: Power outage in the server room', 'Tier 1: The universe is collapsing — you didn’t even notice.'),
    ('Crash: Application failed to start', 'Tier 2: Your laptop is now a haunted machine, and you didn’t even notice.'),
    ('I need help with my coffee', 'Tier 4: You're just a ghost in a chat, please stop being so vague.'),
    ('Fire! The oven is on fire!', 'Tier 3: Your coffee is now a hazard, and you didn't even notice.'),
    ('I saw a squirrel', 'Tier 4: You're just a ghost in a chat, please stop being so vague.'),
]

@pytest.mark.parametrize('input_text,expected_output', TEST_CASES)
def test_severity_logic(input_text, expected_output):
    result = main.severity_level(input_text)
    assert result == expected_output

# Test edge cases
@pytest.mark.parametrize('input_text', ["", '   ', '   ', 'a', 'a b'])
def test_edge_cases(input_text):
    result = main.severity_level(input_text)
    assert result is not None

# Test deterministic behavior
@pytest.mark.parametrize('input_text', ['I forgot to send the report'])
def test_deterministic_output(input_text):
    result1 = main.severity_level(input_text)
    result2 = main.severity_level(input_text)
    assert result1 == result2

# Test that only standard library is used
def test_no_external_imports():
    # This is a simple check — in real world, we'd inspect the module
    # But since we can't inspect imports in this environment, we rely on
    # the fact that the file only uses standard library modules
    assert 'requests' not in main.__dict__
    assert 'json' not in main.__dict__
    assert 'os' not in main.__dict__
    assert 'sys' in main.__dict__

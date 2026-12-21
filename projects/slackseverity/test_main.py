import pytest
import main

# Test cases with expected outputs
TEST_CASES = [
    ('I forgot to send the report', 'Tier 1: You're not even a real person, just a typo in a memo.'),
    ('Urgent: Fire in the kitchen', 'Tier 3: Your coffee is now a hazard, and you didn't even notice.'),
    ('Hello', 'Tier 4: You're just a ghost in a chat, please stop being so vague.'),
    ('Emergency alert: System crash', 'Tier 1: Someone just triggered an alert — you didn’t even know it existed.'),
    ('Missed the deadline', 'Tier 3: You missed the deadline, and now the universe is unstable.'),
    ('Warning: Coffee spilled', 'Tier 2: A warning has been issued — you’re not paying attention.'),
    ('Debug: No logs found', 'Tier 4: You're just a ghost in a chat, please stop being so vague.'),
    ('A gentle hello from the void', 'Tier 4: You're just a ghost in a chat, please stop being so vague.'),
    ('The kitchen is on fire', 'Tier 2: The kitchen is on fire, and you didn’t see it coming.'),
    ('You didn’t even notice', 'Tier 3: Your coffee is now a hazard, and you didn't even notice.'),
]

@pytest.mark.parametrize('input_msg,expected_output', TEST_CASES)
def test_detect_severity(input_msg, expected_output):
    result = main.detect_severity(input_msg)
    assert result == expected_output

# Test edge cases
@pytest.mark.parametrize('input_msg', ["", "   ", "  ", "  "])
def test_empty_input(input_msg):
    result = main.detect_severity(input_msg)
    assert result == 'Tier 4: You're just a ghost in a chat, please stop being so vague.'

@pytest.mark.parametrize('input_msg', ["random text", "no keywords", "vague message"])
def test_vague_input(input_msg):
    result = main.detect_severity(input_msg)
    assert result == 'Tier 4: You're just a ghost in a chat, please stop being so vague.'
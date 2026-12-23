import pytest
from main import validate_slack_message

@pytest.mark.parametrize(
    "message,expected",
    [
        ("I'm not happy! Madam, I'm Adam!", 'valid'),
        ("This is a racecar! I'm not amused.", 'valid'),
        ("I'm not happy. No palindromes here.", 'rejected'),
        ("Thank you for your time.", 'rejected'),
        ("Sarcastic! Level, radar, and rotor!", 'valid'),
        ("I'm not happy. No sarcasm here.", 'rejected'),
        ("I'm not happy. No palindromes. No sarcasm.", 'rejected'),
        ("I'm not happy! Madam, I'm Adam! I'm not amused.", 'valid'),
        ("I'm not happy! Madam, I'm Adam! I'm not amused. Thank you.", 'rejected'),
    ]
)
def test_validate_slack_message(message, expected):
    result = validate_slack_message(message)
    assert result == expected

# Edge case: no exclamation, no 'not', no palindrome, no sarcasm
@pytest.mark.parametrize(
    "message,expected",
    [
        ("Hello world.", 'rejected'),
    ]
)
def test_edge_case_no_rules(message, expected):
    result = validate_slack_message(message)
    assert result == expected
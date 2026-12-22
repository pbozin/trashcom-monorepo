import pytest
from main import detect_sarcasm

test_cases = [
    ("I am not coming to the meeting. Oh come on, it's just a meeting. Seriously, I have no idea what's going on. What an absurd idea!", [
        {'phrase': 'I am not', 'severity': 'Critical'},
        {'phrase': 'Oh come on', 'severity': 'Critical'},
        {'phrase': 'Seriously', 'severity': 'Critical'},
        {'phrase': 'I have no idea', 'severity': 'Critical'},
        {'phrase': 'What an absurd', 'severity': 'Critical'}
    ]),
    ("This is fine. I have no idea what's going on.", [
        {'phrase': 'I have no idea', 'severity': 'Critical'}
    ]),
    ("I am not coming. What a great idea!", [
        {'phrase': 'I am not', 'severity': 'Critical'},
        {'phrase': 'What a great idea', 'severity': 'Critical'}
    ]),
    ("Everything is fine. I am not sure.", []),
]

@pytest.mark.parametrize("text,expected", test_cases)
def test_detect_sarcasm(text, expected):
    result = detect_sarcasm(text)
    assert result == expected
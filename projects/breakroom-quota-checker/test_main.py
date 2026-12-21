import pytest
from main import analyze_breakroom_mentions

@pytest.mark.parametrize("input_text,expected_score,expected_cleaned", [
    ('Breakroom appliance is broken.', 8, ''),
    ('The coffee maker is working fine.', 0, 'The coffee maker is working fine.'),
    ('I need a microwave and a breakroom appliance.', 8, 'I need a microwave and '),
    ('No breakroom appliances here.', 0, 'No breakroom appliances here.'),
    ('Breakroom appliance is broken.', 8, ''),
    ('A breakroom appliance is faulty.', 8, ''),
    ('Breakroom appliance', 8, ''),
    ('', 0, ''),
    ('BREAKROOM APPLIANCE', 8, ''),
])
def test_analyze_breakroom_mentions(input_text, expected_score, expected_cleaned):
    result = analyze_breakroom_mentions(input_text)
    assert result['score'] == expected_score
    assert result['cleaned_text'] == expected_cleaned
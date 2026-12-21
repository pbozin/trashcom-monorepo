import pytest
from main import analyze_breakroom_text

@pytest.mark.parametrize("input_text,expected", [
    ('Breakroom appliance is broken.', {'score': 8, 'cleaned_text': ' is broken.'}),
    ('The breakroom appliance needs repair.', {'score': 8, 'cleaned_text': ' needs repair.'}),
    ('No breakroom appliances here.', {'score': 0, 'cleaned_text': 'No here.'}),
    ('Breakroom appliance and microwave.', {'score': 8, 'cleaned_text': ' and microwave.'}),
    ('', {'score': 0, 'cleaned_text': ''}),
    ('BREAKROOM APPLIANCE is working.', {'score': 8, 'cleaned_text': ' is working.'}),
])
def test_analyze_breakroom_text(input_text, expected):
    result = analyze_breakroom_text(input_text)
    assert result['score'] == expected['score']
    assert result['cleaned_text'] == expected['cleaned_text']
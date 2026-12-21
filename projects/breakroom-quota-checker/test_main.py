import pytest
from main import analyze_breakroom_text

@pytest.mark.parametrize("text,expected", [
    ("I need coffee maker and microwave for my breakroom.", {"score": 8, "cleaned_text": "I need  and  for my breakroom."}),
    ("I need a kettle and oven.", {"score": 6, "cleaned_text": "I need a  and ."}),
    ("No appliances mentioned.", {"score": 10, "cleaned_text": "No appliances mentioned."}),
    ("I need coffee machine, microwave, and fridge.", {"score": 2, "cleaned_text": "I need , and ."}),
    ("Breakroom appliance is broken.", {"score": 8, "cleaned_text": " is broken."}),
])
def test_analyze_breakroom_text(text, expected):
    result = analyze_breakroom_text(text)
    assert result['score'] == expected['score']
    assert result['cleaned_text'] == expected['cleaned_text']
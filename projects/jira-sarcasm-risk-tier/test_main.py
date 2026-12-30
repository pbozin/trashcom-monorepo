import pytest
from main import analyze_sarcasm

@pytest.mark.parametrize(
    'title,description,expected',
    [
        ('actually', 'it works perfectly', 'deeply absurd'),
        ('in fact', 'no way this could happen', 'deeply absurd'),
        ('seems like', 'everything is okay', 'mildly concerning'),
        ('this is not a problem', 'it should be fine', 'mildly concerning'),
        ('i just realized', 'it turns out', 'deeply absurd'),
        ('absolutely', 'impossible', 'deeply absurd'),
        ('no issues at all', 'everything is fine', 'mildly concerning'),
        ('i must have misread', 'it should be okay', 'mildly concerning'),
        ('it turns out', 'it works perfectly', 'mildly concerning'),
        ('really', 'it should be fine', 'mildly concerning'),
        ('', '', 'no sarcasm detected'),
        ('no problem', 'everything is great', 'no sarcasm detected'),
    ]
)
def test_analyze_sarcasm(title, description, expected):
    result = analyze_sarcasm(title, description)
    assert result == expected

@pytest.mark.parametrize(
    'title,description,expected',
    [
        ('this is not a problem', 'it should be fine', 'mildly concerning'),
        ('i just realized', 'it turns out', 'deeply absurd'),
        ('it turns out', 'it works perfectly', 'mildly concerning'),
    ]
)
def test_analyze_sarcasm_irony(title, description, expected):
    result = analyze_sarcasm(title, description)
    assert result == expected

# Test edge cases
@pytest.mark.parametrize(
    'title,description,expected',
    [
        ('', 'everything is fine', 'no sarcasm detected'),
        ('actually', '', 'no sarcasm detected'),
        ('', '', 'no sarcasm detected'),
    ]
)
def test_analyze_sarcasm_empty(title, description, expected):
    result = analyze_sarcasm(title, description)
    assert result == expected
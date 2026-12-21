import pytest
from main import analyze_breakroom_text

def test_analyze_breakroom_text():
    # Test case 1: Breakroom appliance is broken
    result = analyze_breakroom_text('Breakroom appliance is broken.')
    assert result['score'] == 8
    assert result['cleaned_text'] == ' is broken.'

    # Test case 2: The breakroom appliance needs repair
    result = analyze_breakroom_text('The breakroom appliance needs repair.')
    assert result['score'] == 8
    assert result['cleaned_text'] == ' needs repair.'

    # Test case 3: No breakroom appliances here
    result = analyze_breakroom_text('No breakroom appliances here.')
    assert result['score'] == 0
    assert result['cleaned_text'] == 'No here.'

    # Test case 4: Breakroom appliance and microwave
    result = analyze_breakroom_text('Breakroom appliance and microwave.')
    assert result['score'] == 8
    assert result['cleaned_text'] == ' and microwave.'

    # Test case 5: Empty input
    result = analyze_breakroom_text('')
    assert result['score'] == 0
    assert result['cleaned_text'] == ''

    # Test case 6: BREAKROOM APPLIANCE is working
    result = analyze_breakroom_text('BREAKROOM APPLIANCE is working.')
    assert result['score'] == 8
    assert result['cleaned_text'] == ' is working.'
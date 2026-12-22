import pytest
from main import analyze_breakroom_mentions

def test_analyze_breakroom_mentions():
    # Test case 1: Normal mention
    result = analyze_breakroom_mentions('Breakroom appliance is broken.')
    assert result['score'] == 8
    assert result['cleaned_text'] == ''
    
    # Test case 2: No mention
    result = analyze_breakroom_mentions('The coffee maker is working fine.')
    assert result['score'] == 0
    assert result['cleaned_text'] == 'The coffee maker is working fine.'
    
    # Test case 3: Multiple appliances
    result = analyze_breakroom_mentions('I need a microwave and a breakroom appliance.')
    assert result['score'] == 8
    assert result['cleaned_text'] == 'I need a microwave and ' 
    
    # Test case 4: No breakroom appliances
    result = analyze_breakroom_mentions('No breakroom appliances here.')
    assert result['score'] == 0
    assert result['cleaned_text'] == 'No breakroom appliances here.'
    
    # Test case 5: Case variation
    result = analyze_breakroom_mentions('A breakroom appliance is faulty.')
    assert result['score'] == 8
    assert result['cleaned_text'] == ''
    
    # Test case 6: Partial phrase
    result = analyze_breakroom_mentions('Breakroom appliance')
    assert result['score'] == 8
    assert result['cleaned_text'] == ''
    
    # Test case 7: Empty input
    result = analyze_breakroom_mentions('')
    assert result['score'] == 0
    assert result['cleaned_text'] == ''
    
    # Test case 8: All caps
    result = analyze_breakroom_mentions('BREAKROOM APPLIANCE')
    assert result['score'] == 8
    assert result['cleaned_text'] == ''
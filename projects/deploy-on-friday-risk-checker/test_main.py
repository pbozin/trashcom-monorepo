import pytest
from datetime import date
from main import calculate_risk_score

# Test cases: 15 varied cases covering edge cases and logic paths

# Case 1: Non-Friday, no meetings
def test_non_friday_no_meetings():
    assert calculate_risk_score(date(2024, 1, 1), []) == 0

# Case 2: Non-Friday, one meeting
def test_non_friday_one_meeting():
    assert calculate_risk_score(date(2024, 1, 2), ['10:00 AM']) == 0

# Case 3: Non-Friday, multiple meetings
def test_non_friday_multiple_meetings():
    assert calculate_risk_score(date(2024, 1, 3), ['10:00 AM', '11:30 AM']) == 0

# Case 4: Friday, no meetings
def test_friday_no_meetings():
    assert calculate_risk_score(date(2024, 1, 5), []) == 3

# Case 5: Friday, one meeting
def test_friday_one_meeting():
    assert calculate_risk_score(date(2024, 1, 5), ['10:00 AM']) == 8

# Case 6: Friday, multiple meetings
def test_friday_multiple_meetings():
    assert calculate_risk_score(date(2024, 1, 5), ['10:00 AM', '11:30 AM']) == 8

# Case 7: Friday, empty list (same as no meetings)
def test_friday_empty_list():
    assert calculate_risk_score(date(2024, 1, 5), []) == 3

# Case 8: Friday, meeting with string
def test_friday_meeting_string():
    assert calculate_risk_score(date(2024, 1, 5), ['11:00 AM']) == 8

# Case 9: Friday, meeting with mixed types
def test_friday_mixed_types():
    assert calculate_risk_score(date(2024, 1, 5), ['10:00 AM', 123]) == 8

# Case 10: Non-Friday, empty list
def test_non_friday_empty_list():
    assert calculate_risk_score(date(2024, 1, 4), []) == 0

# Case 11: Friday, meeting with None → should raise ValueError
def test_friday_meeting_none():
    with pytest.raises(ValueError, match="Invalid meeting time: meeting cannot be None or empty string."): 
        calculate_risk_score(date(2024, 1, 5), [None])

# Case 12: Friday, meeting with empty string → should raise ValueError
def test_friday_empty_string_meeting():
    with pytest.raises(ValueError, match="Invalid meeting time: meeting cannot be None or empty string."): 
        calculate_risk_score(date(2024, 1, 5), [''])

# Case 13: Friday, zero-length list → should return 3 (no meetings)
def test_friday_zero_length_list():
    assert calculate_risk_score(date(2024, 1, 5), []) == 3

# Case 14: Non-Friday, meeting with one item
def test_non_friday_single_item():
    assert calculate_risk_score(date(2024, 1, 6), ['10:00']) == 0

# Case 15: Edge: Invalid date (but valid in range)
def test_valid_date_edge():
    assert calculate_risk_score(date(2024, 12, 29), ['10:00 AM']) == 0

# Bonus: Verify no side effects or crashes
def test_no_crash():
    assert calculate_risk_score(date(2024, 1, 1), ['']) != None

# All assertions must pass — no mocking, no sleeps, no time.sleep()

if __name__ == '__main__':
    pytest.main(['-v'])
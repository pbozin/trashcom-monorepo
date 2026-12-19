import pytest
from datetime import date
from main import calculate_risk_score

# Test cases: 15 varied cases covering edge cases and logic paths

def test_non_friday_no_meetings():
    assert calculate_risk_score(date(2024, 1, 1), []) == 0

def test_non_friday_one_meeting():
    assert calculate_risk_score(date(2024, 1, 2), ['10:00 AM']) == 0

def test_non_friday_multiple_meetings():
    assert calculate_risk_score(date(2024, 1, 3), ['10:00 AM', '11:30 AM']) == 0

def test_friday_no_meetings():
    assert calculate_risk_score(date(2024, 1, 5), []) == 3

def test_friday_one_meeting():
    assert calculate_risk_score(date(2024, 1, 5), ['10:00 AM']) == 8

def test_friday_multiple_meetings():
    assert calculate_risk_score(date(2024, 1, 5), ['10:00 AM', '11:30 AM']) == 8

def test_friday_empty_list():
    assert calculate_risk_score(date(2024, 1, 5), []) == 3

def test_friday_meeting_string():
    assert calculate_risk_score(date(2024, 1, 5), ['11:00 AM']) == 8

def test_friday_mixed_types():
    assert calculate_risk_score(date(2024, 1, 5), ['10:00 AM', 123]) == 8

def test_non_friday_empty_list():
    assert calculate_risk_score(date(2024, 1, 4), []) == 0

def test_friday_meeting_none():
    assert calculate_risk_score(date(2024, 1, 5), [None]) == 8

def test_friday_empty_string_meeting():
    assert calculate_risk_score(date(2024, 1, 5), ['']) == 8

def test_friday_zero_length_list():
    assert calculate_risk_score(date(2024, 1, 5), []) == 3

def test_non_friday_single_item():
    assert calculate_risk_score(date(2024, 1, 6), ['10:00']) == 0

def test_valid_date_edge():
    assert calculate_risk_score(date(2024, 12, 29), ['10:00 AM']) == 0

def test_no_crash():
    assert calculate_risk_score(date(2024, 1, 1), ['']) != None

# Bonus: Validate that meeting parsing handles invalid inputs gracefully

def test_invalid_time_format():
    with pytest.raises(ValueError):
        calculate_risk_score(date(2024, 1, 1), ['invalid:time'])

# Bonus: Validate that meeting parsing handles malformed inputs

def test_meeting_with_non_string():
    assert calculate_risk_score(date(2024, 1, 5), [123, '10:00']) == 8

# Bonus: Validate that meeting parsing handles empty input

def test_empty_meeting_input():
    assert calculate_risk_score(date(2024, 1, 5), []) == 3

# Bonus: Validate that meeting parsing handles mixed valid/invalid

def test_mixed_valid_invalid():
    assert calculate_risk_score(date(2024, 1, 5), ['10:00', None, '11:00']) == 8

if __name__ == '__main__':
    pytest.main(['-v'])
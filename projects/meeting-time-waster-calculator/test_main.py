import pytest
from main import get_meeting_duration

# Test cases: all combinations of seniority and department
TEST_CASES = [
    ('Junior', 'HR'),
    ('Junior', 'Engineering'),
    ('Junior', 'Finance'),
    ('Mid', 'HR'),
    ('Mid', 'Engineering'),
    ('Mid', 'Finance'),
    ('Senior', 'HR'),
    ('Senior', 'Engineering'),
    ('Senior', 'Finance'),
]

@pytest.mark.parametrize('seniority, department', TEST_CASES)
def test_meeting_duration_valid_range(seniority, department):
    result = get_meeting_duration(seniority, department)
    assert 'Meeting duration: ' in result
    assert 'minutes' in result
    assert 'Seniority: ' in result
    assert 'Department: ' in result
    assert 'Excuse: ' in result
    duration_str = result.split('minutes')[0].strip()
    duration = int(duration_str.split(' ')[-1])
    assert 30 <= duration <= 90

@pytest.mark.parametrize('seniority, department', TEST_CASES)
def test_mid_engineering_default(seniority, department):
    if seniority == 'Mid' and department == 'Engineering':
        result = get_meeting_duration(seniority, department)
        assert '60' in result

# Edge case: invalid inputs (should still return valid string)
@pytest.mark.parametrize('seniority, department', [
    ('Invalid', 'HR'),
    ('Junior', 'Invalid'),
    ('Senior', 'Finance'),
    ('', 'HR'),
    ('Mid', ''),
    ('X', 'Engineering'),
    ('', ''),
])
def test_invalid_inputs(seniority, department):
    result = get_meeting_duration(seniority, department)
    if seniority not in ['Junior', 'Mid', 'Senior'] or department not in ['HR', 'Engineering', 'Finance']:
        assert 'Error: Invalid input' in result
    else:
        assert 'Meeting duration' in result
        assert 'minutes' in result
        assert 'Seniority: ' in result
        assert 'Department: ' in result
        assert 'Excuse: ' in result
        duration = int(result.split('minutes')[0].strip().split(' ')[-1])
        assert 30 <= duration <= 90
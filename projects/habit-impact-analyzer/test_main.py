import pytest
from main import analyze_habit_severity

def test_analyze_habit_severity(input_activities, expected):
    result = analyze_habit_severity(input_activities)
    assert result == expected

@pytest.mark.parametrize("input_activities,expected", [
    ("drink water, brush teeth, walk, eat, sleep, read, work, exercise, meditate, call, text, check phone", {
        'activities': [
            {'activity': 'drink water', 'severity': 'critical breach'},
            {'activity': 'brush teeth', 'severity': 'high-risk violation'},
            {'activity': 'walk', 'severity': 'systemic exposure'},
            {'activity': 'eat', 'severity': 'critical breach'},
            {'activity': 'sleep', 'severity': 'high-risk violation'},
            {'activity': 'read', 'severity': 'minimal compliance'},
            {'activity': 'work', 'severity': 'critical breach'},
            {'activity': 'exercise', 'severity': 'systemic exposure'},
            {'activity': 'meditate', 'severity': 'high-risk violation'},
            {'activity': 'call', 'severity': 'critical breach'},
            {'activity': 'text', 'severity': 'minimal compliance'},
            {'activity': 'check phone', 'severity': 'high-risk violation'}
        ]
    }),
    ("brush teeth, eat", {
        'activities': [
            {'activity': 'brush teeth', 'severity': 'high-risk violation'},
            {'activity': 'eat', 'severity': 'critical breach'}
        ]
    }),
    ("read, text", {
        'activities': [
            {'activity': 'read', 'severity': 'minimal compliance'},
            {'activity': 'text', 'severity': 'minimal compliance'}
        ]
    }),
    ("", {'error': 'Input must be a non-empty string'}),
    (None, {'error': 'Input must be a non-empty string'}),
    ("invalid habit", {'error': 'Invalid habit detected: "invalid habit"'}),
])
def test_analyze_habit_severity(input_activities, expected):
    result = analyze_habit_severity(input_activities)
    assert result == expected

@pytest.mark.parametrize("input_activities", [
    "drink water, brush teeth, walk, eat, sleep, read, work, exercise, meditate, call, text, check phone",
    "brush teeth, eat, read",
    "work, exercise"
])
def test_non_empty_input(input_activities):
    result = analyze_habit_severity(input_activities)
    assert isinstance(result, dict)
    assert 'activities' in result or 'error' in result

# Edge case: malformed input
@pytest.mark.parametrize("input_activities", [
    None,
    "",
    "   ",
    "invalid, habit, with, spaces   "
])
def test_edge_cases(input_activities):
    result = analyze_habit_severity(input_activities)
    if input_activities is None or input_activities == "" or input_activities == "   ":
        assert result.get('error') == 'Input must be a non-empty string'
    else:
        assert result.get('error') == 'Invalid habit detected: "invalid"'
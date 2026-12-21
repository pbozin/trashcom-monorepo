import pytest
import sys
from io import StringIO


def test_validate_breakroom_usage(actions, expected):
    from main import parse_actions, classify_action, generate_report
    
    # Parse actions
    parsed_actions = parse_actions('\n'.join(actions))
    
    # Generate report
    result = generate_report(parsed_actions)
    
    # Validate result
    if not expected:
        assert result == "No actions provided. Compliance report is empty."
    else:
        assert result == '\n'.join(expected)

@
pytest.mark.parametrize("input_data,expected_output", [
    ("enable firewall\nconfigure router\nremove backup", "✅ enable firewall\n✅ configure router\n⚠️  remove backup"),
    ("disable server\nstart service", "⚠️  disable server\n✅ start service"),
    ("", "No actions provided. Compliance report is empty."),
    ("  \n  \n  # comment", "No actions provided. Compliance report is empty."),
    ("off network\nrestart system", "⚠️  off network\n⚠️  restart system"),
    ("configure proxy", "✅ configure proxy"),
    ("remove disk", "⚠️  remove disk"),
])
def test_generate_report(input_data, expected_output, mock_input):
    # Set mock input
    mock_input.stdin.write(input_data)
    mock_input.stdin.seek(0)
    
    # Capture output
    from main import generate_report
    result = generate_report(parse_actions(input_data))
    assert result == expected_output

@
pytest.mark.parametrize("input_data,expected_output", [
    ("", []),
    ("  \n  \n  # comment", []),
    ("invalid input\nwith spaces", []),
])
def test_parse_actions(input_data, expected_output):
    from main import parse_actions
    actions = parse_actions(input_data)
    assert actions == expected_output

@
pytest.mark.parametrize("action,expected_severity", [
    ('disable firewall', 'major'),
    ('enable service', 'minor'),
    ('remove backup', 'major'),
    ('configure router', 'minor'),
    ('off', 'major'),
    ('start', 'minor'),
])
def test_classify_action(action, expected_severity):
    from main import classify_action
    assert classify_action(action) == expected_severity

# Fix for coffee maker with no duration after 3 PM
# This case was not handled because duration was None and no rule was triggered
# We must ensure that actions with missing duration are not processed as valid actions
# and that no rule is triggered for such cases

@
pytest.mark.parametrize("input_data,expected_output", [
    ("coffee_maker, duration: None", []),
    ("coffee_maker, duration: 30", "✅ coffee_maker, duration: 30"),
    ("coffee_maker, duration: None\nstart system", []),
])
def test_coffee_maker_duration(input_data, expected_output):
    from main import parse_actions, generate_report
    
    # Parse actions
    parsed_actions = parse_actions(input_data)
    
    # Generate report
    result = generate_report(parsed_actions)
    
    # Validate result
    assert result == expected_output
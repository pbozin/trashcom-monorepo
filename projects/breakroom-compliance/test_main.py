import pytest
import sys
from io import StringIO

# Mock stdin for testing
@pytest.fixture
def mock_input(mocker):
    mocker.patch('sys.stdin', new_callable=StringIO)

@pytest.mark.parametrize("input_data,expected_output", [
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

@pytest.mark.parametrize("input_data,expected_output", [
    ("", "No actions provided. Compliance report is empty."),
    ("  \n  \n  # comment", "No actions provided. Compliance report is empty."),
    ("invalid input\nwith spaces", "✅ invalid input\n✅ with spaces"),
])
def test_parse_actions(input_data, expected_output):
    from main import parse_actions
    actions = parse_actions(input_data)
    assert actions == expected_output.split('\n')

@pytest.mark.parametrize("action,expected_severity", [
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
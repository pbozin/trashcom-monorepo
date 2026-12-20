import pytest
from main import audit_chat_logs

# Test cases with expected outputs
TEST_CASES = [
    (['left coffee on desk'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['forgot to drink water'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['meeting notes', 'good morning'], []),
    (['left coffee on desk', 'forgot to drink water'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['I sipped my coffee and left it on the desk', 'I didn't drink water today'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['Team meeting: discuss hydration', 'coffee spilled on keyboard'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['I forgot to refill my water bottle', 'left my mug on the table'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['good day', 'no issues'], []),
    (['I drank water at 3 PM', 'I left coffee on the desk at 1 PM'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['I didn’t drink water, but I did drink tea'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['coffee spilled on report', 'water bottle was full'], []),
    (['I left my coffee cup on the desk and forgot to drink it'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['I sipped water and then left it on the desk'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['I didn’t drink anything, just stared at the coffee machine'], []),
    (['I left my water bottle on the desk and walked away'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
    (['I forgot to drink water, and I left coffee on the desk'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'Level 5 Incident: Team Lead: Water Hydration Protocol Violation']),
]

@pytest.mark.parametrize("input_logs,expected", TEST_CASES)
def test_audit_chat_logs(input_logs, expected):
    """
    Test that audit_chat_logs correctly identifies hydration or desk-related incidents.
    """
    result = audit_chat_logs(input_logs)
    assert result == expected

# Edge case: empty input
@pytest.mark.parametrize("input_logs,expected", [([], [])])
def test_empty_input(input_logs, expected):
    """
    Test that empty input returns empty list.
    """
    result = audit_chat_logs(input_logs)
    assert result == expected

# Edge case: all non-matching entries
@pytest.mark.parametrize("input_logs,expected", [['random thoughts', 'no coffee'], []])
def test_no_keywords(input_logs, expected):
    """
    Test that logs with no hydration or desk items return no incidents.
    """
    result = audit_chat_logs(input_logs)
    assert result == expected

# Bonus: test with mixed case and punctuation
@pytest.mark.parametrize("input_logs,expected", [['FORGOT TO DRINK WATER!', 'left coffee on desk'], ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation']])
def test_case_insensitive(input_logs, expected):
    """
    Test that the function is case-insensitive and handles punctuation.
    """
    result = audit_chat_logs(input_logs)
    assert result == expected
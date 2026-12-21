import pytest
from main import validate_breakroom_usage

def test_validate_breakroom_usage():
    # Test case 1: Coffee maker after 3 PM and microwave over 30 seconds
    actions = [
        {"timestamp": 150000, "appliance": "coffee_maker", "duration": 60},
        {"timestamp": 150001, "appliance": "microwave", "duration": 45},
        {"timestamp": 149999, "appliance": "coffee_maker", "duration": 30}
    ]
    expected = [
        {
            "action": {"timestamp": 150000, "appliance": "coffee_maker", "duration": 60},
            "rule": "coffee_maker_after_3pm",
            "severity": "high"
        },
        {
            "action": {"timestamp": 150001, "appliance": "microwave", "duration": 45},
            "rule": "microwave_left_on_too_long",
            "severity": "medium"
        }
    ]
    result = validate_breakroom_usage(actions)
    assert result == expected

    # Test case 2: All actions before 3 PM and under 30 seconds
    actions = [
        {"timestamp": 149999, "appliance": "coffee_maker", "duration": 30},
        {"timestamp": 149998, "appliance": "microwave", "duration": 20}
    ]
    expected = []
    result = validate_breakroom_usage(actions)
    assert result == expected

    # Test case 3: Microwave over 30 seconds at 3 PM
    actions = [
        {"timestamp": 150000, "appliance": "microwave", "duration": 40}
    ]
    expected = [
        {
            "action": {"timestamp": 150000, "appliance": "microwave", "duration": 40},
            "rule": "microwave_left_on_too_long",
            "severity": "medium"
        }
    ]
    result = validate_breakroom_usage(actions)
    assert result == expected

    # Test case 4: Malformed action with None duration
    actions = [
        {"timestamp": 150000, "appliance": "coffee_maker", "duration": None}
    ]
    expected = []
    result = validate_breakroom_usage(actions)
    assert result == expected

    # New test case: Coffee maker with None duration
    actions = [
        {"timestamp": 150000, "appliance": "coffee_maker", "duration": None}
    ]
    expected = []
    result = validate_breakroom_usage(actions)
    assert result == expected
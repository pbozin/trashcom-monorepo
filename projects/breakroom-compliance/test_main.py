import pytest
from main import validate_breakroom_usage

def test_validate_breakroom_usage():
    # Test case 1: Coffee maker after 3 PM and microwave over 30 seconds
    actions1 = [
        {"timestamp": 150000, "appliance": "coffee_maker", "duration": 60},
        {"timestamp": 150001, "appliance": "microwave", "duration": 45},
        {"timestamp": 149999, "appliance": "coffee_maker", "duration": 30}
    ]
    expected1 = [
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
    assert validate_breakroom_usage(actions1) == expected1
    
    # Test case 2: No violations (all before 3 PM or duration <= 30)
    actions2 = [
        {"timestamp": 149999, "appliance": "coffee_maker", "duration": 30},
        {"timestamp": 149998, "appliance": "microwave", "duration": 20}
    ]
    expected2 = []
    assert validate_breakroom_usage(actions2) == expected2
    
    # Test case 3: Microwave only, duration 40 (should trigger)
    actions3 = [
        {"timestamp": 150000, "appliance": "microwave", "duration": 40}
    ]
    expected3 = [
        {
            "action": {"timestamp": 150000, "appliance": "microwave", "duration": 40},
            "rule": "microwave_left_on_too_long",
            "severity": "medium"
        }
    ]
    assert validate_breakroom_usage(actions3) == expected3
    
    # Test case 4: Coffee maker with None duration (should not trigger)
    actions4 = [
        {"timestamp": 150000, "appliance": "coffee_maker", "duration": None}
    ]
    expected4 = []
    assert validate_breakroom_usage(actions4) == expected4
    
    # Test case 5: Coffee maker with None duration (duplicate, should not trigger)
    actions5 = [
        {"timestamp": 150000, "appliance": "coffee_maker", "duration": None}
    ]
    expected5 = []
    assert validate_breakroom_usage(actions5) == expected5
    
    # Test case 6: Coffee maker with no duration (edge case)
    actions6 = [
        {"timestamp": 150000, "appliance": "coffee_maker", "duration": None}
    ]
    expected6 = []
    assert validate_breakroom_usage(actions6) == expected6
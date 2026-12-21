import pytest
from main import validate_breakroom_usage

@pytest.mark.parametrize(
    "actions,expected",
    [
        (
            [
                {"timestamp": 150000, "appliance": "coffee_maker", "duration": 60},
                {"timestamp": 150001, "appliance": "microwave", "duration": 45},
                {"timestamp": 149999, "appliance": "coffee_maker", "duration": 30}
            ],
            [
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
        ),
        (
            [
                {"timestamp": 149999, "appliance": "coffee_maker", "duration": 30},
                {"timestamp": 149998, "appliance": "microwave", "duration": 20}
            ],
            []
        ),
        (
            [
                {"timestamp": 150000, "appliance": "microwave", "duration": 40}
            ],
            [
                {
                    "action": {"timestamp": 150000, "appliance": "microwave", "duration": 40},
                    "rule": "microwave_left_on_too_long",
                    "severity": "medium"
                }
            ]
        ),
        (
            [],
            []
        ),
        (
            [
                {"timestamp": 150000, "appliance": "unknown", "duration": 60}
            ],
            []
        ),
        (
            [
                {"timestamp": 150000, "appliance": "coffee_maker", "duration": None}
            ],
            []
        )
    ]
)
def test_validate_breakroom_usage(actions, expected):
    result = validate_breakroom_usage(actions)
    assert result == expected
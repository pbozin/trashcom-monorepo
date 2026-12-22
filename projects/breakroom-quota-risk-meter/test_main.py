import pytest
from main import calculate_risk_tier

@pytest.mark.parametrize(
    "minutes_spent,items_consumed,expected_tier,expected_message",
    [
        (0, 0, "Tier 1", "You're just chilling, no worries!"),
        (15, 0, "Tier 1", "You're just chilling, no worries!"),
        (30, 0, "Tier 2", "You're getting a little too cozy here."),
        (45, 0, "Tier 3", "You're getting a little too cozy here."),
        (60, 0, "Tier 4", "This breakroom is not for you.\nYou're on thin ice."),
        (75, 0, "Tier 5", "You've crossed the line.\nThis breakroom is now a crime scene."),
        (0, 1, "Tier 1", "You're just chilling, no worries!"),
        (0, 2, "Tier 2", "You're a bit off, but not a problem."),
        (0, 3, "Tier 3", "You're getting a little too cozy here."),
        (15, 3, "Tier 3", "You're getting a little too cozy here."),
        (30, 3, "Tier 4", "This breakroom is not for you.\nYou're on thin ice."),
        (45, 3, "Tier 5", "You've crossed the line.\nThis breakroom is now a crime scene."),
        (60, 5, "Tier 5", "You've crossed the line.\nThis breakroom is now a crime scene.")
    ]
)
def test_calculate_risk_tier(minutes_spent, items_consumed, expected_tier, expected_message):
    tier, message = calculate_risk_tier(minutes_spent, items_consumed)
    assert tier == expected_tier
    assert message == expected_message
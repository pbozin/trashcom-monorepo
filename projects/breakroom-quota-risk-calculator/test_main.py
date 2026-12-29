import pytest
from main import calculate_risk_tier

@pytest.mark.parametrize(
    "hour, user_count, expected_tier, expected_commentary",
    [
        (9, 50, "Tier 1", "A serene morning at 9:00. Only 50 users — the breakroom is calm and unbothered."),
        (14, 250, "Tier 2", "Midday at 14:00. 250 users in the breakroom — a comfortable hum, not a roar."),
        (17, 550, "Tier 3", "Peak hours at 17:00. 550 users — the breakroom is bustling, but still under control."),
        (20, 700, "Tier 4", "Peak hours at 20:00. 700 users — the breakroom is in full chaos, and we must act now."),
    ]
)
def test_calculate_risk_tier(hour, user_count, expected_tier, expected_commentary):
    tier, commentary = calculate_risk_tier(hour, user_count)
    assert tier == expected_tier
    assert commentary == expected_commentary

@pytest.mark.parametrize(
    "hour, user_count",
    [
        (-1, 100),
        (24, 100),
        (0, 0),
        (0, -1),
        (12, -5),
    ]
)
def test_invalid_inputs(hour, user_count):
    with pytest.raises((ValueError, TypeError)):
        calculate_risk_tier(hour, user_count)
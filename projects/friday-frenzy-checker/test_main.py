import pytest
from main import calculate_risk


def test_high_mood_3_cups_4_hours():
    result = calculate_risk('high', 3, 4)
    assert result == 'Critical: 98% chance of spontaneous server meltdown — the team is on fire, and the coffee is the spark!'


def test_low_mood_1_cup_1_hour():
    result = calculate_risk('low', 1, 1)
    assert result == 'Low: 12% chance of minor hiccup — just a small glitch, like a typo in a love letter!'


def test_medium_mood_2_cups_2_hours():
    result = calculate_risk('medium', 2, 2)
    assert result == 'Moderate: 55% chance of delayed rollout — the team is tired, but still functional!'


def test_invalid_mood():
    with pytest.raises(ValueError) as excinfo:
        calculate_risk('invalid', 1, 1)
    assert 'Invalid input' in str(excinfo.value)


def test_negative_coffee_cups():
    with pytest.raises(ValueError) as excinfo:
        calculate_risk('high', -1, 2)
    assert 'Invalid input' in str(excinfo.value)


def test_negative_meeting_hours():
    with pytest.raises(ValueError) as excinfo:
        calculate_risk('high', 2, -1)
    assert 'Invalid input' in str(excinfo.value)


def test_zero_coffee_low_mood():
    result = calculate_risk('low', 0, 1)
    assert result == 'Low: 12% chance of minor hiccup — just a small glitch, like a typo in a love letter!'


def test_medium_mood_1_cup_2_hours():
    result = calculate_risk('medium', 1, 2)
    assert result == 'Moderate: 55% chance of delayed rollout — the team is tired, but still functional!'


def test_high_mood_2_cups_3_hours():
    result = calculate_risk('high', 2, 3)
    assert result == 'Critical: 98% chance of spontaneous server meltdown — the team is on fire, and the coffee is the spark!'


def test_low_mood_1_cup_3_hours():
    result = calculate_risk('low', 1, 3)
    assert result == 'Low: 12% chance of minor hiccup — just a small glitch, like a typo in a love letter!'


def test_medium_mood_3_cups_1_hour():
    result = calculate_risk('medium', 3, 1)
    assert result == 'Moderate: 55% chance of delayed rollout — the team is tired, but still functional!'


def test_high_mood_0_cups_1_hour():
    result = calculate_risk('high', 0, 1)
    assert result == 'Critical: 98% chance of spontaneous server meltdown — the team is on fire, and the coffee is the spark!'


def test_low_mood_2_cups_2_hours():
    result = calculate_risk('low', 2, 2)
    assert result == 'Low: 12% chance of minor hiccup — just a small glitch, like a typo in a love letter!'


def test_medium_mood_2_cups_4_hours():
    result = calculate_risk('medium', 2, 4)
    assert result == 'Moderate: 55% chance of delayed rollout — the team is tired, but still functional!'


def test_high_mood_4_cups_6_hours():
    result = calculate_risk('high', 4, 6)
    assert result == 'Critical: 98% chance of spontaneous server meltdown — the team is on fire, and the coffee is the spark!'


def test_low_mood_0_cups_4_hours():
    result = calculate_risk('low', 0, 4)
    assert result == 'Low: 12% chance of minor hiccup — just a small glitch, like a typo in a love letter!'


def test_medium_mood_1_cup_1_hour():
    result = calculate_risk('medium', 1, 1)
    assert result == 'Moderate: 55% chance of delayed rollout — the team is tired, but still functional!'


def test_all_invalid_inputs():
    with pytest.raises(ValueError) as excinfo:
        calculate_risk('high', -1, -1)
    assert 'Invalid input' in str(excinfo.value)

if __name__ == '__main__':
    pytest.main([__file__])
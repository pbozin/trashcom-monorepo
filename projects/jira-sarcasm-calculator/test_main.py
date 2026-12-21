import pytest
from main import map_risk_to_sarcasm


@pytest.mark.parametrize("risk_score,expected", [
    (1, "Minor: This task is clearly a masterpiece of chaos."),
    (10, "Minor: This task is clearly a masterpiece of chaos."),
    (20, "Minor: This task is clearly a masterpiece of chaos."),
    (21, "Moderate: This task is just average, like a lukewarm cup of coffee."),
    (50, "Moderate: This task is just average, like a lukewarm cup of coffee."),
    (51, "Severe: This task is so unstable, it could collapse under its own weight."),
    (80, "Severe: This task is so unstable, it could collapse under its own weight."),
    (81, "Critical: This task is clearly a masterpiece of chaos. (Seriously, who even thought of this?)"),
    (100, "Critical: This task is clearly a masterpiece of chaos. (Seriously, who even thought of this?)"),
])
def test_map_risk_to_sarcasm(risk_score, expected):
    result = map_risk_to_sarcasm(risk_score)
    assert result == expected


@pytest.mark.parametrize("invalid_score", [
    0,
    101,
    -1,
    1.5,
    None,
    True,
])
def test_invalid_input(invalid_score):
    with pytest.raises(ValueError):
        map_risk_to_sarcasm(invalid_score)


if __name__ == "__main__":
    # Example usage
    print(map_risk_to_sarcasm(50))

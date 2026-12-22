import pytest
from main import get_sarcasm_verdict


@pytest.mark.parametrize("score", [1, 25, 50, 75, 100])
def test_valid_scores(score):
    """
    Test that valid integer scores between 1 and 100 produce correct severity and sarcastic verdict.
    """
    verdict = get_sarcasm_verdict(score)
    assert verdict.startswith(f'{"Minor" if score <= 25 else "Moderate" if score <= 50 else "Severe" if score <= 75 else "Critical"}: ')


@pytest.mark.parametrize("score", [True, 0, 101, -1, 3.14, 1.5])
def test_invalid_inputs(score):
    """
    Test that invalid inputs (boolean, out of range, float) raise ValueError.
    """
    with pytest.raises(ValueError):
        get_sarcasm_verdict(score)


if __name__ == "__main__":
    # Example usage
    print(get_sarcasm_verdict(10))
    print(get_sarcasm_verdict(90))
    print(get_sarcasm_verdict(50))
    print(get_sarcasm_verdict(75))
    print(get_sarcasm_verdict(100))
    print(get_sarcasm_verdict(1))
    print(get_sarcasm_verdict(25))
    print(get_sarcasm_verdict(50))
    print(get_sarcasm_verdict(75))
    print(get_sarcasm_verdict(100))

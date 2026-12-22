import pytest
from main import get_sarcasm_verdict

@pytest.mark.parametrize("score", [1, 25, 50, 75, 100])
def test_valid_scores(score):
    """
    Test that valid integer scores between 1 and 100 produce correct severity and sarcastic verdict.
    """
    verdict = get_sarcasm_verdict(score)
    assert verdict.startswith(f'Minor') or verdict.startswith(f'Moderate') or verdict.startswith(f'Severe') or verdict.startswith(f'Critical')

@pytest.mark.parametrize("score", [0, 101, -1])
def test_invalid_scores(score):
    """
    Test that scores outside the 1-100 range raise a ValueError.
    """
    with pytest.raises(ValueError):
        get_sarcasm_verdict(score)

@pytest.mark.parametrize("score", [True, False, 3.14])
def test_boolean_and_float_scores(score):
    """
    Test that boolean and float inputs raise a ValueError.
    """
    with pytest.raises(ValueError):
        get_sarcasm_verdict(score)
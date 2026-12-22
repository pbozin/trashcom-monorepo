import pytest
from main import get_sarcasm_verdict

@pytest.mark.parametrize("score", [1, 25, 50, 75, 100])
def test_valid_scores(score):
    """
    Test that valid integer scores between 1 and 100 produce correct severity and sarcastic verdict.
    """
    verdict = get_sarcasm_verdict(score)
    assert verdict.startswith(f'{
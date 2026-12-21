import pytest
from main import score_passive_aggressive_tone

def test_score_passive_aggressive_tone():
    # Test cases with expected scores
    assert score_passive_aggressive_tone("i don't care what you think, just go ahead and do it.") == 3
    assert score_passive_aggressive_tone("i don't know, just do it") == 2
    assert score_passive_aggressive_tone("you're so annoying, i can't even focus") == 5
    assert score_passive_aggressive_tone("i'm fine, thanks") == 1
    assert score_passive_aggressive_tone("i don't know, i don't care") == 4
    assert score_passive_aggressive_tone("i'm not interested") == 3
    assert score_passive_aggressive_tone("please don't bother me") == 2
    assert score_passive_aggressive_tone("i'm fine, everything's good") == 1
    assert score_passive_aggressive_tone("i don't know, i don't care") == 4
    assert score_passive_aggressive_tone("i'm not interested in this") == 3
    assert score_passive_aggressive_tone("i don't care") == 2
    assert score_passive_aggressive_tone("i'm fine") == 1
    assert score_passive_aggressive_tone("i don't know") == 2
    assert score_passive_aggressive_tone("i'm not interested") == 3
    assert score_passive_aggressive_tone("i don't care") == 2
    assert score_passive_aggressive_tone("i'm fine") == 1
    assert score_passive_aggressive_tone("i don't know") == 2
    assert score_passive_aggressive_tone("i'm not interested") == 3
    assert score_passive_aggressive_tone("i don't care") == 2

@pytest.mark.parametrize("text,expected", [
    ("", 0),
    (None, 0),
    ("   ", 0),
])
def test_score_passive_aggressive_tone_empty(text, expected):
    assert score_passive_aggressive_tone(text) == expected
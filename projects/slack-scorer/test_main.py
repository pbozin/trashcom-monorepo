import pytest
from main import score_tone

def test_score_tone():
    assert score_tone("i don't care what you think, just go ahead and do it.") == 3
    assert score_tone("i don't care what you think") == 3
    assert score_tone("i don't care what you think, i'm not going to change") == 3
    assert score_tone("i care what you think") == 0
    assert score_tone("i don't care what you think, just do it") == 3
    assert score_tone("i don't care what you think, go ahead") == 3
    assert score_tone("i don't care what you think, just go ahead") == 3
    assert score_tone("i don't care what you think, just do it") == 3
    assert score_tone("i don't care what you think, i'm not going to change") == 3
    assert score_tone("i don't care what you think") == 3
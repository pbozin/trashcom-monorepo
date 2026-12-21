import pytest
from main import score_tone

def test_score_tone(text, expected):
    assert score_tone(text) == expected

@pytest.mark.parametrize("text,expected", [
    ("i don't care what you think, just go ahead and do it.", 3),
    ("i don't care what you think", 3),
    ("i don't care what you think, i'm not going to change", 3),
    ("i care what you think", 0),
    ("i don't care what you think, just do it", 3),
    ("i don't care what you think, go ahead", 3),
    ("i don't care what you think, just go ahead", 3),
    ("i don't care what you think, just do it", 3),
    ("i don't care what you think, i'm not going to change", 3),
    ("i don't care what you think", 3),
])
def test_score_tone(text, expected):
    assert score_tone(text) == expected
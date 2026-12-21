import pytest
from main import score_passive_aggressive_tone

@pytest.mark.parametrize("text,expected", [
    ("i don't care what you think, just go ahead and do it.", 3),
    ("i don't know, just do it", 2),
    ("sure, i'll do it", 0),
    ("you're so annoying, i can't even focus", 5),
    ("i'm fine, thanks", 1),
    ("i don't know, i don't care", 4),
    ("i'm not interested", 3),
    ("please don't bother me", 2),
    ("i'm fine, everything's good", 1),
    ("i don't know, i don't care", 4),
    ("i'm not interested in this", 3),
    ("i don't care", 2),
    ("i'm fine", 1),
    ("i don't know", 2),
    ("i'm not interested", 3),
    ("i don't care", 2),
    ("i'm fine", 1),
    ("i don't know", 2),
    ("i'm not interested", 3),
    ("i don't care", 2),
])
def test_score_passive_aggressive_tone(text, expected):
    assert score_passive_aggressive_tone(text) == expected

@pytest.mark.parametrize("text,expected", [
    ("", 0),
    (None, 0),
    ("   ", 0),
])
def test_score_passive_aggressive_tone_empty(text, expected):
    assert score_passive_aggressive_tone(text) == expected
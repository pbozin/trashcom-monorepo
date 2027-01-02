import pytest
from main import score_text

def test_score_text_empty_string():
    assert score_text('') == 0

def test_score_text_single_word():
    assert score_text('hello') == 10

def test_score_text_multiple_words():
    assert score_text('legacy tech debt') == 36
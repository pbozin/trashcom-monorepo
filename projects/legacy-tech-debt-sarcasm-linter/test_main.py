import pytest
from main import score_text

@pytest.mark.parametrize('text, expected_score', [
    ('', 0),
    ('hello', 10),
    ('legacy tech debt', 36)
])
def test_score_text(text, expected_score):
    assert score_text(text) == expected_score
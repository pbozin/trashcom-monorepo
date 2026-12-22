import pytest
from main import jargonify

@pytest.mark.parametrize("input_sentence,expected_output", [
    ("the cat is on the table", "said cat equals on said table"),
    ("a dog with a tail", "an dog using an tail"),
    ("is this working", "equals this working"),
    ("the", "Error: Input too short or empty."),
    ("a", "Error: Input too short or empty."),
    ("", "Error: Input too short or empty."),
    ("a small one", "an small one"),
    ("with to in by", "using for in via"),
    ("a cat and a dog", "an cat plus an dog"),",
    ("the cat is with a dog", "said cat equals using an dog")
])

def test_jargonify():
    assert jargonify(input_sentence) == expected_output

@pytest.mark.parametrize("input_sentence", [
    None,
    "  ",
    "  ",
    "  ",
])

def test_jargonify_edge_cases(input_sentence):
    result = jargonify(input_sentence)
    assert result == "Error: Input too short or empty."

if __name__ == '__main__':
    pytest.main([__file__])
import pytest

from main import generate_delay_sequence


@pytest.mark.parametrize("input_text,expected", [
    ("fix typo in comment", [
        "Minor rework: fix typo in comment", 
        "Moderate delay: Re-evaluate fix typo in comment in next sprint.", 
        "Major delay: Full freeze on fix typo in comment until review.", 
        "Full project freeze: All work on fix typo in comment suspended.", 
    ]),
    ("update documentation", [
        "Minor rework: update documentation", 
        "Moderate delay: Re-evaluate update documentation in next sprint.", 
        "Major delay: Full freeze on update documentation until review.", ",
        "Full project freeze: All work on update documentation suspended.", 
    ]),
    ("", [
        "No input provided.",
    ]),
    (None, [
        "No input provided.",
    ]),
])
def test_generate_delay_sequence(input_text, expected):
    result = generate_delay_sequence(input_text)
    assert result == expected
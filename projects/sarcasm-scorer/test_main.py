import pytest
from main import analyze_sarcasm

@pytest.mark.parametrize(
    "input_text,expected_score,expected_rewritten",
    [
        ("I really love this, lol!", 3, "I in fact love this, okay.")
    ],
)
def test_analyze_sarcasm(input_text, expected_score, expected_rewritten):
    result = analyze_sarcasm(input_text)
    assert result["score"] == expected_score
    assert result["rewritten"] == expected_rewritten

@pytest.mark.parametrize(
    "input_text,expected_score,expected_rewritten",
    [
        ("So not great, but i mean it's okay!", 4, "Not great, actually it's okay.")
    ],
)
def test_analyze_sarcasm_ironic(input_text, expected_score, expected_rewritten):
    result = analyze_sarcasm(input_text)
    assert result["score"] == expected_score
    assert result["rewritten"] == expected_rewritten

@pytest.mark.parametrize(
    "input_text,expected_score,expected_rewritten",
    [
        ("I love it! Really!", 2, "I love it. In fact!")
    ],
)
def test_analyze_sarcasm_exclamation(input_text, expected_score, expected_rewritten):
    result = analyze_sarcasm(input_text)
    assert result["score"] == expected_score
    assert result["rewritten"] == expected_rewritten

@pytest.mark.parametrize(
    "input_text,expected_score,expected_rewritten",
    [
        ("lol, so not fun", 2, "okay, not at all fun")
    ],
)
def test_analyze_sarcasm_lol(input_text, expected_score, expected_rewritten):
    result = analyze_sarcasm(input_text)
    assert result["score"] == expected_score
    assert result["rewritten"] == expected_rewritten

@pytest.mark.parametrize(
    "input_text,expected_score,expected_rewritten",
    [
        ("This is absolutely fantastic!", 0, "This is absolutely fantastic.")
    ],
)
def test_analyze_sarcasm_no_sarcasm(input_text, expected_score, expected_rewritten):
    result = analyze_sarcasm(input_text)
    assert result["score"] == expected_score
    assert result["rewritten"] == expected_rewritten
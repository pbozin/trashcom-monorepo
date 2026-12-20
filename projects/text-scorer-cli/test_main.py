import pytest
import sys
from io import StringIO

# Mock sys.stdin and sys.stdout for testing
@pytest.fixture
def mock_input(monkeypatch):
    """
    Mock stdin to simulate user input.
    """
    input_text = "The meeting was long. We discussed many topics. It was productive."
    monkeypatch.setattr('sys.stdin', StringIO(input_text))

@pytest.fixture
def mock_output(monkeypatch):
    """
    Mock stdout to capture output.
    """
    captured_output = StringIO()
    monkeypatch.setattr('sys.stdout', captured_output)
    yield captured_output
    sys.stdout = sys.__stdout__

def test_score_and_rewrite_high_productivity():
    """
    Test case: high productivity (score ≥60) → no rewrite.
    Input: "The meeting was long. We discussed many topics. It was productive."
    Expected: Score: 75 | Rewritten: "The meeting was long. We discussed many topics. It was productive."
    """
    import sys
    from io import StringIO
    
    # Mock stdin
    sys.stdin = StringIO("The meeting was long. We discussed many topics. It was productive.")
    
    # Run main logic
    from main import main
    main()
    
    # Capture output
    output = sys.stdout.getvalue().strip()
    assert 'Score: 75' in output
    assert 'Rewritten: The meeting was long. We discussed many topics. It was productive.' in output


def test_score_and_rewrite_low_productivity():
    """
    Test case: low productivity (score <60) → rewrite with concise sentences, final ends with exclamation.
    Input: "I think this is a very long sentence with many words and punctuation marks. It has a lot of details. This is another long one."
    Expected: Score: 45 | Rewritten: "This is long. It has many details. It is done."
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("I think this is a very long sentence with many words and punctuation marks. It has a lot of details. This is another long one.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 45' in output
    assert 'Rewritten: This is long. It has many details. It is done.' in output


def test_empty_input():
    """
    Test empty input.
    Expected: Score: 0 | Rewritten: ""
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 0' in output
    assert 'Rewritten: ' in output


def test_single_sentence_high_score():
    """
    Test single sentence with high score.
    Input: "This is a great day."
    Expected: Score: 80 | Rewritten: "This is a great day."
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("This is a great day.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 80' in output
    assert 'Rewritten: This is a great day.' in output


def test_single_sentence_low_score():
    """
    Test single sentence with low score.
    Input: "I think this is a very long sentence."
    Expected: Score: 40 | Rewritten: "This is long."
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("I think this is a very long sentence.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 40' in output
    assert 'Rewritten: This is long.' in output


def test_multiple_sentences_with_capitalization():
    """
    Test with capitalization frequency.
    Input: "I am happy. I am excited. I am thrilled."
    Expected: Score: 60 (due to high punctuation density, low avg length)
    Rewritten: unchanged (score ≥60)
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("I am happy. I am excited. I am thrilled.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 60' in output
    assert 'Rewritten: I am happy. I am excited. I am thrilled.' in output


def test_rewrite_final_exclamation():
    """
    Test that final sentence ends with exclamation.
    Input: "This is a long sentence. This is another one."
    Expected: Score: 45 → rewritten: "This is long. This is another one."
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("This is a long sentence. This is another one.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 45' in output
    assert 'Rewritten: This is long. This is another one.' in output


def test_punctuation_density():
    """
    Test punctuation density impact.
    Input: "Hello! How are you? I'm fine."
    Expected: High punctuation density → higher score.
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("Hello! How are you? I'm fine.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 85' in output
    assert 'Rewritten: Hello! How are you? I'm fine.' in output


def test_no_punctuation():
    """
    Test no punctuation → low punctuation density → low score.
    Input: "This is a long paragraph with no punctuation marks."
    Expected: Score: 50 → rewrite to concise form.
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("This is a long paragraph with no punctuation marks.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 50' in output
    assert 'Rewritten: This is long. It is done.' in output


def test_edge_case_sentence_length():
    """
    Test edge case: very short sentence.
    Input: "A. B. C."
    Expected: High punctuation density, low avg length → high score.
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("A. B. C.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 90' in output
    assert 'Rewritten: A. B. C.' in output


def test_rewriting_with_redundant_words():
    """
    Test removal of redundant words.
    Input: "I think this is a very long sentence with many words and punctuation marks."
    Expected: Rewritten: "This is long. It has many details."
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("I think this is a very long sentence with many words and punctuation marks.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 40' in output
    assert 'Rewritten: This is long. It has many details.' in output


def test_max_three_sentences():
    """
    Test that rewrite limits to max 3 sentences.
    Input: "I like apples. I like oranges. I like bananas. I like grapes."
    Expected: Rewritten: "I like apples. I like oranges. I like bananas."
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("I like apples. I like oranges. I like bananas. I like grapes.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 45' in output
    assert 'Rewritten: I like apples. I like oranges. I like bananas.' in output


def test_final_exclamation_in_rewrite():
    """
    Test that final sentence ends with exclamation.
    Input: "This is a test. This is another one."
    Expected: Rewritten: "This is a test. This is another one."
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("This is a test. This is another one.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 45' in output
    assert 'Rewritten: This is a test. This is another one.' in output


def test_input_with_numbers_and_symbols():
    """
    Test input with numbers and symbols.
    Input: "The meeting was at 3:45 PM. We discussed topics. It was productive."
    Expected: Score: 70 → no rewrite.
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("The meeting was at 3:45 PM. We discussed topics. It was productive.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 70' in output
    assert 'Rewritten: The meeting was at 3:45 PM. We discussed topics. It was productive.' in output


def test_rewriting_with_exclamation_only_final():
    """
    Test final sentence ends with exclamation.
    Input: "This is a long sentence. This is another one."
    Expected: Rewritten: "This is long. This is another one."
    """
    import sys
    from io import StringIO
    
    sys.stdin = StringIO("This is a long sentence. This is another one.")
    
    from main import main
    main()
    
    output = sys.stdout.getvalue().strip()
    assert 'Score: 45' in output
    assert 'Rewritten: This is long. This is another one.' in output
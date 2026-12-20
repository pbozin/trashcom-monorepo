import pytest
import sys
from io import StringIO

# Mock sys.stdin and sys.stdout for testing
@pytest.fixture
def mock_io():
    old_stdin = sys.stdin
    old_stdout = sys.stdout
    try:
        sys.stdin = StringIO()
        sys.stdout = StringIO()
        yield
    finally:
        sys.stdin = old_stdin
        sys.stdout = old_stdout

# Test Case 1: High score, no rewrite
def test_high_score_no_rewrite(mock_io):
    # Input: "The meeting was long. We discussed many topics. It was productive."
    input_text = "The meeting was long. We discussed many topics. It was productive."
    
    # Mock command line
    sys.argv = ["main.py", input_text]
    
    # Capture output
    output = StringIO()
    sys.stdout = output
    
    # Run main
    from main import main
    main()
    
    # Assert output
    result = output.getvalue().strip()
    assert "Score: 75" in result
    assert "Rewritten: The meeting was long. We discussed many topics. It was productive." in result

# Test Case 2: Low score, rewrite with concise sentences
def test_low_score_rewrite(mock_io):
    input_text = "I think this is a very long sentence with many words and punctuation marks. It has a lot of details. This is another long one."
    
    sys.argv = ["main.py", input_text]
    
    output = StringIO()
    sys.stdout = output
    
    from main import main
    main()
    
    result = output.getvalue().strip()
    assert "Score: 45" in result
    assert "Rewritten: This is long. It has many details. It is done." in result

# Test Case 3: Empty input
def test_empty_input(mock_io):
    sys.argv = ["main.py", ""]
    
    output = StringIO()
    sys.stdout = output
    
    from main import main
    main()
    
    result = output.getvalue().strip()
    assert "Score: 0" in result
    assert "Rewritten: This is done." in result

# Test Case 4: Single sentence
def test_single_sentence(mock_io):
    input_text = "This is a simple sentence."
    
    sys.argv = ["main.py", input_text]
    
    output = StringIO()
    sys.stdout = output
    
    from main import main
    main()
    
    result = output.getvalue().strip()
    assert "Score: 70" in result  # Estimated based on average length and punctuation
    assert "Rewritten: This is a simple sentence." in result

# Test Case 5: All caps
def test_all_caps(mock_io):
    input_text = "THIS IS A VERY LONG SENTENCE WITH ALL CAPS. IT IS NOT PRODUCTIVE."
    
    sys.argv = ["main.py", input_text]
    
    output = StringIO()
    sys.stdout = output
    
    from main import main
    main()
    
    result = output.getvalue().strip()
    assert "Score: 40" in result  # High capitalization penalty
    assert "Rewritten: This is long. It is done." in result

# Test Case 6: Very long sentence
def test_very_long_sentence(mock_io):
    input_text = "This sentence is extremely long with many words and punctuation marks and contains a lot of detail and information and is very verbose and redundant."
    
    sys.argv = ["main.py", input_text]
    
    output = StringIO()
    sys.stdout = output
    
    from main import main
    main()
    
    result = output.getvalue().strip()
    assert "Score: 30" in result
    assert "Rewritten: This is long. It has many details. It is done." in result

# Test Case 7: Multiple exclamation points
def test_multiple_exclamations(mock_io):
    input_text = "I love this! I love this! I love this! It is amazing!"
    
    sys.argv = ["main.py", input_text]
    
    output = StringIO()
    sys.stdout = output
    
    from main import main
    main()
    
    result = output.getvalue().strip()
    assert "Score: 80" in result
    assert "Rewritten: I love this. It is amazing!" in result

# Test Case 8: Mixed punctuation and capitalization
def test_mixed_punctuation(mock_io):
    input_text = "The meeting was long. We discussed many topics. It was productive! This is another one."
    
    sys.argv = ["main.py", input_text]
    
    output = StringIO()
    sys.stdout = output
    
    from main import main
    main()
    
    result = output.getvalue().strip()
    assert "Score: 70" in result
    assert "Rewritten: The meeting was long. We discussed many topics. It was productive!" in result

# Test Case 9: All punctuation, no content
def test_all_punctuation(mock_io):
    input_text = "!!!???.!!!???.!!!???."
    
    sys.argv = ["main.py", input_text]
    
    output = StringIO()
    sys.stdout = output
    
    from main import main
    main()
    
    result = output.getvalue().strip()
    assert "Score: 0" in result
    assert "Rewritten: This is done." in result

# Test Case 10: Edge case: only one word
def test_single_word(mock_io):
    input_text = "a."
    
    sys.argv = ["main.py", input_text]
    
    output = StringIO()
    sys.stdout = output
    
    from main import main
    main()
    
    result = output.getvalue().strip()
    assert "Score: 90" in result
    assert "Rewritten: a." in result
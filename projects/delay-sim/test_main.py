import pytest
import sys
from io import StringIO

def test_main(input_args, expected_output):
    sys.argv = input_args
    captured_output = StringIO()
    sys.stdout = captured_output
    main()
    sys.stdout = sys.__stdout__
    output = captured_output.getvalue()
    assert output.strip() == expected_output.strip()

# Test cases
@pytest.mark.parametrize("input_args,expected_output", [
    ([''], "Error: Empty input. Please enter a non-empty string.\n"),
    (['  '], "Error: Empty input. Please enter a non-empty string.\n"),
    (['a'], "Input too short: 'a'\n"),
    (['ab'], "Input too short: 'ab'\n"),
    (['hello'], "Delay timeline for 'hello':\n- Phase 1: Input received (0.0s)\n- Phase 2: Processing begins (0.1s)\n- Phase 3: Delay simulation complete (1.0s)\n- Final output: 'hello' after 1.1s of delay.\n"),
    (['  hello  '], "Delay timeline for '  hello  ':\n- Phase 1: Input received (0.0s)\n- Phase 2: Processing begins (0.1s)\n- Phase 3: Delay simulation complete (1.0s)\n- Final output: '  hello  ' after 1.1s of delay.\n"),
])
def test_main(input_args, expected_output):
    sys.argv = input_args
    captured_output = StringIO()
    sys.stdout = captured_output
    main()
    sys.stdout = sys.__stdout__
    output = captured_output.getvalue()
    assert output.strip() == expected_output.strip()

# Test no input
@pytest.mark.parametrize("input_args,expected_output", [
    ([], "Please provide a string input.\n")
])
def test_main_no_input(input_args, expected_output):
    sys.argv = input_args
    captured_output = StringIO()
    sys.stdout = captured_output
    main()
    sys.stdout = sys.__stdout__
    output = captured_output.getvalue()
    assert output.strip() == expected_output.strip()

# Test malformed input
@pytest.mark.parametrize("input_args,expected_output", [
    (['12345'], "Delay timeline for '12345':\n- Phase 1: Input received (0.0s)\n- Phase 2: Processing begins (0.1s)\n- Phase 3: Delay simulation complete (1.0s)\n- Final output: '12345' after 1.1s of delay.\n")
])
def test_main_malformed(input_args, expected_output):
    sys.argv = input_args
    captured_output = StringIO()
    sys.stdout = captured_output
    main()
    sys.stdout = sys.__stdout__
    output = captured_output.getvalue()
    assert output.strip() == expected_output.strip()
import pytest
from main import generate_delays

test_cases = [
    ("", ["Minor rework: Clean up code formatting.", "Medium rework: Refactor core logic with unit tests.", "Full project freeze: All development halted."]),
    ("a typo", ["Minor rework: Clean up code formatting.", "Medium rework: Refactor core logic with unit tests.", "Full project freeze: All development halted."]),
    ("code comment", ["Minor rework: Clean up code formatting.", "Medium rework: Refactor core logic with unit tests.", "Full project freeze: All development halted."]),
]

@pytest.mark.parametrize("input_text,expected", test_cases)
def test_generate_delays(input_text, expected):
    result = generate_delays(input_text)
    assert result == expected
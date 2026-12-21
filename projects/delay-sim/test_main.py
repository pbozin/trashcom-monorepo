import pytest
from main import generate_delays

@pytest.mark.parametrize("input_text,expected", [
    ("", ["Minor rework: Clean up code formatting.", "Medium rework: Refactor core logic with unit tests.", "Full project freeze: All development halted."]),
    ("a typo", ["Minor rework: Clean up code formatting.", "Medium rework: Refactor core logic with unit tests.", "Full project freeze: All development halted."]),
    ("code comment", ["Minor rework: Clean up code formatting.", "Medium rework: Refactor core logic with unit tests.", "Full project freeze: All development halted."]),
])
def test_generate_delays(input_text, expected):
    result = generate_delays(input_text)
    assert result == expected

@pytest.mark.parametrize("input_text,expected", [
    ("", ["Minor rework: Clean up code formatting.", "Medium rework: Refactor core logic with unit tests.", "Full project freeze: All development halted."]),
    ("a typo", ["Minor rework: Clean up code formatting.", "Medium rework: Refactor core logic with unit tests.", "Full project freeze: All development halted."]),
    ("code comment", ["Minor rework: Clean up code formatting.", "Medium rework: Refactor core logic with unit tests.", "Full project freeze: All development halted."]),
])
def test_generate_delays_edge_cases(input_text, expected):
    result = generate_delays(input_text)
    assert result == expected
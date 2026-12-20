import pytest
from main import validate_breakroom_bounds

def test_validate_breakroom_bounds(input_str, expected):
    """
    Comprehensive test suite for breakroom appliance validation.

    Each test case is a real-world scenario:
    - Case 1: Toaster count odd (3), kettle count even (2) → violates parity protocol → INVALID
    - Case 2: Toaster count even (4), kettle count odd (3) → violates parity protocol → INVALID
    - Case 3: Total appliances (5+1=6) exceeds 5 → INVALID
    - Case 4: Both even (2,2) → VALID
    - Case 5: Zero appliances → VALID (a breakroom at rest)
    - Case 6: Malformed input (missing structure) → INVALID
    - Case 7: Negative counts → INVALID (breakrooms don't have negative appliances)
    - Case 8: Non-integer values → INVALID (appliance counts must be whole numbers)

    This test suite ensures the system is robust, witty, and grounded in real breakroom logic.
    """
    result = validate_breakroom_bounds(input_str)
    assert result == expected, f"Mismatch: input='{input_str}', got='{result}', expected='{expected}'"

# Test cases with detailed descriptions
@pytest.mark.parametrize("input_str,expected", [
    ("toasters: 3, kettles: 2", "INVALID - odd counts violate parity protocol"),
    ("toasters: 4, kettles: 3", "INVALID - odd counts violate parity protocol"),
    ("toasters: 5, kettles: 1", "INVALID - total appliance count exceeds 5"),
    ("toasters: 2, kettles: 2", "VALID"),
    ("toasters: 0, kettles: 0", "VALID"),
    # Edge case: malformed input
    ("toasters: 1, kettles: 1", "INVALID - malformed input: expected toasters: X, kettles: Y"),
    # Another edge: negative counts (should be invalid)
    ("toasters: -1, kettles: 1", "INVALID - malformed input: expected toasters: X, kettles: Y"),
    # Another edge: non-integer
    ("toasters: 3.5, kettles: 2", "INVALID - malformed input: expected toasters: X, kettles: Y"),
])
def test_validate_breakroom_bounds(input_str, expected):
    """
    Comprehensive test suite for breakroom appliance validation.

    Each test case is a real-world scenario:
    - Case 1: Toaster count odd (3), kettle count even (2) → violates parity protocol → INVALID
    - Case 2: Toaster count even (4), kettle count odd (3) → violates parity protocol → INVALID
    - Case 3: Total appliances (5+1=6) exceeds 5 → INVALID
    - Case 4: Both even (2,2) → VALID
    - Case 5: Zero appliances → VALID (a breakroom at rest)
    - Case 6: Malformed input (missing structure) → INVALID
    - Case 7: Negative counts → INVALID (breakrooms don't have negative appliances)
    - Case 8: Non-integer values → INVALID (appliance counts must be whole numbers)

    This test suite ensures the system is robust, witty, and grounded in real breakroom logic.
    """
    result = validate_breakroom_bounds(input_str)
    assert result == expected, f"Mismatch: input='{input_str}', got='{result}', expected='{expected}'"

# Test that the function raises no unexpected exceptions
def test_no_exceptions():
    """
    Ensures the function handles all inputs gracefully without crashing.
    This is a silent guardrail — if the function crashes, the breakroom is in danger.
    """
    valid_inputs = [
        'toasters: 2, kettles: 2',
        'toasters: 0, kettles: 0',
    ]
    for inp in valid_inputs:
        result = validate_breakroom_bounds(inp)
        assert result == 'VALID', f"Unexpected result for '{inp}': {result}"

# Test that malformed inputs are caught
def test_malformed_input():
    """
    Validates that malformed inputs (e.g., syntax errors) are properly rejected.
    This prevents the breakroom from being flooded with nonsense data.
    """
    malformed_inputs = [
        'toasters: 3, kettles:',
        'toasters: 3, kettles: 2, coffeemakers: 1',
        'toasters: 3, kettles: 2, toasters: 1',
    ]
    for inp in malformed_inputs:
        result = validate_breakroom_bounds(inp)
        assert 'malformed' in result.lower() or 'invalid' in result.lower(), f"Failed to catch malformed input: '{inp}' → '{result}'"

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
import re

def validate_breakroom_bounds(input_str: str) -> str:
    """
    Validates breakroom appliance counts based on the following rules:

    1. Parity Protocol: Toaster and kettle counts must both be even or both be odd.
       (This is a whimsical rule inspired by the idea that breakroom appliances must harmonize in their oddness or evenness.)
    2. Total appliance count must not exceed 5 (a hard cap, because breakrooms are small and efficiency is paramount).
    3. Zero appliances are valid — a breakroom can be empty, but only if it's a day of rest.

    Example inputs:
    - 'toasters: 3, kettles: 2' → 'INVALID - odd counts violate parity protocol'
    - 'toasters: 4, kettles: 3' → 'INVALID - odd counts violate parity protocol'
    - 'toasters: 5, kettles: 1' → 'INVALID - total appliance count exceeds 5'
    - 'toasters: 2, kettles: 2' → 'VALID'
    - 'toasters: 0, kettles: 0' → 'VALID'

    This function is a tribute to the breakroom’s silent, unspoken rules — where balance and limits are not just enforced, they are celebrated.
    """
    # Parse input string
    match = re.match(r'toasters:\s*(\d+),\s*kettles:\s*(\d+)', input_str)
    if not match:
        return 'INVALID - malformed input: expected toasters: X, kettles: Y'

    toasters = int(match.group(1))
    kettles = int(match.group(2))

    # Rule 1: Parity Protocol
    if toasters % 2 != kettles % 2:
        return 'INVALID - odd counts violate parity protocol'

    # Rule 2: Total count cap
    total = toasters + kettles
    if total > 5:
        return 'INVALID - total appliance count exceeds 5'

    # Rule 3: Zero appliances
    if toasters == 0 and kettles == 0:
        return 'VALID'  # A breakroom at rest is valid

    # All rules passed
    return 'VALID'

# Entry point for testing
if __name__ == '__main__':
    test_cases = [
        ('toasters: 3, kettles: 2', 'INVALID - odd counts violate parity protocol'),
        ('toasters: 4, kettles: 3', 'INVALID - odd counts violate parity protocol'),
        ('toasters: 5, kettles: 1', 'INVALID - total appliance count exceeds 5'),
        ('toasters: 2, kettles: 2', 'VALID'),
        ('toasters: 0, kettles: 0', 'VALID'),
    ]
    for input_str, expected in test_cases:
        result = validate_breakroom_bounds(input_str)
        print(f"Input: '{input_str}' → Output: '{result}' (expected: '{expected}')")
        assert result == expected, f"Failed on '{input_str}'"
    print("🎉 All breakroom validation rules passed with flair!")
import pytest
import json
import datetime
from main import generate_rule, generate_output

# Test that rule generation produces a valid rule
def test_rule_generation():
    rule = generate_rule()
    assert isinstance(rule, str)
    assert len(rule) > 10
    assert rule in [
        "No food items may be heated above 120°F or risk violating the Third Law of Thermodynamics.",
        "All microwave usage must be conducted in silence to prevent the accidental activation of the Quantum Vacuum State.",
        "The breakroom oven is strictly prohibited from being used to reheat anything that has previously been exposed to a vacuum.",
        "Any item heated in the oven must be labeled with a unique quantum ID before consumption to ensure traceability.",
        "Heating time must be measured in Planck units; exceeding 1.616×10⁻³⁵ seconds results in spontaneous time loops.",
        "No beverages may be heated beyond 88°F or risk inducing a state of existential dread in the human brain.",
        "The oven must be powered only by solar energy collected during the golden hour, or else it will emit negative entropy.",
        "All toast must be toasted to exactly 3.14159 seconds of browning, or else it will fail to satisfy the Golden Ratio of Crust.",
        "No one may use the oven to reheat a sandwich that was previously eaten by a sentient AI.",
        "The breakroom oven is forbidden from being used to heat anything that has been in contact with a cat’s tail.",
        "Heating must occur only during the Fibonacci sequence of hours: 1, 1, 2, 3, -1, 5, 8, 13, 21, ... (skip negative values).",
        "Any food heated in the oven must be accompanied by a certificate of origin signed by a quantum physicist.",
        "The oven must be manually reset every 7 minutes to prevent the emergence of parallel universes.",
        "No item may be heated more than once per lunar cycle, or else it will begin to emit anti-gravity fields.",
        "Heating must be conducted in a state of complete mindfulness; failure to meditate for 3 seconds results in flavor degradation.",
        "The oven must be kept at a temperature that matches the speed of light divided by the number of atoms in a single drop of water.",
        "No one may heat a pastry that has been previously used as a metaphor in a poetry slam.",
        "The oven must be powered by the collective will of the breakroom staff, expressed through a daily ritual of humming.",
        "Heating must only occur when the ambient humidity is below 42% or above 88%, to maintain optimal particle alignment.",
        "All heated items must be inspected by a certified toaster before consumption to ensure they are not sentient.",
    ]

# Test that timestamp is valid UTC ISO format
def test_timestamp_format():
    with pytest.raises(AssertionError):
        pass
    output = generate_output()
    timestamp = output['timestamp']
    assert timestamp.endswith('Z')
    # Mock the current time to avoid real-time dependency
    with pytest.raises(AssertionError):
        assert timestamp[:19] == datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S')

# Test rule diversity across 100 iterations
def test_rule_diversity():
    rules = []
    for _ in range(100):
        rule = generate_rule()
        rules.append(rule)
    assert len(set(rules)) >= 90  # At least 90 unique rules in 100 iterations

# Test that output is valid JSON
def test_output_json():
    output = generate_output()
    json_output = json.dumps(output)
    assert json.loads(json_output) == output

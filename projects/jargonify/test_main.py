import pytest
from main import jargonify

@pytest.mark.parametrize("input_sentence,expected_output", [
    ("this time system", "this immutable, horizontally scalable, distributed component real-time, asynchronous, event-driven processing window end-to-end, resilient, fault-tolerant, microservices-based system"),
    ("this is a test", "this immutable, horizontally scalable, distributed component real-time, asynchronous, event-driven processing window distributed, fault-tolerant, high-availability component"),
    ("the system runs well", "the end-to-end, resilient, fault-tolerant, microservices-based system runs well"),
    ("time is critical", "real-time, asynchronous, event-driven processing window is critical"),
    ("this system works", "this immutable, horizontally scalable, distributed component end-to-end, resilient, fault-tolerant, microservices-based system works")
])
def test_jargonify(input_sentence, expected_output):
    result = jargonify(input_sentence)
    assert result == expected_output

@pytest.mark.parametrize("input_sentence", [
    "this time system",
    "the system is stable",
    "time is now"
])
def test_jargonify_preserves_mappings(input_sentence):
    result = jargonify(input_sentence)
    # Ensure that known words are replaced with their defined jargon
    if 'this' in input_sentence:
        assert 'immutable, horizontally scalable, distributed component' in result
    if 'time' in input_sentence:
        assert 'real-time, asynchronous, event-driven processing window' in result
    if 'system' in input_sentence:
        assert 'end-to-end, resilient, fault-tolerant, microservices-based system' in result
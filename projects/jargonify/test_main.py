import pytest
from main import jargonify

@pytest.mark.parametrize("input_sentence,expected_output", [
    ("this time system", "this immutable, stateless, horizontally scalable component real-time, asynchronous, event-driven processing window asynchronous processing distributed system end-to-end, distributed, fault-tolerant, microservices-based system"),
    ("this is a test", "this immutable, stateless, horizontally scalable component asynchronous processing scalable architecture"),
    ("time system", "real-time, asynchronous, event-driven processing window asynchronous processing distributed system end-to-end, distributed, fault-tolerant, microservices-based system"),
    ("a simple system", "asynchronous processing distributed system end-to-end, distributed, fault-tolerant, microservices-based system"),
    ("this time", "this immutable, stateless, horizontally scalable component real-time, asynchronous, event-driven processing window")
])
def test_jargonify(input_sentence, expected_output):
    result = jargonify(input_sentence)
    assert result == expected_output

@pytest.mark.parametrize("input_sentence", [
    "this time system",
    "a simple system",
    "this is a test"
])
def test_jargonify_preserves_mappings(input_sentence):
    result = jargonify(input_sentence)
    # Ensure that known words are replaced with their defined jargon
    if 'this' in input_sentence:
        assert 'this immutable, stateless, horizontally scalable component' in result
    if 'time' in input_sentence:
        assert 'real-time, asynchronous, event-driven processing window' in result
    if 'system' in input_sentence:
        assert 'asynchronous processing distributed system end-to-end, distributed, fault-tolerant, microservices-based system' in result
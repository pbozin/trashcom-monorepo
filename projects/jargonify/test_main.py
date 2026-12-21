import pytest

def test_jargonify_known_words():
    assert jargonify('this time system') == 'this immutable, horizontally scalable, distributed component real-time, asynchronous, event-driven processing window end-to-end, fault-tolerant, microservices-based ecosystem'

@pytest.mark.parametrize("input_sentence,expected_output", [
    ('this time system', 'this immutable, horizontally scalable, distributed component real-time, asynchronous, event-driven processing window end-to-end, fault-tolerant, microservices-based ecosystem'),
    ('a simple task', 'asynchronous, event-driven workflow'),
    ('the system runs', 'end-to-end, fault-tolerant, microservices-based ecosystem'),
    ('time is critical', 'real-time, asynchronous, event-driven processing window is critical'),
    ('this is a test', 'this immutable, horizontally scalable, distributed component is a test')
])
def test_jargonify_varied_inputs(input_sentence, expected_output):
    assert jargonify(input_sentence) == expected_output

@pytest.mark.parametrize("input_sentence", [
    'this time system',
    'a simple task',
    'the system runs'
])
def test_jargonify_preserves_structure(input_sentence):
    result = jargonify(input_sentence)
    assert result != input_sentence
    # Ensure no unexpected word replacements
    assert all(word in result for word in input_sentence.split())

# Debug trace test
@pytest.mark.parametrize("input_sentence", ['this time system'])
def test_jargonify_debug_trace(input_sentence):
    print(f'Processing: {input_sentence}')
    result = jargonify(input_sentence)
    print(f'Output: {result}')
    assert result == 'this immutable, horizontally scalable, distributed component real-time, asynchronous, event-driven processing window end-to-end, fault-tolerant, microservices-based ecosystem'
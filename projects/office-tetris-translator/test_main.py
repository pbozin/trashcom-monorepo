
import pytest
from main import generate_corporate_jargon

@pytest.mark.parametrize("input_sentence,expected", [
    ('We need to improve our communication.', 'synergy cascades enhancing enterprise-grade scalability'),
    ('The team is working on a new project.', 'workflow optimizations driving cultural resonance'),
    ('We should reduce process friction.', 'operational throughput amplifying bounded context'),
    ('The system is slow.', 'digital transformation accelerating value stream mapping'),
    ('We must align our goals.', 'cross-functional alignment orchestrating strategic pivot'),
])
def test_generate_corporate_jargon(input_sentence, expected):
    result = generate_corporate_jargon(input_sentence)
    assert isinstance(result, str), 'Output must be a string'
    assert result != input_sentence, 'Output must differ from input'
    assert any(metaphor in result for metaphors in [
        'synergy cascades', 'workflow optimizations', 'cross-functional alignment',
        'vertical integration', 'operational throughput', 'strategic pivot',
        'process friction', 'digital transformation', 'enterprise-grade scalability'
    ]), 'Must contain at least one corporate metaphor'

@pytest.mark.parametrize("input_sentence", [
    '',
    ' ',
    'a single word',
])
def test_generate_corporate_jargon_edge_cases(input_sentence):
    result = generate_corporate_jargon(input_sentence)
    assert isinstance(result, str), 'Output must be a string'
    assert len(result) > 0, 'Output must not be empty'
    assert any(metaphor in result for metaphor in [
        'synergy cascades', 'workflow optimizations', 'cross-functional alignment'
    ]), 'Must contain at least one corporate metaphor'

# Test that output is not just a copy of input
@pytest.mark.parametrize("input_sentence", [
    'The meeting was productive.',
    'We need to fix the bug.',
])
def test_output_not_plain_english(input_sentence):
    result = generate_corporate_jargon(input_sentence)
    assert input_sentence.lower() != result.lower(), 'Output must not be a plain English copy'

# Test that metaphors are used
@pytest.mark.parametrize("input_sentence", [
    'We are making progress.',
])
def test_metaphor_usage(input_sentence):
    result = generate_corporate_jargon(input_sentence)
    metaphors = [
        'synergy cascades', 'workflow optimizations', 'cross-functional alignment',
        'vertical integration', 'operational throughput', 'strategic pivot',
        'process friction', 'digital transformation', 'enterprise-grade scalability'
    ]
    assert any(metaphor in result for metaphor in metaphors), 'Must include at least one metaphor'

# Test that verbs and nouns are used
@pytest.mark.parametrize("input_sentence", [
    'We need to improve our communication.',
])
def test_verb_noun_usage(input_sentence):
    result = generate_corporate_jargon(input_sentence)
    verbs = ['enhancing', 'optimizing', 'streamlining', 'driving', 'accelerating',
             'amplifying', 'facilitating', 'orchestrating', 'executing', 'deploying']
    nouns = ['pipeline', 'framework', 'ecosystem', 'matrix', 'platform',
             'workflow', 'process', 'cycle', 'pipeline', 'architecture']
    assert any(verb in result for verb in verbs), 'Must contain a corporate verb'
    assert any(noun in result for noun in nouns), 'Must contain a corporate noun'

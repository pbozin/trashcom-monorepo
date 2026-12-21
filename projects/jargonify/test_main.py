import pytest


def test_jargonify():
    assert jargonify('the service is down') == 'the aforementioned service instance is currently exhibiting an emergent, critical, non-recoverable systemic failure event'
    assert jargonify('we have a problem') == 'our engineering team have observed an emergent, critical, non-recoverable critical incident vector'
    assert jargonify('it must be fixed') == 'this unanticipated state must be immediately escalated'
    assert jargonify('urgent error in data pipeline') == 'immediate priority fatal exception cascade due to a cascading failure in data integrity'

@pytest.mark.parametrize("input_sentence,expected_output", [
    ('the service is down', 'the aforementioned service instance is currently exhibiting an emergent, critical, non-recoverable systemic failure event'),
    ('we have a problem', 'our engineering team have observed an emergent, critical, non-recoverable critical incident vector'),
    ('it must be fixed', 'this unanticipated state must be immediately escalated'),
    ('urgent error in data pipeline', 'immediate priority fatal exception cascade due to a cascading failure in data integrity'),
])
def test_jargonify_parametrized(input_sentence, expected_output):
    assert jargonify(input_sentence) == expected_output
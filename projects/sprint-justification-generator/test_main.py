import pytest
from main import generate_justification

BUZZWORDS = [
    'synergy',
    'disruptive innovation',
    'cross-functional alignment',
    'vertical integration',
    'synergistic convergence',
    'operational excellence',
    'strategic pivot',
    'market disruption',
    'value chain optimization',
    'agile transformation',
    'data-driven decisioning',
    'boundaryless collaboration',
    'innovation velocity',
    'scalable ecosystems',
    'cognitive workflow reengineering'
]

@pytest.mark.parametrize("buzzword", BUZZWORDS)
def test_buzzword_inclusion(buzzword):
    result = generate_justification()
    assert buzzword.lower() in result.lower(), f"Missing buzzword: {buzzword}"

@pytest.mark.parametrize("buzzword1, buzzword2, buzzword3", [
    ("synergy", "disruptive innovation", "cross-functional alignment"),
    ("vertical integration", "operational excellence", "strategic pivot"),
    ("data-driven decisioning", "boundaryless collaboration", "innovation velocity"),
    ("scalable ecosystems", "cognitive workflow reengineering", "market disruption")
])
def test_three_buzzwords(buzzword1, buzzword2, buzzword3):
    result = generate_justification()
    assert buzzword1.lower() in result.lower()
    assert buzzword2.lower() in result.lower()
    assert buzzword3.lower() in result.lower()

@pytest.mark.parametrize("buzzword", BUZZWORDS)
def test_random_selection(buzzword):
    result = generate_justification()
    # Extract all buzzwords from the result and check if at least three are present
    words = [w.lower() for w in result.lower().split() if w.lower() in BUZZWORDS]
    assert len(words) >= 3, f"Only {len(words)} buzzwords found in result"

if __name__ == "__main__":
    pytest.main([__file__])
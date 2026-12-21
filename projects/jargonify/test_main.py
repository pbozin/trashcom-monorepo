import pytest
from main import jargonify

@pytest.mark.parametrize("input_sentence,expected", [
    ("we can improve performance with better data processing", 
     "we at the enterprise level can be achieved through the performance optimization within the scalable architecture of data fabric"),
    ("the system is scalable", "the aforementioned system is orchestrated via the systemic infrastructure"),
    ("a user interface is needed", "an immutable instance of a user interface is orchestrated via the end-user experience"),
    ("time is critical", "temporal dimension is a non-blocking, asynchronous component"),
    ("this feature works", "this end-to-end pipeline is a non-blocking, asynchronous component"),
])
def test_jargonify(input_sentence, expected):
    result = jargonify(input_sentence)
    assert result == expected

@pytest.mark.parametrize("input_sentence", [
    "the system is stable",
    "we need to process data",
    "time is not a factor",
])
def test_jargonify_edge_cases(input_sentence):
    result = jargonify(input_sentence)
    assert isinstance(result, str)
    assert any(word in result for word in ["scalable", "non-blocking", "end-to-end", "orchestrated", "fabric"])
    assert result != input_sentence
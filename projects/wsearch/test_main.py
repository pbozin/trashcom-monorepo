import pytest
from main import search

@pytest.mark.parametrize("query,expected", [
    ("python", ["https://example.com/search?q=python", "https://example.com/articles/python-programming", "https://example.com/blog/python-tutorial"]),
    ("machine learning", ["https://example.com/search?q=machine+learning", "https://example.com/articles/machine-learning-intro"]),
    ("api", ["https://example.com/search?q=api", "https://example.com/docs/api-reference"]),
    ("", []),
    ("  ", []),
    ("unknown", []),
])
def test_search(query, expected):
    result = search(query)
    assert result == expected

@pytest.mark.parametrize("query,expected", [
    ("python", ["https://example.com/search?q=python", "https://example.com/articles/python-programming", "https://example.com/blog/python-tutorial"]),
    ("machine learning", ["https://example.com/search?q=machine+learning", "https://example.com/articles/machine-learning-intro"]),
    ("api", ["https://example.com/search?q=api", "https://example.com/docs/api-reference"]),
])
def test_search_non_empty(query):
    result = search(query)
    assert len(result) > 0 or query == "" or query == "  "

# Edge case: empty query
@pytest.mark.parametrize("query,expected", [
    ("", []),
    ("  ", []),
])
def test_empty_query(query, expected):
    result = search(query)
    assert result == expected
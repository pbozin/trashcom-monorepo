def search(query: str) -> list[str]:
    """
    Search for web results based on a query.
    Returns a list of URLs that are relevant to the query.
    """
    # Normalize query by stripping whitespace and converting to lowercase
    normalized_query = query.strip().lower()

    # Only return results if query is non-empty
    if not normalized_query:
        return []

    # Simple keyword matching: return a list of mock URLs that contain the query
    # This is a placeholder for actual web search logic
    mock_results = [
        'https://example.com/search?q=python',
        'https://example.com/articles/python-programming',
        'https://example.com/blog/python-tutorial',
        'https://example.com/search?q=machine+learning',
        'https://example.com/articles/machine-learning-intro',
        'https://example.com/search?q=api',
        'https://example.com/docs/api-reference',
    ]

    return [url for url in mock_results if normalized_query in url.lower()]
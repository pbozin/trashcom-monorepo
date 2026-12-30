def analyze_sarcasm(title: str, description: str) -> str:
    """
    Analyze Jira issue title and description for sarcasm patterns.
    Returns a severity tier with a theatrical tone.
    """
    # Simple sarcasm indicators
    sarcasm_keywords = [
        'actually', 'in fact', 'really', 'seems like', 'turns out',
        'it turns out', 'i just realized', 'i must have misread',
        'no way', 'impossible', 'absolutely', 'definitely'
    ]

    title_lower = title.lower()
    description_lower = description.lower()

    # Check for sarcasm keywords
    title_has_sarcasm = any(kw in title_lower for kw in sarcasm_keywords)
    desc_has_sarcasm = any(kw in description_lower for kw in sarcasm_keywords)

    # Check for irony or contradiction
    irony_patterns = [
        'this is not a problem', 'it works perfectly', 'it should be fine',
        'no issues at all', 'everything is okay'
    ]

    irony_in_title = any(p in title_lower for p in irony_patterns)
    irony_in_desc = any(p in description_lower for p in irony_patterns)

    # Determine severity based on pattern
    if title_has_sarcasm and desc_has_sarcasm:
        return 'deeply absurd'
    elif irony_in_title or irony_in_desc:
        return 'mildly concerning'
    else:
        return 'no sarcasm detected'


# Entry point for CLI (optional)
if __name__ == '__main__':
    # Example usage
    print(analyze_sarcasm('actually', 'it works perfectly'))
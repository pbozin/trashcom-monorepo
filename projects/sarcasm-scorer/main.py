def compute_sarcasm_index(text: str) -> float:
    """
    Compute a sarcasm index between 0 and 100 based on linguistic patterns.
    """
    if not text or not text.strip():
        return 0.0

    # Count occurrences of sarcastic markers
    sarcastic_words = ['lol', 'haha', 'wtf', 'impossible', 'actually', 'seriously', 'you know', 'right', 'dude', 'man']
    sarcastic_punctuation = ['!', '?', '...']

    score = 0.0
    text_lower = text.lower()
    
    # Add points for sarcastic words
    for word in sarcastic_words:
        score += text_lower.count(word)
    
    # Add points for punctuation (more expressive tone)
    for punct in sarcastic_punctuation:
        score += text_lower.count(punct)
    
    # Normalize score to 0-100
    max_possible = 100.0
    # Cap at 100
    return min(score * (max_possible / 10), max_possible)


def rewrite_with_reduced_sarcasm(text: str) -> str:
    """
    Rewrite text with reduced sarcasm by removing or softening sarcastic elements.
    """
    if not text or not text.strip():
        return text

    text_lower = text.lower()
    
    # Replace common sarcastic phrases with neutral ones
    replacements = {
        'lol': 'okay',
        'haha': 'well',
        'wtf': 'that sounds odd',
        'impossible': 'it might be difficult',
        'actually': 'in fact',
        'seriously': 'indeed',
        'you know': 'I mean',
        'right': 'yes',
        'dude': 'friend',
        'man': 'person'
    }
    
    result = text
    for old, new in replacements.items():
        result = result.replace(old, new)
    
    # Remove excessive punctuation
    result = result.replace('!!!', '...')
    result = result.replace('??', '?')
    result = result.replace('...', '...')
    
    # Ensure no trailing or excessive punctuation
    result = result.rstrip('!?')
    
    return result
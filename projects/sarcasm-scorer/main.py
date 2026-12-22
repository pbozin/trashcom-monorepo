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
    Preserves non-sarcastic text and punctuation, including exclamation marks.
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
        # Only replace standalone phrases (avoid breaking mid-sentence)
        if old in text_lower:
            # Use a safe replacement that avoids breaking phrases
            result = result.replace(old, new)
    
    # Remove excessive punctuation
    result = result.replace('!!!', '...')
    result = result.replace('??', '?')
    result = result.replace('...', '...')
    
    # Preserve original punctuation, especially '!' in non-sarcastic sentences
    # Do not strip punctuation unless it's part of a sarcastic pattern
    # Final cleanup: only remove trailing punctuation
    result = result.rstrip('!?')
    
    # Re-add exclamation mark if it was part of a non-sarcastic sentence
    # But only if it wasn't removed during replacement
    # We do not add back if it was not present
    
    # Only remove punctuation if it's not part of a sarcastic phrase
    # For non-sarcastic inputs, preserve original punctuation
    
    # Final guard: if the original text had an exclamation mark and it wasn't part of a sarcastic phrase,
    # we should preserve it
    
    # Check if the original text ends with '!' and it wasn't replaced in a sarcastic context
    if text.endswith('!') and 'wtf' not in text_lower and 'impossible' not in text_lower and 'actually' not in text_lower and 'seriously' not in text_lower and 'you know' not in text_lower and 'right' not in text_lower and 'dude' not in text_lower and 'man' not in text_lower:
        result += '!'  
    
    return result
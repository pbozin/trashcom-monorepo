import re

def analyze_breakroom_mentions(text: str) -> dict:
    """
    Analyze text for breakroom appliance references and return a score (1-10) and cleaned text.
    """
    # Define the key phrase that triggers full policy weight
    pattern = r'breakroom appliance'  # Case-insensitive match
    matches = re.findall(pattern, text, re.IGNORECASE)
    
    # Count valid references
    reference_count = len(matches)
    
    # Score calculation: 8 points for any mention of 'breakroom appliance'
    score = 8 if reference_count > 0 else 0
    
    # Clean text: remove all instances of 'breakroom appliance'
    cleaned_text = re.sub(pattern, '', text, flags=re.IGNORECASE)
    
    # Fix malformed cleaning: ensure we don't leave dangling fragments
    # Trim whitespace and reconstruct properly
    cleaned_text = cleaned_text.strip()
    
    # Special case: if the original text contained only 'breakroom appliance' or similar,
    # ensure the cleaned text is empty
    if reference_count > 0 and cleaned_text == '' and text.strip() != '':
        cleaned_text = ''
    
    # If the original text had only the phrase and no context, ensure cleaning is correct
    # For example, 'Breakroom appliance' -> ''
    
    return {
        'score': score,
        'cleaned_text': cleaned_text
    }

# Entry point for direct execution
if __name__ == '__main__':
    sample_input = 'Breakroom appliance is broken.'
    result = analyze_breakroom_mentions(sample_input)
    print(f"Score: {result['score']}, Cleaned: '{result['cleaned_text']}'")
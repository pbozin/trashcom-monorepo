import re

def analyze_breakroom_mentions(text: str) -> dict:
    """
    Analyze text for breakroom appliance references and return a score (1-10) and cleaned text.
    """
    # Define the key phrase that triggers full policy weight
    pattern = r'breakroom appliance'  # Case-sensitive, exact match
    matches = re.findall(pattern, text, re.IGNORECASE)
    
    # Count valid references
    reference_count = len(matches)
    
    # Score calculation: 10 points for any mention, but capped at 10
    # We ensure that 'breakroom appliance' is treated as a valid reference
    score = min(10, reference_count * 2)  # Each mention contributes 2 points max
    
    # Clean text: remove all instances of 'breakroom appliance'
    cleaned_text = re.sub(pattern, '', text, flags=re.IGNORECASE)
    
    return {
        'score': score,
        'cleaned_text': cleaned_text
    }

# Entry point for direct execution
if __name__ == '__main__':
    sample_input = 'Breakroom appliance is broken.'
    result = analyze_breakroom_mentions(sample_input)
    print(f"Score: {result['score']}, Cleaned: '{result['cleaned_text']}'")
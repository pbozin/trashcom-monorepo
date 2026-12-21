import re

def analyze_breakroom_text(text: str) -> dict:
    """
    Analyze text for breakroom appliance references and return a score (1-10) and cleaned text.
    """
    # Define the key phrase that triggers a full policy reference
    pattern = r'breakroom appliance'  # Case-sensitive, exact match
    
    # Count occurrences of the phrase
    matches = re.findall(pattern, text, re.IGNORECASE)
    
    # Score logic: each mention of 'breakroom appliance' contributes 1 point
    # Maximum score is 10, but we cap it at 10
    score = min(10, len(matches) * 1)
    
    # Clean text: remove all instances of 'breakroom appliance'
    cleaned_text = re.sub(pattern, '', text, flags=re.IGNORECASE)
    
    return {
        'score': score,
        'cleaned_text': cleaned_text
    }

if __name__ == '__main__':
    # Example usage
    sample_text = 'Breakroom appliance is broken. The breakroom appliance needs repair.'
    result = analyze_breakroom_text(sample_text)
    print(result)
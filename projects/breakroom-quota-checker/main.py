import re

def analyze_breakroom_text(text: str) -> dict:
    """
    Analyze text for breakroom appliance references and assign a score from 1 to 10.
    """
    # Define appliance patterns (case-insensitive)
    patterns = [
        r'coffee\s+maker',
        r'coffee\s+machine',
        r'microwave',
        r'kettle',
        r'fridge',
        r'oven',
        r'breakroom\s+appliance',
    ]
    
    # Count total matches
    total_matches = 0
    for pattern in patterns:
        total_matches += len(re.findall(pattern, text, re.IGNORECASE))
    
    # Score based on total matches (1 to 10)
    # Policy: max 3 references allowed; score decreases with excess
    if total_matches == 0:
        score = 10
    elif total_matches <= 3:
        score = 10 - (total_matches - 0) * 1
    else:
        score = 10 - (total_matches - 3) * 2
    
    # Clean text: remove or reduce appliance mentions
    cleaned_text = text
    for pattern in patterns:
        cleaned_text = re.sub(pattern, '', cleaned_text, flags=re.IGNORECASE)
    
    return {
        'score': score,
        'cleaned_text': cleaned_text
    }

if __name__ == '__main__':
    sample_text = "I need coffee maker and microwave for my breakroom. Also, the fridge is full."
    result = analyze_breakroom_text(sample_text)
    print(result)
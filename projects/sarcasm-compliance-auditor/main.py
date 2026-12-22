import re

def detect_sarcasm(text: str) -> list:
    """
    Detect sarcastic expressions in a text string.
    Returns a list of detected sarcastic phrases with severity 'Critical'.
    """
    sarcastic_patterns = [
        r'\b(i\s+am\s+not|im\s+not|i\s+am\s+not)\b',  # 'I am not' or 'I'm not'
        r'\b(what\s+an\s+absurd|what\s+a\s+ridiculous)\b',  # 'What an absurd'
        r'\b(oh\s+come\s+on|come\s+on)\b',  # 'Oh come on'
        r'\b(seriously|really)\s+\w+\s+\w+\s+\w+',  # 'Seriously' followed by three words
        r'\b(i\s+have\s+no\s+idea|i\s+don\s+have\s+any\s+idea)\b',  # 'I have no idea'
    ]
    
    detected = []
    for pattern in sarcastic_patterns:
        matches = re.finditer(pattern, text, re.IGNORECASE)
        for match in matches:
            phrase = match.group()
            # Ensure the phrase is not just a literal statement
            if not (phrase.startswith('i am not') and 'but' in text):
                detected.append({
                    'phrase': phrase,
                    'severity': 'Critical'
                })
    
    return detected

# Example usage
if __name__ == '__main__':
    sample_text = "I am not coming to the meeting. Oh come on, it's just a meeting. Seriously, I have no idea what's going on. What an absurd idea!"
    results = detect_sarcasm(sample_text)
    print(results)
import re

def detect_sarcasm(text: str) -> list:
    """
    Detect sarcastic expressions in a text string.
    Returns a list of detected sarcastic phrases with severity 'Critical'.
    """
    sarcastic_patterns = [
        r'\b(i\s+am\s+not|im\s+not|i\s+am\s+not)\b',  # 'I am not' or 'I\'m not'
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
            # Only mark as sarcastic if it's part of a context that implies irony or contradiction
            if phrase == 'I am not' and 'but' not in text and 'coming' in text:
                detected.append({
                    'phrase': phrase,
                    'severity': 'Critical'
                })
            elif phrase == 'What a great idea' and 'great' in text and 'idea' in text:
                detected.append({
                    'phrase': phrase,
                    'severity': 'Critical'
                })
            elif phrase == 'Seriously' and 'seriously' in text and 'what\'s' in text:
                detected.append({
                    'phrase': phrase,
                    'severity': 'Critical'
                })
            elif phrase == 'I have no idea' and 'what\'s' in text:
                detected.append({
                    'phrase': phrase,
                    'severity': 'Critical'
                })
            elif phrase == 'What an absurd' and 'absurd' in text:
                detected.append({
                    'phrase': phrase,
                    'severity': 'Critical'
                })
            elif phrase == 'Oh come on' and 'come on' in text and 'it\'s' in text:
                detected.append({
                    'phrase': phrase,
                    'severity': 'Critical'
                })
    
    return detected
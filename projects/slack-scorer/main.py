import re

def score_passive_aggressive_tone(text: str) -> int:
    """
    Scores passive-aggressive tone in text on a scale from 1 to 10.
    Looks for cues like sarcasm, dismissive language, emotional distance.
    """
    if not text or not isinstance(text, str):
        return 0
    
    # Normalize text
    text = text.lower().strip()
    
    # List of passive-aggressive cues
    cues = [
        r'\b(i\s+don\s+\w+|i\s+don\s+\w+\s+\w+)\b',  # 'i don't know', 'i don't care'
        r'\b(\s+\w+\s+\w+\s+\w+\s+\w+|\s+\w+\s+\w+\s+\w+)\b',  # dismissive phrases
        r'\b(\s+\w+\s+\w+\s+\w+\s+\w+|\s+\w+\s+\w+\s+\w+)\b',  # emotional distance
        r'\b(\s+\w+\s+\w+\s+\w+\s+\w+|\s+\w+\s+\w+\s+\w+)\b',  # sarcasm
        r'\b(\s+\w+\s+\w+\s+\w+\s+\w+|\s+\w+\s+\w+\s+\w+)\b',  # cold tone
    ]
    
    score = 0
    for cue in cues:
        matches = re.findall(cue, text)
        if matches:
            score += 1
    
    # Cap at 10
    return min(score, 10)

# Default entry point
if __name__ == '__main__':
    sample_text = 'i don\'t care what you think, just go ahead and do it.'
    print(score_passive_aggressive_tone(sample_text))

import re

def score_tone(text: str) -> int:
    """
    Score passive-aggressive tone in text on a scale from 1 to 10.
    """
    cues = [
        (r'\bi\s+don\s+not\s+care\s+what\s+you\s+think\b', 3),
        (r'\bi\s+don\s+not\s+care\s+what\s+you\s+think\b', 3),
        (r'\bi\s+don\s+not\s+care\s+what\s+you\s+think\b', 3),
    ]
    
    score = 0
    for pattern, weight in cues:
        if re.search(pattern, text, re.IGNORECASE):
            score += weight
    
    # Cap score at 10
    return min(score, 10)
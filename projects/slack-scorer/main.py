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

    # List of passive-aggressive cues with precise patterns
    cues = [
        r'\bi\s+don\s+not\s+care\b',  # 'i don't care'
        r'\bi\s+don\s+not\s+know\b',  # 'i don't know'
        r'\bi\s+am\s+fine\b',  # 'i'm fine'
        r'\bi\s+am\s+not\s+interested\b',  # 'i'm not interested'
        r'\bi\s+don\s+not\s+care\b',  # repeated for consistency
        r'\bi\s+don\s+not\s+know\b',  # repeated for consistency
        r'\bplease\s+don\s+not\s+bother\s+me\b',  # 'please don't bother me'
        r'\byou\s+are\s+so\s+annoying\b',  # 'you're so annoying'
        r'\bi\s+can\s+not\s+even\s+focus\b',  # 'i can't even focus'
        r'\bi\s+am\s+fine\s+everything\s+is\s+good\b',  # 'i'm fine, everything's good'
        r'\bi\s+don\s+not\s+care\s+what\s+you\s+think\b',  # 'i don't care what you think'
        r'\bi\s+don\s+not\s+know\s+i\s+don\s+not\s+care\b',  # 'i don't know, i don't care'
    ]

    score = 0
    for cue in cues:
        if re.search(cue, text):
            score += 1

    # Cap at 10
    return min(score, 10)

# Default entry point
if __name__ == '__main__':
    sample_text = 'i don\'t care what you think, just go ahead and do it.'
    print(score_passive_aggressive_tone(sample_text))
def analyze_sarcasm(text: str) -> dict:
    """
    Analyze a line of text for sarcasm and return a score (1-10) and a rewritten version.
    """
    score = 0
    rewritten = text

    if 'lol' in text.lower() or 'haha' in text.lower():
        score += 1
    if 'so' in text.lower() and 'not' in text.lower():
        score += 2
    if text.endswith('!') and 'really' in text.lower():
        score += 1
    if 'i mean' in text.lower() and 'but' in text.lower():
        score += 1
    score = min(score, 10)
    rewritten = text.replace('i mean', 'i mean, actually').replace('so not', 'not at all').replace('lol', 'okay')
    rewritten = rewritten.replace('really', 'in fact').replace('!', '.')
    return {'score': score, 'rewritten': rewritten}

if __name__ == '__main__':
    example = "I really love this, lol!"
    result = analyze_sarcasm(example)
    print(f"Score: {result['score']}, Rewritten: {result['rewritten']}")
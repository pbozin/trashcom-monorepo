def analyze_sarcasm_risk(comment: str) -> tuple[str, str]:
    """
    Analyze a code comment or snippet for verbose or absurd phrasing.
    Returns a severity level and a sarcastic message matching that level.
    """
    if not comment or not comment.strip():
        return "trivial", "This comment is empty. Not even a joke."

    # Normalize and strip
    comment_lower = comment.lower().strip()
    comment_words = comment_lower.split()

    # Check for absurd or verbose patterns
    verbose_patterns = [
        'very', 'extremely', 'absolutely', 'completely', 'incredibly',
        'unbelievably', 'utterly', 'radically', 'dramatically', 'profoundly'
    ]
    absurd_patterns = [
        'impossible', 'unreal', 'beyond', 'infinite', 'cosmic', 'galactic',
        'universe', 'endless', 'eternal', 'mythical', 'legendary'
    ]

    verbose_count = sum(1 for word in comment_words if word in verbose_patterns)
    absurd_count = sum(1 for word in comment_words if word in absurd_patterns)

    # Determine severity
    if verbose_count >= 3 or absurd_count >= 1:
        return "apocalyptic", "You're not just writing code — you're rewriting the laws of physics."
    elif verbose_count >= 1:
        return "severe", "This is over the top. I'm not even sure if you're serious."
    elif absurd_count >= 1:
        return "apocalyptic", "You're not just writing code — you're rewriting the laws of physics."
    else:
        return "trivial", "This comment is empty. Not even a joke."

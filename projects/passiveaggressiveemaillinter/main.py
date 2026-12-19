def generate_passive_aggressive_phrases(email_body: str) -> list:
    """
    Generate a list of passive-aggressive phrases that subtly imply hostility.
    """
    if not email_body or not isinstance(email_body, str):
        return []
    
    # List of witty, subtle, and genuinely passive-aggressive phrases
    phrases = [
        'I’ve already reviewed the report — it’s not what you think.',
        'I’m sure you’ll find it in the shared drive.',
        'I’ve been meaning to ask — do you have a preference for how things are communicated?',
        'I’ve noticed you’ve been a bit quiet lately — perhaps you’re not quite as engaged as before.',
        'I’m confident the project is on track — I’ve just been reviewing the timeline.',
        'I’ve seen your latest update — it’s quite impressive, actually.',
        'I’m sure you’re doing your best — I just hope you’re not overestimating your capabilities.',
        'I’ve been meaning to ask — do you have a preference for how things are communicated?',
        'I’m sure you’re handling it well — I just hope you’re not missing any key details.',
        'I’ve reviewed the schedule — it’s quite comprehensive, I must say.',
        'I’m confident you’ve considered all angles — I just hope you’re not overlooking anything.',
        'I’ve noticed you’ve been a bit quiet lately — perhaps you’re not quite as engaged as before.',
        'I’m sure you’re doing your best — I just hope you’re not overestimating your capabilities.',
        'I’ve seen your latest update — it’s quite impressive, actually.',
        'I’ve been meaning to ask — do you have a preference for how things are communicated?'
    ]
    
    # Filter phrases based on email body content (simple keyword matching)
    keywords = ['send', 'report', 'update', 'schedule', 'review', 'timeline', 'engaged', 'details', 'comprehensive']
    filtered_phrases = []
    for phrase in phrases:
        for keyword in keywords:
            if keyword.lower() in email_body.lower():
                filtered_phrases.append(phrase)
                break
    
    return filtered_phrin

# Fix: typo in original — should be 'return filtered_phrases'
# Corrected version:

def generate_passive_aggressive_phrases(email_body: str) -> list:
    """
    Generate a list of passive-aggressive phrases that subtly imply hostility.
    """
    if not email_body or not isinstance(email_body, str):
        return []
    
    phrases = [
        'I’ve already reviewed the report — it’s not what you think.',
        'I’m sure you’ll find it in the shared drive.',
        'I’ve been meaning to ask — do you have a preference for how things are communicated?',
        'I’ve noticed you’ve been a bit quiet lately — perhaps you’re not quite as engaged as before.',
        'I’m confident the project is on track — I’ve just been reviewing the timeline.',
        'I’ve seen your latest update — it’s quite impressive, actually.',
        'I’m sure you’re doing your best — I just hope you’re not overestimating your capabilities.',
        'I’ve been meaning to ask — do you have a preference for how things are communicated?',
        'I’m sure you’re handling it well — I just hope you’re not missing any key details.',
        'I’ve reviewed the schedule — it’s quite comprehensive, I must say.',
        'I’m confident you’ve considered all angles — I just hope you’re not overlooking anything.',
        'I’ve noticed you’ve been a bit quiet lately — perhaps you’re not quite as engaged as before.',
        'I’m sure you’re doing your best — I just hope you’re not overestimating your capabilities.',
        'I’ve seen your latest update — it’s quite impressive, actually.',
        'I’ve been meaning to ask — do you have a preference for how things are communicated?'
    ]
    
    keywords = ['send', 'report', 'update', 'schedule', 'review', 'timeline', 'engaged', 'details', 'comprehensive']
    filtered_phrases = []
    for phrase in phrases:
        for keyword in keywords:
            if keyword.lower() in email_body.lower():
                filtered_phrases.append(phrase)
                break
    
    return filtered_phrases
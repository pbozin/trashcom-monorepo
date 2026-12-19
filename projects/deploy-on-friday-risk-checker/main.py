def calculate_risk_score(date, meetings):
    """
    Calculate risk score based on whether today is Friday and if meetings are scheduled.
    
    Args:
        date (datetime.date): Today's date.
        meetings (list): List of meeting objects or strings (e.g., ['10:00 AM', '11:30 AM']).
    
    Returns:
        int: Risk score (0-10):
            - 8 if today is Friday AND meetings exist.
            - 3 if today is Friday AND no meetings.
            - 0 otherwise (e.g., non-Friday).
    """
    is_friday = date.weekday() == 4
    has_meetings = len(meetings) > 0 and any(meeting for meeting in meetings if meeting is not None and meeting != '')

    if is_friday and has_meetings:
        return 8
    elif is_friday and not has_meetings:
        return 3
    else:
        return 0
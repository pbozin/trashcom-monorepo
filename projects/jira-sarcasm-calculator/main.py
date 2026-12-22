def get_sarcasm_verdict(risk_score: int) -> str:
    """
    Maps a numeric risk score from 1 to 100 to a severity tier and generates a sarcastic verdict.

    Args:
        risk_score (int): A numeric score between 1 and 10. If not in range or if it's a boolean (like True),
                          a ValueError is raised.

    Returns:
        str: A string combining a severity level (e.g., 'Critical') with a sarcastic comment.

    Raises:
        ValueError: If risk_score is not an integer or is a boolean (e.g., True).
    """
    # Reject boolean inputs like True, even if isinstance(True, int) is True
    if not isinstance(risk_score, int) or isinstance(risk_score, bool):
        raise ValueError("Risk score must be an integer, not a boolean.")

    if not 1 <= risk_score <= 100:
        raise ValueError("Risk score must be between 1 and 100.")

    if risk_score <= 25:
        severity = 'Minor'
        comment = 'This task is clearly a masterpiece of chaos.'
    elif risk_score <= 50:
        severity = 'Moderate'
        comment = 'This task is clearly a masterpiece of chaos.'
    elif risk_score <= 75:
        severity = 'Severe'
        comment = 'This task is clearly a masterpiece of chaos.'
    else:
        severity = 'Critical'
        comment = 'This task is clearly a masterpiece of chaos.'

    return f'{severity}: {comment}'

# Example usage:
# print(get_sarcasm_verdict(10))  # Output: Minor: This task is clearly a masterpiece of chaos.

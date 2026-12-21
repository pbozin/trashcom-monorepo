def map_risk_to_sarcasm(risk_score: int) -> str:
    """
    Maps a numeric risk score (1-100) to a severity tier and generates a sarcastic verdict.
    """
    if not isinstance(risk_score, int) or not (1 <= risk_score <= 100):
        raise ValueError("Risk score must be an integer between 1 and 100.")

    severity_map = {
        range(1, 21): 'Minor',
        range(21, 51): 'Moderate',
        range(51, 81): 'Severe',
        range(81, 101): 'Critical'
    }

    for range_val, severity in severity_map.items():
        if risk_score in range_val:
            break
    else:
        severity = 'Critical'

    sarcastic_verdicts = {
        'Minor': 'This task is clearly a masterpiece of chaos.',
        'Moderate': 'This task is just average, like a lukewarm cup of coffee.',
        'Severe': 'This task is so unstable, it could collapse under its own weight.',
        'Critical': 'This task is clearly a masterpiece of chaos. (Seriously, who even thought of this?)'
    }

    return f'{severity}: {sarcastic_verdicts[severity]}'

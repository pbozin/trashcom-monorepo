def calculate_risk_level(team_mood, coffee_intake, chaos_score):
    """
    Calculate the risk level for a Friday based on team mood, coffee intake, and chaos score.
    
    Args:
        team_mood (int): Team mood from 1 to 10
        coffee_intake (int): Coffee intake from 1 to 10
        chaos_score (int): Chaos score from 1 to 10
    
    Returns:
        tuple: (risk_level, message, emoji)
    """
    # Calculate overall score
    score = (team_mood + coffee_intake + chaos_score) / 3
    
    # Define risk levels based on score
    if score >= 8.5:
        return (
            'Critical',
            'Deploy at your own risk — the universe is watching',
            '🌌'
        )
    elif score >= 7.5:
        return (
            'High',
            'You\'re walking on thin ice — proceed with extreme caution',
            '⚠️'
        )
    elif score >= 6.5:
        return (
            'Medium',
            'The Friday spirit is strong — but watch your step',
            '🔥'
        )
    elif score >= 5.5:
        return (
            'Low',
            'You\'re doing fine — but maybe skip the Friday drinks',
            '☕'
        )
    elif score >= 4.5:
        return (
            'Low',
            'You\'re doing fine — but maybe skip the Friday drinks',
            '☕'
        )
    else:
        return (
            'Minimal',
            'You\'re doing fine — but maybe skip the Friday drinks',
            '☕'
        )

def calculate_risk_level(team_mood: int, coffee_intake: int, chaos_score: int) -> str:
    """
    Calculate a witty risk level based on team mood, coffee intake, and chaos score.
    Thresholds:
        - Low: 4.5 ≤ score < 6 → 'You're doing fine — but maybe skip the Friday drinks'
        - Minimal: score < 4.5 → 'You're in safe territory — the universe is not watching'
        - Medium: 6 ≤ score < 8 → 'Moderate chaos — keep your coffee cold and your team calm'
        - High: 8 ≤ score < 9 → 'Danger zone — coffee is now a liability'
        - Critical: score ≥ 9 → 'Critical: Deploy at your own risk — the universe is watching'
    """
    # Combine inputs into a composite score
    composite_score = (team_mood + coffee_intake + chaos_score) / 3

    if composite_score < 4.5:
        return 'You're in safe territory — the universe is not watching 🌿'
    elif composite_score < 6:
        return 'You're doing fine — but maybe skip the Friday drinks 🍵'
    elif composite_score < 8:
        return 'Moderate chaos — keep your coffee cold and your team calm 🚨'
    elif composite_score < 9:
        return 'Danger zone — coffee is now a liability ☢️'
    else:
        return 'Critical: Deploy at your own risk — the universe is watching 🌌'

# Example usage (for testing)
if __name__ == '__main__':
    print(calculate_risk_level(5, 4, 5))
    print(calculate_risk_level(3, 4, 5))

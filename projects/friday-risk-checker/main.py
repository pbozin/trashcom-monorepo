import sys

def calculate_risk(team_size, incident_history, coffee_consumption):
    """
    Calculate the deployment risk score based on team size, incident history,
    and coffee consumption. The score is a blend of team size (0.5), incident history (2),
    and coffee consumption (0.3), capped at 10.0.

    Each input represents a tangible factor in the chaos of software deployment:
    - team_size: How many humans are in the room — more people, more chaos, more potential.
    - incident_history: How many past disasters have already happened — the past is a warning.
    - coffee_consumption: How much caffeine the team drinks — a proxy for alertness, but also for burnout.

    The formula is intentionally weighted: incidents are punished heavily (2x),
    coffee is a minor factor (0.3x), and team size is a moderate influence (0.5x).
    """
    
    # Input validation
    if not isinstance(team_size, int) or team_size < 1:
        raise ValueError("Team size must be an integer >= 1")
    if not isinstance(incident_history, int) or incident_history < 0:
        raise ValueError("Incident history must be an integer >= 0")
    if not isinstance(coffee_consumption, int) or coffee_consumption < 0:
        raise ValueError("Coffee consumption must be an integer >= 0")
    
    # Compute risk score
    raw_score = (team_size * 0.5) + (incident_history * 2) + (coffee_consumption * 0.3)
    
    # Cap at 10.0 and round to nearest integer
    final_score = min(raw_score, 10.0)
    rounded_score = round(final_score)
    
    return f'DEPLOYMENT RISK: {rounded_score}/10 — THE UNIVERSE IS SENDING A WARNING SIGN'
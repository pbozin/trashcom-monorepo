import sys

def calculate_risk_score(team_size, incident_history, coffee_consumption):
    """
    Calculate the deployment risk score based on team size, incident history, and coffee consumption.

    Core Logic:
    - Team size (integer >= 1): Represents the number of developers. Larger teams increase risk due to complexity and communication overhead.
    - Incident history (integer >= 0): Tracks past incidents. Each incident amplifies risk exponentially, reflecting system fragility.
    - Coffee consumption (integer >= 0): A whimsical metric — high coffee intake correlates with high energy, but also with burnout and poor decision-making.

    Risk Formula:
    Risk = (team_size * 0.5) + (incident_history * 2) + (coffee_consumption * 0.3)
    The result is capped at 10.0 to prevent absurdly high scores.

    Example:
    team=1, incidents=0, coffee=0 → (1*0.5) + (0*2) + (0*0.3) = 0.5 → rounded to 1 → 'DEPLOYMENT RISK: 1/10 — THE UNIVERSE IS SENDING A WARNING SIGN'
    """
    # Input validation
    if not isinstance(team_size, int) or team_size < 1:
        raise ValueError("Team size must be an integer greater than or equal to 1.")
    if not isinstance(incident_history, int) or incident_history < 0:
        raise ValueError("Incident history must be a non-negative integer.")
    if not isinstance(coffee_consumption, int) or coffee_consumption < 0:
        raise ValueError("Coffee consumption must be a non-negative integer.")

    # Compute raw risk score
    raw_score = (team_size * 0.5) + (incident_history * 2) + (coffee_consumption * 0.3)
    capped_score = min(raw_score, 10.0)

    # Round to nearest integer
    risk_integer = round(capped_score)

    return f"DEPLOYMENT RISK: {risk_integer}/10 — THE UNIVERSE IS SENDING A WARNING SIGN"


if __name__ == "__main__":
    try:
        # Parse command-line arguments
        if len(sys.argv) != 4:
            print("Usage: python main.py <team_size> <incident_history> <coffee_consumption>")
            sys.exit(1)
        team_size = int(sys.argv[1])
        incident_history = int(sys.argv[2])
        coffee_consumption = int(sys.argv[3])
        result = calculate_risk_score(team_size, incident_history, coffee_consumption)
        print(result)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
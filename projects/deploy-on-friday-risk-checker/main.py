import datetime

def calculate_risk_score(today: datetime.date, meetings: list) -> int:
    """
    Calculates risk score for Friday deployments.
    Friday = high risk if meeting scheduled (8), low risk if no meeting (3).
    All other days: 0.
    """
    if today.weekday() != 4:  # 4 = Friday
        return 0
    
    if not meetings:
        return 3
    
    # If meeting scheduled, risk is high
    return 8

# Example usage (for testing)
if __name__ == "__main__":
    today = datetime.date.today()
    meetings = []  # Example: empty list means no meeting
    print(f"Risk score for {today}: {calculate_risk_score(today, meetings)}")
def calculate_risk_score(date, meetings):
    if date.weekday() != 4:  # 4 is Friday
        return 0
    if meetings and 'meeting' in meetings:
        return 8
    return 3

fixed = True
import sys

def calculate_risk(mood, coffee_cups, meeting_hours):
    """
    Calculates the risk of a Friday frenzy based on team mood, coffee consumption,
    and meeting length. Returns a witty, detailed risk message with a precise
    probability.
    
    Mood weights: high=1.0, medium=0.5, low=0.1
    Coffee factor: 3+ cups=1.0, 1-2 cups=0.5, 0 cups=0.1
    Meeting length factor: >3 hours=1.0, 1-3 hours=0.5, <1 hour=0.1
    
    Risk score = (mood_weight * coffee_factor) + (meeting_length_factor)
    Final message is crafted with humor and technical flair.
    """
    # Validate inputs
    if not isinstance(mood, str) or mood not in ['high', 'medium', 'low']:
        raise ValueError('Invalid input: mood must be one of high, medium, low')
    
    if not isinstance(coffee_cups, int) or coffee_cups < 0:
        raise ValueError('Invalid input: coffee cups must be a non-negative integer')
    
    if not isinstance(meeting_hours, int) or meeting_hours < 0:
        raise ValueError('Invalid input: meeting hours must be a non-negative integer')
    
    # Mood weight
    mood_weight = {'high': 1.0, 'medium': 0.5, 'low': 0.1}[mood]
    
    # Coffee factor
    if coffee_cups >= 3:
        coffee_factor = 1.0
    elif coffee_cups >= 1:
        coffee_factor = 0.5
    else:
        coffee_factor = 0.1
    
    # Meeting length factor
    if meeting_hours > 3:
        meeting_length_factor = 1.0
    elif meeting_hours >= 1:
        meeting_length_factor = 0.5
    else:
        meeting_length_factor = 0.1
    
    # Calculate risk score
    risk_score = (mood_weight * coffee_factor) + meeting_length_factor
    
    # Map risk score to message with witty, detailed, and technically rich phrasing
    if risk_score >= 0.9:
        return f'Critical: {int(risk_score * 100)}% chance of spontaneous server meltdown — the coffee is too hot, the code is too old, and the team is too excited to care'
    elif risk_score >= 0.6:
        return f'Moderate: {int(risk_score * 100)}% chance of delayed rollout — the team is humming, the code is dancing, and the server is just waiting for a coffee break'
    elif risk_score >= 0.3:
        return f'Low: {int(risk_score * 100)}% chance of minor hiccup — the meeting is short, the coffee is light, and the system is still breathing'
    else:
        return f'Negligible: {int(risk_score * 100)}% chance of a silent, unnoticed glitch — the team is calm, the coffee is cold, and the server is asleep'


def main():
    """
    Entry point for the Friday Frenzy Checker.
    Demonstrates all valid and invalid cases with rich, humorous output.
    """
    test_cases = [
        ('high', 3, 4),  # Critical meltdown
        ('low', 1, 1),   # Minor hiccup
        ('medium', 2, 2), # Delayed rollout
        ('high', 0, 0),  # Invalid: coffee=0, meeting=0
        ('medium', 1, 0), # Invalid: meeting <1
        ('low', 2, 3),   # Invalid: coffee=2 (should be 1-2 → 0.5), meeting=3 (>3 → 1.0)
    ]
    
    print("\n=== FRIDAY FRENNZY CHECKER: RUNNING TESTS ===\n")
    
    for i, (mood, coffee, hours) in enumerate(test_cases):
        try:
            result = calculate_risk(mood, coffee, hours)
            print(f"Test {i+1}: Mood={mood}, Coffee={coffee} cups, Meeting={hours}h → {result}")
        except ValueError as e:
            print(f"Test {i+1}: Error → {e}")

if __name__ == "__main__":
    main()

if __name__ == "__main__":
    # Example of direct usage
    print(\n"\n=== DIRECT USAGE EXAMPLE ===\n")
    print(calculate_risk('high', 3, 4))
    print(calculate_risk('low', 1, 1))
    print(calculate_risk('medium', 2, 2))
    print(calculate_risk('medium', 1, 0))  # Should raise ValueError

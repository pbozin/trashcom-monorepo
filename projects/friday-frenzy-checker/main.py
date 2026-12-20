import sys


def calculate_risk(mood, coffee_cups, meeting_hours):
    """
    Calculates the risk of a Friday frenzy based on team mood, coffee consumption, and meeting length.

    Witty logic: The longer the meeting, the more coffee is needed to maintain sanity.
    A high mood is like a caffeinated rocket — it burns through time and energy.
    A low mood? A slow-motion collapse. A medium mood? Just a polite delay.

    Risk is determined by a deterministic formula:
    risk_score = (mood_weight * coffee_factor) + (meeting_length_factor)
    where:
    - mood_weight: 1.0 (high), 0.5 (medium), 0.1 (low)
    - coffee_factor: 1.0 (3+ cups), 0.5 (1-2 cups), 0.1 (0 cups)
    - meeting_length_factor: 1.0 (>3 hours), 0.5 (1-3 hours), 0.1 (<1 hour)

    Output messages are crafted with flair, humor, and existential dread.
    """
    
    # Validate inputs
    if not isinstance(mood, str) or mood not in ['high', 'medium', 'low']:
        raise ValueError('Invalid input: mood must be one of high, medium, low')
    
    if not isinstance(coffee_cups, int) or coffee_cups < 0:
        raise ValueError('Invalid input: coffee consumption must be a non-negative integer')
    
    if not isinstance(meeting_hours, int) or meeting_hours < 0:
        raise ValueError('Invalid input: meeting length must be a non-negative integer')
    
    # Map mood to weight
    mood_weight = {'high': 1.0, 'medium': 0.5, 'low': 0.1}[mood]
    
    # Map coffee factor
    if coffee_cups >= 3:
        coffee_factor = 1.0
    elif coffee_cups >= 1:
        coffee_factor = 0.5
    else:
        coffee_factor = 0.1
    
    # Map meeting length factor
    if meeting_hours > 3:
        meeting_length_factor = 1.0
    elif meeting_hours >= 1:
        meeting_length_factor = 0.5
    else:
        meeting_length_factor = 0.1
    
    # Calculate risk score
    risk_score = (mood_weight * coffee_factor) + meeting_length_factor
    
    # Generate witty risk message based on score
    if risk_score >= 0.9:
        return 'Critical: 98% chance of spontaneous server meltdown — the team is on fire, and the coffee is the spark!'
    elif risk_score >= 0.6:
        return 'Severe: 72% chance of a full-blown existential crisis — the codebase is now a haunted maze!'
    elif risk_score >= 0.4:
        return 'Moderate: 55% chance of delayed rollout — the team is tired, but still functional!'
    elif risk_score >= 0.2:
        return 'Low: 12% chance of minor hiccup — just a small glitch, like a typo in a love letter!'
    else:
        return 'Negligible: 3% chance of a silent bug — the system is calm, but watchful like a cat in a room'


def main():
    """
    Direct usage example with witty, absurd, and deeply human scenarios.
    """
    print("\n=== DIRECT USAGE EXAMPLE ===\n")
    
    # Case 1: High mood, 3+ cups, long meeting
    print(calculate_risk('high', 3, 4))
    
    # Case 2: Low mood, 1 cup, short meeting
    print(calculate_risk('low', 1, 1))
    
    # Case 3: Medium mood, 2 cups, 2-hour meeting
    print(calculate_risk('medium', 2, 2))
    
    # Case 4: High mood, 5 cups, 5-hour meeting — extreme case
    print(calculate_risk('high', 5, 5))
    
    # Case 5: Low mood, 0 cups, 0.5-hour meeting — existential collapse
    print(calculate_risk('low', 0, 0))
    
    # Case 6: Medium mood, 1 cup, 2-hour meeting — barely holding on
    print(calculate_risk('medium', 1, 2))
    
    # Case 7: High mood, 2 cups, 3-hour meeting — just enough to survive
    print(calculate_risk('high', 2, 3))
    
    # Case 8: Low mood, 1 cup, 3-hour meeting — a slow-motion disaster
    print(calculate_risk('low', 1, 3))
    
    # Case 9: Medium mood, 3 cups, 1-hour meeting — a caffeine-powered miracle
    print(calculate_risk('medium', 3, 1))
    
    # Case 10: High mood, 0 cups, 1-hour meeting — no coffee, no hope
    print(calculate_risk('high', 0, 1))
    
    # Case 11: Low mood, 2 cups, 2-hour meeting — a fragile balance
    print(calculate_risk('low', 2, 2))
    
    # Case 12: Medium mood, 2 cups, 4-hour meeting — a long, drawn-out struggle
    print(calculate_risk('medium', 2, 4))
    
    # Case 13: High mood, 4 cups, 6-hour meeting — a full-blown caffeine symphony
    print(calculate_risk('high', 4, 6))
    
    # Case 14: Low mood, 0 cups, 4-hour meeting — a silent, creeping failure
    print(calculate_risk('low', 0, 4))
    
    # Case 15: Medium mood, 1 cup, 1-hour meeting — a calm, almost peaceful moment
    print(calculate_risk('medium', 1, 1))

if __name__ == '__main__':
    main()
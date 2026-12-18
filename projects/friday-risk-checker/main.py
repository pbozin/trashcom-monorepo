import random

def calculate_risk_level(mood, coffee_intake, chaos_score):
    """Calculate risk level based on team mood, coffee intake, and chaos score."""
    # Validate inputs
    if not all(1 <= x <= 10 for x in [mood, coffee_intake, chaos_score]):
        raise ValueError("All inputs must be between 1 and 10")
    
    # Base risk calculation
    risk_score = (mood * 0.3 + coffee_intake * 0.4 + chaos_score * 0.3)
    
    # Determine risk level and emoji
    if risk_score >= 9:
        return "Critical: Deploy at your own risk — the universe is watching", "🌌"
    elif risk_score >= 7.5:
        return "High: You're walking on thin ice — don't blame us if it breaks", "⚠️"
    elif risk_score >= 6:
        return "Moderate: Proceed with caution — your team's sanity is at stake", "😐"
    elif risk_score >= 4.5:
        return "Low: You're doing fine — but maybe skip the Friday drinks", "✅"
    else:
        return "Minimal: Safe to deploy — your team is on cloud nine", "😊"

def main():
    """Main function to demonstrate usage."""
    # Example usage
    mood = random.randint(1, 10)
    coffee_intake = random.randint(1, 10)
    chaos_score = random.randint(1, 10)
    
    risk_level, emoji = calculate_risk_level(mood, coffee_intake, chaos_score)
    print(f"Team Mood: {mood}, Coffee Intake: {coffee_intake}, Chaos Score: {chaos_score}")
    print(f"Risk Level: {risk_level} {emoji}")

if __name__ == "__main__":
    main()

def calculate_risk_tier(minutes_spent: int, items_consumed: int) -> tuple[str, str]:
    """
    Calculate a risk tier (1-5) and a sarcastic judgment message based on minutes spent and items consumed.
    """
    # Base risk level based on minutes spent
    base_risk = min(5, (minutes_spent // 15) + 1)
    
    # Adjust based on items consumed
    item_multiplier = min(3, items_consumed // 2)
    adjusted_risk = min(5, base_risk + item_multiplier)
    
    # Map risk tier to message
    messages = [
        "You're just chilling, no worries!",
        "You're a bit off, but not a problem.",
        "You're getting a little too cozy here.",
        "This breakroom is not for you.\nYou're on thin ice.",
        "You've crossed the line.\nThis breakroom is now a crime scene."
    ]
    
    return f"Tier {adjusted_risk}", messages[adjusted_risk - 1]

# Example usage (for testing)
if __name__ == "__main__":
    print(calculate_risk_tier(30, 3))
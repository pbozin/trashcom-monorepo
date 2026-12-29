def calculate_risk_tier(hour: int, user_count: int) -> tuple[str, str]:
    """
    Calculate a risk tier based on the current hour and number of users.
    Returns a tuple of (tier, witty commentary).
    """
    # Validate inputs
    if not isinstance(hour, int) or not isinstance(user_count, int):
        raise TypeError("Both hour and user count must be integers.")
    if hour < 0 or hour > 23:
        raise ValueError("Hour must be between 0 and 23 inclusive.")
    if user_count <= 0:
        raise ValueError("User count must be positive.")

    # Define thresholds for risk tiers
    if user_count < 100:
        tier = "Tier 1"
        commentary = f"A serene morning at {hour}:00. Only {user_count} users — the breakroom is calm and unbothered."
    elif user_count < 300:
        tier = "Tier 2"
        commentary = f"Midday at {hour}:00. {user_count} users in the breakroom — a comfortable hum, not a roar."
    elif user_count < 600:
        tier = "Tier 3"
        commentary = f"Peak hours at {hour}:00. {user_count} users — the breakroom is bustling, but still under control."
    else:
        tier = "Tier 4"
        commentary = f"Peak hours at {hour}:00. {user_count} users — the breakroom is in full chaos, and we must act now."
    return tier, commentary
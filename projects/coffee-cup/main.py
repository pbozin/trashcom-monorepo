import datetime

def is_cooldown_elapsed(last_sip_timestamp: float) -> bool:
    """
    Returns True if 5 minutes have elapsed since last sip.
    Returns False if less than 5 minutes have passed.
    """
    five_minutes_in_seconds = 5 * 60
    current_time = datetime.datetime.now().timestamp()
    return current_time - last_sip_timestamp >= five_minutes_in_seconds

# Example usage:
# is_cooldown_elapsed(1700000000.0)  # Should return True after 5 minutes
# is_cooldown_elapsed(1700000000.0 + 299)  # Should return False (under 5 min)
# is_cooldown_elapsed(1700000000.0 + 300)  # Should return True (exactly 5 min)

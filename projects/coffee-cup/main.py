import datetime

def is_cooldown_elapsed(last_sip_timestamp: float) -> bool:
    """
    Returns True if 5 minutes have elapsed since last sip.
    Returns False if less than 5 minutes have passed.
    """
    five_minutes_in_seconds = 5 * 60
    current_time = datetime.datetime.now().timestamp()
    
    # Handle invalid or out-of-range inputs
    if last_sip_timestamp is None:
        return False
    
    # If input is zero, treat as 'now' — no cooldown elapsed
    if last_sip_timestamp == 0:
        return False
    
    # For all other valid inputs, check if 5 minutes have passed
    return current_time - last_sip_timestamp >= five_minutes_in_seconds

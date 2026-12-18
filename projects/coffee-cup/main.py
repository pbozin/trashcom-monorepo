import datetime


def is_cooldown_elapsed(last_sip_timestamp: float) -> bool:
    """
    Returns True if 5 minutes have elapsed since last sip.
    Returns False if less than 5 minutes have passed.
    Handles edge cases: None, zero, negative, or malformed inputs.
    """
    five_minutes_in_seconds = 5 * 60
    current_time = datetime.datetime.now().timestamp()
    
    # Handle invalid or out-of-range inputs
    if last_sip_timestamp is None:
        return False
    
    # Zero timestamp means 'now' — no cooldown elapsed
    if last_sip_timestamp == 0:
        return False
    
    # Negative timestamps are in the past — treat as valid
    # If more than 5 minutes ago, cooldown is elapsed
    if last_sip_timestamp < 0:
        elapsed = current_time - last_sip_timestamp
        return elapsed >= five_minutes_in_seconds
    
    # Normal case: check if 5 minutes have passed
    return current_time - last_sip_timestamp >= five_minutes_in_seconds


def generate_threat_message(impatient: bool) -> str:
    """
    Returns a witty, coffee-themed threat message based on user impatience.
    """
    threats = [
        "You're not sipping coffee, you're sipping regret.",
        "The coffee is cold. Your patience is a crime.",
        "I see you. You're impatient. I'm not.",
        "You asked for a sip. You got a warning.",
        "Coffee doesn't forgive. It only waits — and you're not ready.",
        "This cup is not for you. It's for the patient.",
        "You're one sip away from a full-blown existential crisis.",
        "I don't serve coffee. I serve consequences.",
        "Your impatience is a flavor. I don't like it.",
        "The coffee is ready. Your soul is not.",
        "You wanted it now. You got a reminder.",
        "Patience is the only ingredient that matters.",
        "I didn't brew this. I brewed your future.",
        "You're not drinking coffee. You're drinking time.",
        "The cup is full. Your mind is empty. That's not okay."
    ]
    return threats[impatient]


def main():
    """
    CLI entry point: accepts 'now' or a timestamp (in seconds).
    Outputs a threat message if user is impatient (under 5 minutes).
    """
    import sys
    
    if len(sys.argv) < 2:
        print("Error: Please provide a timestamp (in seconds) or 'now'.")
        sys.exit(1)
    
    arg = sys.argv[1].strip()
    
    try:
        if arg == 'now':
            last_sip = 0
        else:
            last_sip = float(arg)
            if last_sip < 0:
                print(f"Invalid timestamp: {last_sip}. Must be non-negative.")
                sys.exit(1)
    except ValueError:
        print(f"Invalid input: '{arg}'. Must be a number or 'now'.")
        sys.exit(1)
    
    # Check if cooldown has elapsed
    impatient = not is_cooldown_elapsed(last_sip)
    
    # Generate and output threat
    threat = generate_threat_message(impatient)
    print(f\n☕ {threat})

if __name__ == "__main__":
    main()

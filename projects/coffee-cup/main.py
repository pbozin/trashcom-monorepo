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

def main():
    import sys
    
    # Parse command-line arguments
    if len(sys.argv) < 2:
        print('Error: No input provided. Please provide a timestamp or "now".')
        sys.exit(1)
    
    input_arg = sys.argv[1]
    
    try:
        if input_arg == 'now':
            last_sip_timestamp = 0
        else:
            last_sip_timestamp = float(input_arg)
            if last_sip_timestamp < 0:
                print('Error: Timestamp cannot be negative.')
                sys.exit(1)
    except ValueError:
        print('Error: Invalid timestamp format. Please provide a valid number or "now".')
        sys.exit(1)
    
    # Check cooldown status
    if is_cooldown_elapsed(last_sip_timestamp):
        print(f'✅ Cooldown elapsed! You’ve been sipping for over 5 minutes — time to take a break and enjoy your coffee.')
    else:
        print(f'⚠️  Cooldown not yet elapsed. You’re still in the early sip phase — keep going, but don’t rush!')
    
    # Threat if impatient (under 5 minutes)
    if last_sip_timestamp > 0 and last_sip_timestamp < 300:
        print('🔥 Threat level: High! You’re impatient. Coffee is not a race — sip slowly, savor the steam.')
    
if __name__ == '__main__':
    main()

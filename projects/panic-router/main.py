
import datetime
import random
import string


def generate_incident_report(input_text: str) -> dict:
    """
    Generate a formatted incident report with a cascading escalation of panic levels.
    The cascade starts with the input and includes at least 3 escalating events.
    Each event has a timestamp derived from the initial input time with increasing delays.
    """
    # Parse input to extract time if present
    time_match = None
    for part in input_text.split():
        if part.lower() in ['at', 'on', 'during', 'when']:
            time_part = input_text.split(part.lower(), 1)[1].strip()
            if time_part and time_part.isdigit():
                time_match = time_part
                break
    
    # Default to now if no time is found
    if time_match is None:
        initial_time = datetime.datetime.now()
    else:
        try:
            # Try to parse time like '3am', '10pm', '3:00am'
            time_str = time_match
            if time_str.endswith('am') or time_str.endswith('pm'):
                time_str = time_str[:-2].strip()
            if time_str.endswith('pm') or time_str.endswith('am'):
                time_str = time_str[:-2].strip()
            if time_str.isdigit():
                hour = int(time_str)
                if hour >= 12:
                    hour = hour - 12
                else:
                    hour = hour
                initial_time = datetime.datetime.now().replace(hour=hour, minute=0, second=0)
            else:
                # Try to parse as minutes
                if time_str.endswith('min') or time_str.endswith('minute'):
                    minutes = int(time_str[:-3])
                    initial_time = datetime.datetime.now() + datetime.timedelta(minutes=minutes)
                else:
                    initial_time = datetime.datetime.now()
        except Exception:
            initial_time = datetime.datetime.now()
    
    # Generate escalating panic events with increasing absurdity
    events = [
        f"{input_text}",
        f"Someone forgot to lock the door — a critical oversight that began at {initial_time.strftime('%I:%M %p')}.",
        f"The moon is now in a bad mood and has begun to emit low-frequency hums that interfere with Wi-Fi signals.",
        f"The internet has been disconnected — not by a router, but by a sentient squirrel named Sir Reginald who is currently judging the world.",
    ]
    
    # Build cascade with timestamps
    cascade = []
    current_time = initial_time
    for i, event in enumerate(events):
        # Safe index access: ensure list has at least 4 elements
        delay_minutes = [10, 60, 1440]
        if i < len(delay_minutes):
            delay_minutes = delay_minutes[i]
        else:
            delay_minutes = 1440  # Default to 2 days if beyond index
        current_time += datetime.timedelta(minutes=delay_minutes)
        cascade.append({
            'level': i + 1,
            'event': event,
            'timestamp': current_time.strftime('%Y-%m-%d %I:%M %p')
        })
    
    return {
        'incident_report': {
            'initial_input': input_text,
            'cascade': cascade
        }
    }

# Example usage (for testing)
if __name__ == '__main__':
    print(generate_incident_report('coffee spilled'))
    print(generate_incident_report('email sent at 3am'))
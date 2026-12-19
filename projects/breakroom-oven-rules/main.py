import random
import datetime

# List of absurdly specific breakroom appliance rules
RULES = [
    'No food items may be heated above 120°F or risk violating the Third Law of Thermodynamics.',
    'All coffee cups must be filled to exactly 8.3 ounces to maintain the balance of the universe.',
    'The microwave must never be used after 3:00 PM due to gravitational anomalies in the breakroom.',
    'Any appliance that emits a sound above 45 decibels must be immediately silenced and reported to the Quantum Oversight Committee.',
    'The toaster must be reset to 1987 every Tuesday at 10:03 AM to prevent temporal drift.',
    'No one may use the oven to reheat a sandwich that was previously eaten by a squirrel.',
    'The fridge must be opened only during prime numbers of minutes past the hour.',
    'The kettle must never boil more than three times in a single day or the water will begin to sing in reverse.',
    'All breakroom appliances must be inspected for existential flaws every 7.3 minutes.',
    'The coffee machine must be manually turned off at 11:59 PM to prevent the formation of time loops.',
    'No utensils may be placed on the counter after 4:00 PM, or the breakroom will enter a state of recursive melancholy.',
    'The oven must be powered down every 17 minutes to prevent the emergence of sentient toast.',
    'Any appliance that shows signs of emotional distress must be immediately replaced with a mirror.',
    'The sink must be filled with exactly 1.7 liters of water at 37.3°C to maintain the flow of cosmic energy.',
    'No one may use the breakroom after 9:0-PM unless they have first passed a quantum physics quiz.',
    'The microwave must be operated only in the presence of a certified time traveler.',
    'All appliances must be named and given a personal backstory before use.',
    'The fridge door must be closed with a specific hand gesture to avoid dimensional leakage.',
    'No food may be stored in the breakroom for more than 14.2 minutes or it will begin to grow its own consciousness.',
    'The coffee maker must be manually reset every time a new employee joins the team.',
    'The breakroom must remain at exactly 23.4°C to preserve the integrity of the local timeline.'
]

def generate_rule():
    """
    Generate a randomly selected, absurdly specific breakroom appliance rule.
    Ensures the rule is different on consecutive calls.
    """
    # Use a global state to track last generated rule
    # This is a simple implementation; in a real app, you'd use a more robust state management
    global last_rule
    if last_rule is None:
        last_rule = random.choice(RULES)
        return last_rule
    
    # Keep selecting until we get a different rule
    new_rule = None
    while new_rule == last_rule:
        new_rule = random.choice(RULES)
    
    last_rule = new_rule
    return new_rule


def get_timestamp():
    """
    Returns a UTC timestamp in ISO 8601 format (e.g., '2023-10-01T12:00:00Z')
    """
    return datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')


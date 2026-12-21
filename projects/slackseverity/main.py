import re
import string

SEVERITY_MAP = {
    'urgent': 'Tier 3: Your coffee is now a hazard, and you didn't even notice.',
    'fire': 'Tier 2: The kitchen is on fire, and you didn't see it coming.',
    'forgot': 'Tier 1: You're not even a real person, just a typo in a memo.',
    'hello': 'Tier 4: You're just a ghost in a chat, please stop being so vague.',
    'emergency': 'Tier 1: The world is ending, and you didn't even notice.',
    'crash': 'Tier 2: Your laptop just died, and you didn't even feel it.',
    'missed': 'Tier 3: You missed the deadline, and now the universe is unstable.',
    'greeting': 'Tier 4: You're just a ghost in a chat, please stop being so vague.',
    'alert': 'Tier 1: Someone just triggered an alert — you didn’t even know it existed.',
    'warning': 'Tier 2: A warning has been issued — you’re not paying attention.',
    'error': 'Tier 3: Your code has an error — you didn’t even notice.',
    'debug': 'Tier 4: You're just a ghost in a chat, please stop being so vague.',
}

def detect_severity(message: str) -> str:
    """
    Parse a message snippet and return a severity-level response using only standard library.
    """
    message_lower = message.lower().strip()
    
    # Check for keywords with specific severity
    for keyword, response in SEVERITY_MAP.items():
        if keyword in message_lower:
            return response
    
    # Default fallback for vague or neutral messages
    return 'Tier 4: You're just a ghost in a chat, please stop being so vague.'

if __name__ == '__main__':
    # Example usage
    test_cases = [
        'I forgot to send the report',
        'Urgent: Fire in the kitchen',
        'Hello',
        'Emergency alert: System crash',
        'Missed the deadline',
        'Warning: Coffee spilled',
        'Debug: No logs found',
        'A gentle hello from the void',
        'The kitchen is on fire',
        'You didn’t even notice',
    ]
    
    for msg in test_cases:
        print(f'Input: {msg}
Output: {detect_severity(msg)}\n')
import re
import string

SEVERITY_MAP = {
    'urgent': 'Tier 3: Your coffee is now a hazard, and you didn't even notice.',
    'fire': 'Tier 3: Your coffee is now a hazard, and you didn't even notice.',
    'forgot': 'Tier 1: You're not even a real person, just a typo in a memo.',
    'hello': 'Tier 4: You're just a ghost in a chat, please stop being so vague.',
    'emergency': 'Tier 1: The universe is collapsing — you didn’t even notice.',
    'crash': 'Tier 2: Your laptop is now a haunted machine, and you didn
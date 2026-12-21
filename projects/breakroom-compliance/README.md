# breakroom-compliance

## Overview
A lightweight policy enforcer for breakroom appliance usage. Flags violations like post-3PM coffee maker use and microwaves left on too long. Designed for the office, not the existential crisis.

## How It Works
- Takes a list of appliance actions (timestamp, appliance, duration).
- Checks two rules:
  1. Coffee maker use after 3 PM (150000 = 3:00 PM).
  2. Microwave runtime exceeding 30 seconds.
- Returns a list of violations with severity and rule.

## Usage Example
python
actions = [
    {"timestamp": 150000, "appliance": "coffee_maker", "duration": 60},
    {"timestamp": 150001, "appliance": "microwave", "duration": 45},
    {"timestamp": 149999, "appliance": "coffee_maker", "duration": 30}
]

violations = validate_breakroom_usage(actions)

for v in violations:
    print(f"⚠️ {v['rule']} ({v['severity']})")


Output:

⚠️ coffee_maker_after_3pm (high)
⚠️ microwave_left_on_too_long (medium)


*Note: This tool doesn't stop you from drinking coffee. It just logs it.
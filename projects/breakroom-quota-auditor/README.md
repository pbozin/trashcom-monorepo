# breakroom-quota-auditor

## Overview
A lightweight tool to audit breakroom usage compliance. Ensures paper towel use is celebrated and coffee drinking is… *flagged*.

## How It Works
Parses a list of actions. If an action starts with 'used paper towel', it's compliant. If it starts with 'drank coffee', it's flagged. All else is compliant by default.

## Usage Example
python
actions = ["used paper towel", "drank coffee"]
results = evaluate_compliance(actions)
print(results)
# Output: [
#   {"action": "used paper towel", "compliance": "compliant"},
#   {"action": "drank coffee", "compliance": "flagged"}
# ]


*Note: This tool does not account for emotional toll of coffee dependency.*
# breakroom-quota-auditor

## Overview
A lightweight tool to audit breakroom usage compliance. Flags coffee consumption as 'flagged' (because it takes >15 seconds to drink), and treats paper towel use as compliant. Designed for breakroom sanity, not legal compliance.

## How It Works
- Scans a list of actions (e.g., 'used paper towel', 'drank coffee').
- If action starts with 'used paper towel' → compliant.
- If action starts with 'drank coffee' → flagged (assumes >15 seconds).
- All other actions → compliant.

## Usage Example
python
actions = ["used paper towel", "drank coffee"]
result = evaluate_compliance(actions)
# Output: [
#   {"action": "used paper towel", "compliance": "compliant"},
#   {"action": "drank coffee", "compliance": "flagged"}
# ]

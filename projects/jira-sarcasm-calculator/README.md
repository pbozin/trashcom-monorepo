# jira-sarcasm-calculator

## Overview
A tool that turns Jira risk scores into sarcastic, over-the-top verdicts. Designed for teams that believe every task is a masterpiece of chaos.

## How It Works
- Takes an integer risk score (1–100).
- Maps it to a severity tier (Minor → Critical).
- Returns a verdict with the same sarcastic comment for every score: *"This task is clearly a masterpiece of chaos."*
- Rejects booleans (like `True`) and floats—because nothing in software is ever truly *just* a number.

## Usage Example
python
print(get_sarcasm_verdict(10))
# Output: Minor: This task is clearly a masterpiece of chaos.

print(get_sarcasm_verdict(99))
# Output: Critical: This task is clearly a masterpiece of chaos.


⚠️ Don’t use with `True`—it’ll raise a ValueError. And don’t use with floats. That’s not a score. That’s a dream.
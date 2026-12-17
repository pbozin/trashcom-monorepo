# Coffee Cup Cooldown System

## Overview
This system enforces a strict cooldown period between coffee sips to prevent overconsumption and maintain proper hydration.

## Features
- Configurable cooldown periods (default 5 minutes)
- Timestamp-based sip validation
- Proper cooldown reset after each sip
- Edge case handling for various time scenarios

## Usage
python
from main import CoffeeCup

cup = CoffeeCup()
cup.sip(0)  # Returns True - first sip allowed
cup.sip(300)  # Returns True - 5 minutes passed
cup.sip(500)  # Returns False - only 3 minutes passed


## Implementation Details
The system tracks the last sip timestamp and compares it against the current timestamp using the configured cooldown period. If the time difference meets or exceeds the cooldown, the sip is allowed and the timer resets. Otherwise, the sip is denied and the user must wait.

## Testing
Comprehensive tests cover:
- First sip always allowed
- Proper cooldown enforcement
- Edge cases with exact boundaries
- Large time gaps
- Various cooldown periods
- Negative timestamps
- Zero cooldown scenarios

## Warning
Impatient users will be reported to the coffee committee. ☕

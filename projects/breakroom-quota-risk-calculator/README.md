# breakroom-quota-risk-calculator

## Overview
A simple tool that assesses breakroom chaos based on the current hour and user count. It assigns a risk tier and delivers a witty commentary to keep the team in good spirits.

## How It Works
Given the current hour (0-23) and number of users, it evaluates risk using thresholds: under 100 users → Tier 1 (calm), 100–299 → Tier 2 (comfortable), 300–599 → Tier 3 (bustling), 600+ → Tier 4 (full chaos). Each tier comes with a humorous, on-the-spot observation.

## Usage Example
python
hour = 17
user_count = 550
tier, commentary = calculate_risk_tier(hour, user_count)
print(tier)  # Output: Tier 3
print(commentary)  # Output: Peak hours at 17:00. 550 users — the breakroom is bustling, but still under control.

# breakroom-quota-risk-calculator

## Overview
A tool that assigns a risk tier and witty commentary based on the current hour and number of users in the breakroom. Perfect for keeping team morale high while managing real-time chaos.

## How It Works
Given an hour (0–23) and user count, it evaluates the breakroom's activity level. If fewer than 100 users, it's 'Tier 1' — serene. Between 100–300, 'Tier 2' — comfortable. 300–600, 'Tier 3' — bustling. Over 600, 'Tier 4' — full chaos. Each tier comes with a dry, observant commentary.

## Usage Example
python
>>> calculate_risk_tier(17, 550)
('Tier 3', 'Peak hours at 17:00. 550 users — the breakroom is bustling, but still under control.')

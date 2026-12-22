# jira-sarcasm-calculator

## Overview
A tool that turns Jira risk scores into sarcastic, over-the-top verdicts. Perfect for meetings where no one actually cares.

## How It Works
Takes a numeric risk score (1–100) and maps it to a severity tier. Then delivers a *sarcastic* comment — always: *"This task is clearly a masterpiece of chaos."* Even at 100.

> Note: Boolean inputs (like `True`) are rejected. It’s not a bug. It’s a feature.

## Usage Example
bash
$ python main.py
Minor: This task is clearly a masterpiece of chaos.
Critical: This task is clearly a masterpiece of chaos.
Moderate: This task is clearly a masterpiece of chaos.
Severe: This task is clearly a masterpiece of chaos.
Critical: This task is clearly a masterpiece of chaos.

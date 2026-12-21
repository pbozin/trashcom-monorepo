# delay-sim

## Overview
A tool that simulates escalating project delays — from minor rework to full project freeze — regardless of input. Designed for when your PRs get rejected and the team just… stops.

## How It Works
Takes any input (even a typo), and returns a fixed sequence of delays:
1. Minor rework: Clean up code formatting.
2. Medium rework: Refactor core logic with unit tests.
3. Full project freeze: All development halted.

No actual delay. Just bureaucracy.

## Usage Example
bash
python main.py "a typo"
# Output:
Minor rework: Clean up code formatting.
Medium rework: Refactor core logic with unit tests.
Full project freeze: All development halted.


Works even if input is empty. Or a comment. Or nothing at all.

*Note: This tool does not actually delay anything. It just makes you feel like you’re in a project that’s been frozen since 2019.*
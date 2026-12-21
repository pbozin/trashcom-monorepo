# delay-sim

## Overview
A minimalist tool that simulates escalating project delays — from minor rework to full project freeze — regardless of input. Designed for when you've just typed 'a typo' and the entire team is now on vacation.

## How It Works
On any input (or none), `delay-sim` outputs a hardcoded sequence of delays:
- Minor rework: Clean up code formatting.
- Medium rework: Refactor core logic with unit tests.
- Full project freeze: All development halted.

No actual delay. Just bureaucracy.

## Usage Example
bash
python main.py "a typo"
# Output:
Minor rework: Clean up code formatting.
Medium rework: Refactor core logic with unit tests.
Full project freeze: All development halted.


Note: Even if you type 'I love pizza', it still goes full freeze. No exceptions. No grace.

---
*Version: 1.0.0 (bureaucracy stable)*
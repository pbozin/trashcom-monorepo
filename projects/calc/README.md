# calc

## Overview
A minimal, battle-tested calculator with four operations: add, subtract, multiply, and divide. Zero fluff. Zero excuses. Just math.

## How It Works
- `add`, `subtract`, `multiply` perform basic arithmetic.
- `divide` returns a float unless `b` is zero, in which case it raises `ValueError` with a polite but firm message.

## Usage Example
python
>>> add(2, 3)
5
>>> divide(6, 2)
3.0
>>> divide(5, 0)
ValueError: Cannot divide by zero

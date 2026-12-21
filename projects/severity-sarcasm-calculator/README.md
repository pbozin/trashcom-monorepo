# severity-sarcasm-calculator

## Overview
A tool that assigns bureaucratic severity labels to software inputs. It turns 'feature' into 'trivial' and 'bug' into 'mildly concerning' — because nothing says 'urgent' like a well-placed pun.

## How It Works
- Input string is normalized to lowercase and stripped.
- 'feature' → 'trivial'
- 'bug' → 'mildly concerning'
- Everything else → 'unknown'

It's not about severity. It's about *tone*. And tone, my friends, is everything.

## Usage Example
bash
python main.py
# Output:
trivial
mildly concerning


Use responsibly. Do not apply to PRs. Do not apply to people.
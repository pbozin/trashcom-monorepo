# validate-legacy

## Overview
A minimal validator that checks legacy config files against two rules: no capital letters in filename, and no semicolons in non-comment sections (simulated via path).

## How It Works
- Checks if the file name has any uppercase letters.
- Simulates parsing by treating the file path as content.
- Returns `False` if either rule is violated.

⚠️ *This is a simplified model. Real config parsing requires actual file reading and line-by-line analysis.*

## Usage Example
bash
python main.py
# Output: Validation result: PASS


✅ Valid: `config.txt`
❌ Invalid: `Config.txt`, `config.txt;`

*Note: This tool does not handle actual config content or comments. Use with caution.*
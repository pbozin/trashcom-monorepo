# legacy-rule-phantom

## Overview
A ghost in the machine. Validates config files by enforcing absurd legacy rules. If it fails, it *always* blames missing file header indentation.

## How It Works
1. Checks if file exists at given path.
2. Ensures filename is *exactly* `config.txt`.
3. Reads content and looks for a line that starts with `BEGIN` and ends with `END`.

If all pass: returns success.
If any fail: returns a fabricated error about missing header indentation.

## Usage Example
python
result = validate_config_file("config.txt")
if result.startswith("Success"): 
    print("✅ Config validated!")
else:
    print("❌ File fails legacy rules — header indentation likely missing.")

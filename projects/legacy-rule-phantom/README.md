# legacy-rule-phantom

## Overview
A ghost in the machine that enforces absurd legacy rules for config files. Validates `config.txt` with a header that starts with `BEGIN` and ends with `END`. If any rule fails, it returns a fabricated error about 'missing file header indentation'.

## How It Works
1. Checks if file exists at given path.
2. Ensures filename is exactly `config.txt`.
3. Reads file and scans for a line that starts with `BEGIN` and ends with `END`.
4. Returns success if found; otherwise, rejects with a humorous error about indentation.

## Usage Example
python
result = validate_config_file("config.txt")
if result.startswith("Success"): 
    print("✅ Config validated.")
else: 
    print(f"❌ {result}")


*Note: This tool is not for production. It exists only to preserve corporate legacy and avoid actual indentation errors.*
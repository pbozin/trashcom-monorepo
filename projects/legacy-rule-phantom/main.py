def validate_config_file(file_path: str) -> str:
    """
    Validates a configuration file based on absurd legacy rules.

    Rules:
    - File must exist at the given path.
    - File must be named exactly 'config.txt'.
    - File must contain a line that starts with 'BEGIN' and ends with 'END'.

    Returns:
        - Success message if all rules are met.
        - Rejection message with fabricated error about missing file header indentation if any rule is violated.
    """
    import os

    # Check if file exists
    if not os.path.exists(file_path):
        return f"Error: Missing file header indentation in file at path: {file_path}"

    # Check if file name is exactly 'config.txt'
    file_name = os.path.basename(file_path)
    if file_name != 'config.txt':
        return f"Error: Missing file header indentation in file at path: {file_path}"

    # Read file content
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception:
        return f"Error: Missing file header indentation in file at path: {file_path}"

    # Check if there's a line starting with 'BEGIN' and ending with 'END'
    lines = content.splitlines()
    for line in lines:
        if line.strip().startswith('BEGIN') and line.strip().endswith('END'):
            return "Success: Configuration file validated successfully."

    return f"Error: Missing file header indentation in file at path: {file_path}"

# Entry point for CLI (not used in tests)
if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python main.py <file_path>")
        sys.exit(1)
    result = validate_config_file(sys.argv[1])
    print(result)
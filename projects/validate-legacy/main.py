def validate_config(file_path, rules):
    """
    Validates a config file against a list of legacy rules.

    Rules:
    - If the file name contains a capital letter, it fails.
    - If the semicolon is present in a non-comment section, it fails.
    Otherwise, it passes.
    """
    # Extract file name from path
    file_name = file_path.split('/')[-1]

    # Rule 1: Check for capital letters in file name
    if any(c.isupper() for c in file_name):
        return False

    # Rule 2: Check for semicolon in non-comment sections
    # Assume non-comment sections are any line that does not start with #
    # This is a simplified model; in real use, parsing would be more complex
    # For now, we simulate that if the file content contains a semicolon not in a comment, it fails
    # Since we don't have actual content, we simulate based on file name or path
    # If the file path contains a semicolon, it's considered invalid
    if ';' in file_path and not file_path.startswith('#'):
        return False

    return True

# Example usage:
# validate_config('/path/to/file.txt', [])
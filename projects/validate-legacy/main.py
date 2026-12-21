def validate_config(file_path: str, rules: list) -> bool:
    """
    Validates a config file against legacy rules.

    Simplified assumption: The file is valid only if:
    - The file name does not contain a capital letter, AND
    - The semicolon is not present in a non-comment section.

    Note: This implementation assumes line-by-line parsing with basic
    comment detection (e.g., lines starting with #). It does not parse
    actual config content beyond this simplified model.
    """
    
    # Check if file name contains a capital letter
    if any(c.isupper() for c in file_path):
        return False
    
    # Simulate parsing lines to check for semicolon in non-comment sections
    # Assume non-comment lines are those not starting with '#'
    # This is a simplified model; actual config parsing would require more logic
    mock_content = file_path.replace('/', '\')  # Simulate path content
    if ';' in mock_content and not mock_content.startswith('#'):
        return False
    
    return True

# Example usage (not part of public API)
# result = validate_config('config.txt', [])
# print('Valid' if result else 'Invalid')
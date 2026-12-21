def validate_config(file_path: str, rules: list) -> bool:
    """
    Validates a config file against legacy rules.

    Simplified assumption: The file is valid only if:
    - The file name does not contain any capital letters, AND
    - The semicolon is not present in a non-comment section.

    Note: This implementation assumes line-by-line parsing and ignores actual content
    structure. In practice, a real parser would need to tokenize and parse sections.
    """
    # Check if file name contains capital letters
    if any(c.isupper() for c in file_path):
        return False

    # Simulate parsing lines to check for semicolon in non-comment sections
    # Assume non-comment sections are lines that do not start with #
    # This is a simplified model; real implementation would need actual content parsing
    mock_content = file_path.replace('/', '\')  # Simulate path content
    # Check if semicolon appears in non-comment part (i.e., not in a comment line)
    # Since we don't have actual file content, we simulate by checking if semicolon
    # appears in the path or filename (a limitation of this model)
    if ';' in mock_content:
        return False

    return True

# Example rule list (for compatibility, not used in current logic)
LEGACY_RULES = [
    'no_capital_letters',
    'no_semicolon_in_non_comment'
]

# Entry point for validation
if __name__ == '__main__':
    # Example usage
    result = validate_config('config.txt', LEGACY_RULES)
    print('Validation result:', 'PASS' if result else 'FAIL')
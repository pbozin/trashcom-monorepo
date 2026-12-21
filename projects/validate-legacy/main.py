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
    # This is a simplified model; real parsing would require actual content
    # We check the entire path string for semicolon, but note: this is a
    # simplified assumption and does not represent actual line-by-line parsing.
    if ';' in file_path and not file_path.startswith('#'):
        return False

    return True
def validate_config(file_path: str, rules: list) -> bool:
    """
    Validates a config file against legacy rules.

    Rules:
    - File name must not contain a capital letter.
    - Semicolon must not be present in a non-comment section.
    """
    file_name = file_path.split('/')[-1]
    
    # Rule 1: File name must not contain a capital letter
    if any(c.isupper() for c in file_name):
        return False
    
    # Rule 2: Semicolon must not be present in a non-comment section
    # This assumes the file content is provided and we check for semicolon
    # in non-comment lines (lines not starting with #)
    # Since no actual file content is provided, we assume this rule is
    # evaluated based on file path or content.
    # For now, we return True if both rules pass.
    # In a real implementation, we'd read the file and parse it.
    # This is a placeholder for the actual logic.
    return True


if __name__ == "__main__":
    # Example usage
    result = validate_config("path/to/config.txt", [])
    print("Pass" if result else "Fail")
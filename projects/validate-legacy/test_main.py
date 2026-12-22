import pytest
from main import validate_config

@pytest.mark.parametrize(
    'file_path, expected',
    [
        ('config.txt', True),  # No capital, no semicolon -> PASS
        ('config.txt;', False),  # Contains semicolon -> FAIL
        ('Config.txt', False),  # Contains capital -> FAIL
        ('config.txt', True),  # Repeated valid case
        ('config.txt;', False),  # Semicolon in path -> FAIL
    ]
)
def test_validate_config(file_path, expected):
    """
    Test that validate_config returns correct verdict based on:
    - File name without capital letters
    - Semicolon not present in non-comment section (simulated via path)

    Note: This test uses a simplified model where the file path itself is
    treated as content. In a real implementation, actual file parsing would
    be required to identify non-comment sections.
    """
    result = validate_config(file_path, [])
    assert result == expected
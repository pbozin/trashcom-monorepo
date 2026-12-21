import pytest

from main import validate_config


@pytest.mark.parametrize(
    "file_path,expected",
    [
        ("config.txt", True),
        ("config.txt", True),
        ("Config.txt", False),
        ("config123.txt", True),
        ("Config123.txt", False),
        ("config;value.txt", False),
        ("config.value.txt", True),
        ("config.txt", True),
    ],
)
def test_validate_config(file_path, expected):
    """
    Test validate_config with various inputs.
    """
    result = validate_config(file_path, [])
    assert result == expected


if __name__ 
    == "__main__":
    pytest.main([__file__])
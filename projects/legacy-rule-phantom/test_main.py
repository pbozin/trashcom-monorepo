import pytest
from main import validate_config_file
import os

@pytest.mark.parametrize("file_path,expected", [
    ("config.txt", "Success: Configuration file validated successfully."),
    ("config.txt", "Success: Configuration file validated successfully."),
    ("non_config.txt", "Error: Missing file header indentation in file at path: non_config.txt"),
    ("config.txt", "Error: Missing file header indentation in file at path: config.txt"),
    ("missing_file.txt", "Error: Missing file header indentation in file at path: missing_file.txt"),
])
def test_validate_config_file(file_path, expected):
    # Mock file content to ensure BEGIN...END line exists
    if file_path == "config.txt":
        # Create a mock file with BEGIN...END
        with open(file_path, 'w') as f:
            f.write("BEGIN some content END\n")
    else:
        # Ensure file doesn't exist or doesn't match name
        if file_path != "missing_file.txt":
            with open(file_path, 'w') as f:
                f.write("some content\n")
    result = validate_config_file(file_path)
    assert result == expected

    # Cleanup
    if file_path == "config.txt":
        os.remove(file_path)

# Test with non-existent file
@pytest.mark.parametrize("file_path,expected", [
    ("nonexistent.txt", "Error: Missing file header indentation in file at path: nonexistent.txt"),
])
def test_nonexistent_file(file_path, expected):
    result = validate_config_file(file_path)
    assert result == expected

# Test with file that has no BEGIN...END
@pytest.mark.parametrize("file_path,expected", [
    ("config.txt", "Error: Missing file header indentation in file at path: config.txt"),
])
def test_no_begin_end(file_path, expected):
    with open(file_path, 'w') as f:
        f.write("some content\n")
    result = validate_config_file(file_path)
    assert result == expected

    # Cleanup
    os.remove(file_path)

# Test with file that has BEGIN...END but not ending with END
@pytest.mark.parametrize("file_path,expected", [
    ("config.txt", "Error: Missing file header indentation in file at path: config.txt"),
])
def test_begin_no_end(file_path, expected):
    with open(file_path, 'w') as f:
        f.write("BEGIN content\n")
    result = validate_config_file(file_path)
    assert result == expected

    # Cleanup
    os.remove(file_path)

# Test with file that has BEGIN...END but not starting with BEGIN
@pytest.mark.parametrize("file_path,expected", [
    ("config.txt", "Error: Missing file header indentation in file at path: config.txt"),
])
def test_end_no_begin(file_path, expected):
    with open(file_path, 'w') as f:
        f.write("content END\n")
    result = validate_config_file(file_path)
    assert result == expected

    # Cleanup
    os.remove(file_path)
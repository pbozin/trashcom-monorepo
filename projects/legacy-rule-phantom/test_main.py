import pytest
from main import validate_config_file
import os

@pytest.mark.parametrize("file_path,expected", [
    ("config.txt", "Success: Configuration file validated successfully."),
    ("non_config.txt", "Error: Missing file header indentation in file at path: non_config.txt"),
    ("missing_file.txt", "Error: Missing file header indentation in file at path: missing_file.txt"),
])
def test_validate_config_file(file_path, expected):
    # Setup: create or ensure file with correct content
    if file_path == "config.txt":
        with open(file_path, 'w') as f:
            f.write("BEGIN some content END\n")
    elif file_path == "non_config.txt":
        with open(file_path, 'w') as f:
            f.write("some content\n")
    else:
        # Ensure missing_file.txt doesn't exist
        if not os.path.exists(file_path):
            pass  # Already not present
    
    result = validate_config_file(file_path)
    assert result == expected
    
    # Cleanup
    if file_path == "config.txt" or file_path == "non_config.txt":
        os.remove(file_path)

# Test with file that has no BEGIN...END
@pytest.mark.parametrize("file_path,expected", [
    ("config.txt", "Error: Missing file header indentation in file at path: config.txt"),
])
def test_no_begin_end(file_path, expected):
    with open(file_path, 'w') as f:
        f.write("some content\n")
    result = validate_config_file(file_path)
    assert result == expected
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
    os.remove(file_path)
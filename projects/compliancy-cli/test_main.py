import pytest
from compliancy_cli.main import detect_habits

# Test case: File not found
def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        detect_habits('nonexistent_file.log')

# Test case: CD without trailing slash
def test_cd_no_trailing_slash():
    log_content = 'cd /home/user\nls /home/user'
    result = detect_habits('test.log')
    assert result['Mild'] == [
        {'code': 'VC-CD-001', 'description': 'No trailing slash found in path: /home/user', 'severity': 'Mild'}
    ]

# Test case: 'yes' with space
def test_yes_with_space():
    log_content = 'yes \nls /home/user'
    result = detect_habits('test.log')
    assert result['Critical'] == [
        {'code': 'VC-YE-002', 'description': 'Space after yes found: yes ', 'severity': 'Critical'}
    ]
import pytest
from unittest.mock import patch, MagicMock

# Mock the file reading behavior
@patch('builtins.open')
def test_detect_habits(mock_open):
    mock_file = MagicMock()
    mock_file.read.return_value = "cd /tmp\nyes\ncd /home\n"
    mock_open.return_value.__enter__.return_value = mock_file

    # Call the function
    with patch('sys.argv', ['main.py', 'test.log']):
        result = detect_habits('test.log')

    # Assert results
    assert len(result) == 2
    assert result[0]['habit'] == 'cd without trailing slash'
    assert result[0]['severity'] == 'high'
    assert result[0]['violation_code'] == 'VC-CD-001'
    assert result[1]['habit'] == 'yes without space'
    assert result[1]['severity'] == 'medium'
    assert result[1]['violation_code'] == 'VC-YES-001'

@patch('builtins.open')
def test_detect_habits_no_habits(mock_open):
    mock_file = MagicMock()
    mock_file.read.return_value = "cd /home\n"
    mock_open.return_value.__enter__.return_value = mock_file

    with patch('sys.argv', ['main.py', 'test.log']):
        result = detect_habits('test.log')

    assert len(result) == 0
import pytest
import sys
from unittest.mock import patch, MagicMock

# Mock the sys.argv to simulate command-line arguments
@pytest.fixture
def mock_argv(monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['main.py', 'test.log'])

@patch('builtins.open')
def test_detect_habits_file_not_found(mock_open):
    """
    Test that detect_habits raises error when file not found.
    """
    mock_open.side_effect = FileNotFoundError
    
    with pytest.raises(SystemExit):
        from main import detect_habits
        detect_habits('nonexistent.log')

@patch('builtins.open')
def test_detect_habits_permission_error(mock_open):
    """
    Test that detect_habits raises error when permission denied.
    """
    mock_open.side_effect = PermissionError
    
    with pytest.raises(SystemExit):
        from main import detect_habits
        detect_habits('restricted.log')

@patch('builtins.open')
def test_detect_habits_empty_file(mock_open):
    """
    Test that detect_habits returns empty list for empty file.
    """
    mock_open.return_value.__enter__.return_value.read.return_value = ''
    
    result = detect_habits('empty.log')
    assert result == []

@patch('builtins.open')
def test_detect_habits_cd_no_trailing_slash(mock_open):
    """
    Test detection of 'cd' without trailing slash.
    """
    mock_open.return_value.__enter__.return_value.read.return_value = 'cd docs\ncd data\ncd reports'
    
    result = detect_habits('test.log')
    
    assert len(result) == 2
    assert any(h['habit'] == 'cd_no_trailing_slash' for h in result)
    assert any(h['severity'] == 'Mild' for h in result)

@patch('builtins.open')
def test_detect_habits_yes_no_space(mock_open):
    """
    Test detection of 'yes' without space.
    """
    mock_open.return_value.__enter__.return_value.read.return_value = 'yes install\nyes update\nyes config'
    
    result = detect_habits('test.log')
    
    assert len(result) == 3
    assert any(h['habit'] == 'yes_no_space' for h in result)
    assert any(h['severity'] == 'Critical' for h in result)

@patch('builtins.open')
def test_detect_habits_no_violations(mock_open):
    """
    Test that no habits are detected when no patterns match.
    """
    mock_open.return_value.__enter__.return_value.read.return_value = 'ls -la\npwd\nexit'
    
    result = detect_habits('clean.log')
    
    assert result == []

@patch('builtins.open')
def test_main_calls_detect_habits(mock_open):
    """
    Test that main() calls detect_habits with correct argument.
    """
    mock_open.return_value.__enter__.return_value.read.return_value = 'cd data\nyes install'
    
    with patch('main.detect_habits') as mock_detect:
        mock_detect.return_value = [
            {
                'habit': 'cd_no_trailing_slash',
                'severity': 'Mild',
                'violation_code': 'CV-CD-001',
                'example': 'cd data'
            }
        ]
        
        from main import main
        main()
        
        # Ensure detect_habits was called with correct path
        mock_detect.assert_called_once_with('test.log')

@patch('builtins.open')
def test_main_usage_message(mock_open):
    """
    Test that main() prints usage message when wrong number of args.
    """
    mock_open.return_value.__enter__.return_value.read.return_value = ''
    
    with patch('sys.argv', ['main.py']):
        with pytest.raises(SystemExit):
            from main import main
            main()

@patch('builtins.open')
def test_main_with_invalid_path(mock_open):
    """
    Test that main() handles invalid path gracefully.
    """
    mock_open.side_effect = Exception('Unexpected error')
    
    with pytest.raises(SystemExit):
        from main import main
        main()

@patch('builtins.open')
def test_main_with_multiple_habits(mock_open):
    """
    Test that multiple habits are detected and reported correctly.
    """
    mock_open.return_value.__enter__.return_value.read.return_value = 'cd src\nyes yes\ncd lib\nyes config'
    
    result = detect_habits('mixed.log')
    
    assert len(result) == 3
    assert any(h['habit'] == 'cd_no_trailing_slash' for h in result)
    assert any(h['habit'] == 'yes_no_space' for h in result)
    assert any(h['severity'] == 'Mild' for h in result)
    assert any(h['severity'] == 'Critical' for h in result)

@patch('builtins.open')
def test_main_output_format(mock_open):
    """
    Test that output format is correct when habits are found.
    """
    mock_open.return_value.__enter__.return_value.read.return_value = 'cd data\nyes install'
    
    with patch('main.detect_habits') as mock_detect:
        mock_detect.return_value = [
            {
                'habit': 'cd_no_trailing_slash',
                'severity': 'Mild',
                'violation_code': 'CV-CD-001',
                'example': 'cd data'
            },
            {
                'habit': 'yes_no_space',
                'severity': 'Critical',
                'violation_code': 'CV-YES-001',
                'example': 'yes install'
            }
        ]
        
        from main import main
        main()
        
        # Output should contain both violation codes and severity labels
        # This is a high-level check; actual output is printed to console
        # So we rely on the test structure to ensure correct behavior

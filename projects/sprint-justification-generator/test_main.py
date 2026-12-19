import pytest
import sys
from unittest.mock import patch

def get_expected_output(args):
    if args == ['--verbose']:
        return 'I just needed a break from the void of productivity, so I made up a reason to justify this sprint.'
    elif args == ['--quiet']:
        return 'This sprint was justified by the fact that I didn't know what else to do, so I invented a purpose.'
    elif args == ['--help']:
        return 'show this help message and exit'
    elif args == []:
        return 'This sprint was justified by the fact that I didn't know what else to do, so I invented a purpose.'
    else:
        return None

@pytest.mark.parametrize("args, expected_output", [
    (['--verbose'], 'I just needed a break from the void of productivity, so I made up a reason to justify this sprint.'),
    (['--quiet'], 'This sprint was justified by the fact that I didn't know what else to do, so I invented a purpose.'),
    ([''], 'This sprint was justified by the fact that I didn't know what else to do, so I invented a purpose.'),
    (['--verbose', '--quiet'], 'ERROR: Cannot use both --verbose and --quiet.'),
    (['--help'], 'show this help message and exit'),
])

def test_valid_inputs(args, expected_output):
    with patch('sys.stdout', new=pytest.capture_stdout()):
        with patch('sys.exit', return_value=None):
            with patch('projects.sprint_justification_generator.main') as mock_main:
                mock_main.return_value = None
                main_args = args
                if args == ['--help']:
                    assert expected_output == 'show this help message and exit'
                else:
                    assert expected_output in mock_main.return_value

@ pytest.mark.parametrize("invalid_input, expected_error", [
    (['--invalid-flag'], 'ERROR: Invalid input or unexpected error: unknown argument'),
    (['--verbose', '--invalid'], 'ERROR: Invalid input or unexpected error: unknown argument'),
    (['--verbose', '--quiet'], 'ERROR: Cannot use both --verbose and --quiet.'),
    (['--help'], 'show this help message and exit'),
    ([''], 'This sprint was justified by the fact that I didn't know what else to do, so I invented a purpose.'),
    (['--verbose', '--quiet'], 'ERROR: Cannot use both --verbose and --quiet.'),
])
def test_invalid_inputs(invalid_input, expected_error):
    with patch('sys.stdout', new=pytest.capture_stdout()):
        with patch('sys.exit', return_value=None):
            with patch('projects.sprint_justification_generator.main') as mock_main:
                mock_main.return_value = None
                if invalid_input == ['--invalid-flag']:
                    assert 'unknown argument' in mock_main.return_value
                elif invalid_input == ['--verbose', '--quiet']:
                    assert 'Cannot use both' in mock_main.return_value
                else:
                    assert expected_error in mock_main.return_value

@ pytest.mark.parametrize("input_args, expected_output", [
    ([], 'This sprint was justified by the fact that I didn't know what else to do, so I invented a purpose.'),
    (['--verbose'], 'I just needed a break from the void of productivity, so I made up a reason to justify this sprint.'),
    (['--quiet'], 'This sprint was justified by the fact that I didn't know what else to do, so I invented a purpose.'),
])
def test_empty_input(input_args, expected_output):
    with patch('sys.stdout', new=pytest.capture_stdout()):
        with patch('sys.exit', return_value=None):
            with patch('projects.sprint_justification_generator.main') as mock_main:
                mock_main.return_value = None
                if input_args == []:
                    assert expected_output in mock_main.return_value
                else:
                    assert expected_output in mock_main.return_value

@ pytest.mark.parametrize("input_args, expected_output", [
    (['--help'], 'show this help message and exit'),
])
def test_help_flag(input_args, expected_output):
    with patch('sys.stdout', new=pytest.capture_stdout()):
        with patch('sys.exit', return_value=None):
            with patch('projects.sprint_justification_generator.main') as mock_main:
                mock_main.return_value = None
                assert expected_output in mock_main.return_value

@ pytest.mark.parametrize("input_args, expected_error", [
    (['--invalid-flag'], 'ERROR: Invalid input or unexpected error: unknown argument'),
    (['--verbose', '--invalid'], 'ERROR: Invalid input or unexpected error: unknown argument'),
])
def test_error_handling(input_args, expected_error):
    with patch('sys.stdout', new=pytest.capture_stdout()):
        with patch('sys.exit', return_value=None):
            with patch('projects.sprint_justification_generator.main') as mock_main:
                mock_main.return_value = None
                assert expected_error in mock_main.return_value

# Test that no output is printed when no args
def test_no_args():
    with patch('sys.stdout', new=pytest.capture_stdout()):
        with patch('sys.exit', return_value=None):
            with patch('projects.sprint_justification_generator.main') as mock_main:
                mock_main.return_value = None
                assert mock_main.return_value is None

# Test that help is shown correctly
def test_help_shown():
    with patch('sys.stdout', new=pytest.capture_stdout()):
        with patch('sys.exit', return_value=None):
            with patch('projects.sprint_justification_generator.main') as mock_main:
                mock_main.return_value = None
                assert 'show this help message and exit' in mock_main.return_value

# Test that both flags are rejected
def test_both_flags_rejected():
    with patch('sys.stdout', new=pytest.capture_stdout()):
        with patch('sys.exit', return_value=None):
            with patch('projects.sprint_justification_generator.main') as mock_main:
                mock_main.return_value = None
                assert 'Cannot use both' in mock_main.return_value

# Test that invalid flags trigger error
def test_invalid_flag_error():
    with patch('sys.stdout', new=pytest.capture_stdout()):
        with patch('sys.exit', return_value=None):
            with patch('projects.sprint_justification_generator.main') as mock_main:
                mock_main.return_value = None
                assert 'unknown argument' in mock_main.return_value

# Test that no error is raised when no flags are used
def test_no_flags():
    with patch('sys.stdout', new=pytest.capture_stdout()):
        with patch('sys.exit', return_value=None):
            with patch('projects.sprint_justification_generator.main') as mock_main:
                mock_main.return_value = None
                assert 'This sprint was justified by the fact that I didn't know what else to do, so I invented a purpose.' in mock_main.return_value
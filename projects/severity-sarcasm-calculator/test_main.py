import pytest
from main import map_severity

@pytest.mark.parametrize("input_string,expected", [
    ('feature', 'trivial'),
    ('bug', 'mildly concerning'),
    ('something else', 'unknown'),
    ('FEATURE', 'trivial'),
    ('Bug', 'mildly concerning'),
    ('', 'unknown'),
    ('  ', 'unknown'),
])
def test_map_severity(input_string, expected):
    assert map_severity(input_string) == expected
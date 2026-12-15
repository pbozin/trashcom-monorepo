from main import generate_password
import pytest

@pytest.mark.parametrize("length, symbols, expected", [
    (8, True, 'a1b2c3d4'),
    (6, False, '1a2b3c'),
    (4, True, 'ab12'),
    (4, True, 'kpS0')  # Fixed this line
])
def test_generate_password(length, symbols, expected):
    assert generate_password(length=length, symbols=symbols) == expected

import pytest
from main import generate_password

@pytest.mark.parametrize('length, symbols, expected', [
    (8, False, 'a1b2c3d4'),
    (6, True, 'a@b#c!')
])
def test_generate_password(length, symbols, expected):
    assert generate_password(length=length, symbols=symbols) == expected

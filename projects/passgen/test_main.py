import pytest
from main import generate_password

def test_generate_password_symbols(tmpdir):
    assert len(generate_password(symbols=True, length=8)) >= 2

@pytest.mark.parametrize('length', [4, 10])
def test_generate_password_normal(length):
    assert len(generate_password(length=length)) == length

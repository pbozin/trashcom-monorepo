import pytest
from main import generate_buzzword

@pytest.mark.parametrize('length', [10, 20, 30])
def test_generate_buzzword(length):
    buzzword = generate_buzzword(length)
    assert len(buzzword) == length
    assert all(char in ascii_letters + digits for char in buzzword)

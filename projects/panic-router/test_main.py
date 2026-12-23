import pytest
from main import generate_blame_cascade

@pytest.mark.parametrize("name,delay,expected", [
    ('Alice', 2.0, [
        {'level': 'calm', 'blame': 'Alice (initial review)', 'panic': 0, 'timestamp': 0},
        {'level': 'mild', 'blame': 'Alice (blame level 1) -> Alice (blame level 1)', 'panic': 1, 'timestamp': 2},
        {'level': 'moderate', 'blame': 'Alice (blame level 2) -> Alice (blame level 2)', 'panic': 2, 'timestamp': 4},
        {'level': 'severe', 'blame': 'Alice (blame level 3) -> Alice (blame level 3)', 'panic': 3, 'timestamp': 6},
        {'level': 'apocalyptic', 'blame': 'Alice (blame level 4) -> Alice (blame level 4)', 'panic': 4, 'timestamp': 8}
    ]),
    ('Bob', 1.0, [
        {'level': 'calm', 'blame': 'Bob (initial review)', 'panic': 0, 'timestamp': 0},
        {'level': 'mild', 'blame': 'Bob (blame level 1) -> Bob (blame level 1)', 'panic': 1, 'timestamp': 1},
        {'level': 'moderate', 'blame': 'Bob (blame level 2) -> Bob (blame level 2)', 'panic': 2, 'timestamp': 2},
        {'level': 'severe', 'blame': 'Bob (blame level 3) -> Bob (blame level 3)', 'panic': 3, 'timestamp': 3},
        {'level': 'apocalyptic', 'blame': 'Bob (blame level 4) -> Bob (blame level 4)', 'panic': 4, 'timestamp': 4}
    ]),
])
def test_generate_blame_cascade(name, delay, expected):
    result = generate_blame_cascade(name, delay)
    assert result == expected

@pytest.mark.parametrize("name,delay", [
    ('Charlie', 0),
    ('Diana', -1.5),
])
def test_generate_blame_cascade_invalid_input(name, delay):
    with pytest.raises(ValueError, match="Delay must be positive."): 
        generate_blame_cascade(name, delay)
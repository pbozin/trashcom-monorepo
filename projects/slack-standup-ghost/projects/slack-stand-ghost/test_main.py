import pytest
from main import select_ghost_and_excuse

@pytest.mark.parametrize("team,expected", [
    (['alice', 'bob'], '🚫 **ghost**: alice - in a meeting with the void'),
    (['alice', 'bob'], '🚫 **ghost**: bob - debugging a ghost loop'),
    (['alice', 'bob'], '🚫 **ghost**: alice - on a cosmic llama ride'),
    (['alice', 'bob'], '🚫 **ghost**: bob - solving the equation of nothingness'),
    (['alice', 'bob'], '🚫 **ghost**: alice - in a deep existential conversation with a tree'),
    (['alice', 'bob'], '🚫 **ghost**: bob - troubleshooting the universe'),
    (['alice', 'bob'], '🚫 **ghost**: alice - lost in a library of infinite books'),
    (['alice', 'bob'], '🚫 **ghost**: bob - conducting a ritual in the basement of time'),
    (['alice', 'bob'], '🚫 **ghost**: alice - writing a poem about silence'),
    (['alice', 'bob'], '🚫 **ghost**: bob - hiding from the void'),
    (['alice', 'bob'], '🚫 **ghost**: alice - in a conference with the moon'),
    (['alice', 'bob'], '🚫 **ghost**: bob - exploring the dimensions of absence'),
    (['alice', 'bob'], '🚫 **ghost**: alice - tending to a garden of shadows'),
    (['alice', 'bob'], '🚫 **ghost**: bob - on a mission to find the origin of zero'),
    (['alice', 'bob'], '🚫 **ghost**: alice - synchronized with the hum of the cosmos')
])
def test_select_ghost_and_excuse(team, expected):
    result = select_ghost_and_excuse(team)
    assert result == expected

@pytest.mark.parametrize("team", [[], ['only_one']])
def test_invalid_team(team):
    with pytest.raises(ValueError):
        select_ghost_and_excuse(team)

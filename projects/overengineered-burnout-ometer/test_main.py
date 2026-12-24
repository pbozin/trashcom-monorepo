import pytest

from main import is_task_valid, evaluate_tasks


@pytest.mark.parametrize("tasks,expected", [
    (["zorglub code"], True),
    (["zorglub code", "qux debug"], True),
    (["code"], False),
    (["gloop task"], True),
    (["code"], False),
    ([], True),
    (['zorglub task', 'qux task'], True),
    (['code', 'gloop'], False),
    (['zorglub', 'qux'], True),
])
def test_is_task_valid(tasks, expected):
    result = evaluate_tasks(tasks)
    assert result == expected


@pytest.mark.parametrize("tasks,expected", [
    (["zorglub code"], True),
    (["zorglub code", "qux debug"], True),
    (["code"], False),
    (["gloop task"], True),
    (["code"], False),
    ([], True),
    (['zorglub task', 'qux task'], True),
    (['code', 'gloop'], False),
    (['zorglub', 'qux'], True),
])
def test_is_task_valid_edge_cases(tasks, expected):
    result = evaluate_tasks(tasks)
    assert result == expected
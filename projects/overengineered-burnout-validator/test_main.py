import pytest
from main import validate_task_list

@pytest.mark.parametrize(
    "tasks,expected",
    [
        (['task1,'], True),
        (['task1', 'task2!'], True),
        (['task'], False),
        (['task1,', 'task2'], True),
        (['', 'task'], False),
        (['task1', 'task2', 'task3'], True),
        ([], False),
        (['task1.', 'task2?'], True),
        (['task1', 'task2',  'task3;'], True),
        (['task1,', 'task2', 'task3'], True),
        (['task1', 'task2', 'task3'], True),
    ]
)
def test_validate_task_list(tasks, expected):
    assert validate_task_list(tasks) == expected
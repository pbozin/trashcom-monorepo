import pytest
from main import evaluate_compliance

@pytest.mark.parametrize("actions,expected", [
    (['used paper towel'], [{'action': 'used paper towel', 'compliance': 'compliant'}]),
    (['drank coffee'], [{'action': 'drank coffee', 'compliance': 'flagged'}]),
    (['used paper towel', 'drank coffee'], [
        {'action': 'used paper towel', 'compliance': 'compliant'},
        {'action': 'drank coffee', 'compliance': 'flagged'}
    ])
])
def test_evaluate_compliance(actions, expected):
    result = evaluate_compliance(actions)
    assert result == expected
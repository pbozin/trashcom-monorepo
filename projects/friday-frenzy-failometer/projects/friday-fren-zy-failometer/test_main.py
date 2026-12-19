import pytest
import main

def test_generate_failure_scenario():
    scenario = main.generate_failure_scenario()
    assert scenario.isupper()
    assert '!' in scenario
    assert any(word in scenario for word in ['COFFEE', 'VOLCANO', 'FROST', 'PANDA', 'SNAKE', 'DRAGON', 'ICEBERG', 'CAT', 'JELLY', 'MATH'])
    assert len(scenario) > 20

if __name__ == '__main__':
    test_generate_failure_scenario()
import pytest
from main import calculate_wasted_hours

def test_calculate_wasted_hours():
    assert abs(calculate_wasted_hours([30, 45, 60]) - 2.25) < 1e-6
    assert abs(calculate_wasted_hours([0, 0, 0]) - 0.00) < 1e-6
    assert abs(calculate_wasted_hours([120, 90]) - 3.25) < 1e-6

def test_calculate_wasted_hours_edge_cases():
    assert calculate_wasted_hours([]) == 0.00
    assert calculate_wasted_hours([1]) == 0.02
    assert calculate_wasted_hours([60]) == 1.00
    assert calculate_wasted_hours([15, 30, 45]) == 1.75
    assert calculate_wasted_hours([240, 180]) == 7.00
    assert calculate_wasted_hours([5, 10, 15, 20]) == 0.75
    assert calculate_wasted_hours([90, 90, 90]) == 4.50
    assert calculate_wasted_hours([1, 2, 3, 4, 5]) == 0.50
    assert calculate_wasted_hours([360]) == 6.00
    assert calculate_wasted_hours([75, 105]) == 3.00
    assert calculate_wasted_hours([0, 1, 2]) == 0.05
    assert calculate_wasted_hours([100, 200, 300]) == 10.00
    assert calculate_wasted_hours([10, 10, 10, 10, 10]) == 0.50
    assert calculate_wasted_hours([59, 59]) == 0.25
    assert calculate_wasted_hours([60, 60, 60, 60]) == 12.00
    assert calculate_wasted_hours([119, 119]) == 4.32
    assert calculate_wasted_hours([120, 120]) == 4.00
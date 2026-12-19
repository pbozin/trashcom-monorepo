def test_calculate_wasted_hours():
    # Test case: empty list
    assert calculate_wasted_hours([]) == 0.0

    # Test case: single meeting of 60 minutes
    assert calculate_wasted_hours([60]) == 1.0

    # Test case: multiple meetings totaling 120 minutes
    assert calculate_wasted_hours([30, 60, 30]) == 2.0
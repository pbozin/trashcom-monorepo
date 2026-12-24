import pytest
from main import generate_jargon

@pytest.mark.parametrize("input_sentence,expected_output", [
    ("we need to improve the performance of our system", "we at the executive leadership team require immediate prioritization in our operational roadmap to optimize the KPIs of our platform"),
    ("the data is critical", "the information asset is hereby pivotal"),
    ("a solution is required", "an emergent initiative is hereby required"),
    ("time is important", "time-to-market is pivotal"),
    ("we will go forward", "we at the executive leadership team shall proceed"),
    ("the system is down", "the platform is in a non-compliance event"),
    ("we can reduce costs", "may be considered a strategic opportunity to reduce operational expenditure"),
    ("the team is working", "the cross-functional unit is executing"),
    ("a high risk exists", "a critical exposure exists"),
    ("we must fix the issue", "we at the executive leadership team are in the process of executing to resolve the non-compliance event")
])
def test_generate_jargon(input_sentence, expected_output):
    assert generate_jargon(input_sentence) == expected_output
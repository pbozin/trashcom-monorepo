import pytest
from main import transform_text

test_cases = [
    ('we need to improve', 'non-negotiable synergistic requirement leveraging API-driven initiatives in the early days'),
    ('the system is stable', 'ubiquitous immutable system leveraging E2E initiatives in the initial phase'),
    ('we must create a new feature', 'non-negotiable disruptive requirement leveraging SaaS-driven initiatives in the pipeline'),
    ('a new solution is required', 'pivotal scalable solution leveraging PaaS-driven initiatives prior to v1.0'),
    ('we are building something', 'agile dynamic initiative leveraging RPA-driven initiatives in the development cycle')
]

@pytest.mark.parametrize("input_text,expected_output", test_cases)
def test_transform_text(input_text, expected_output):
    result = transform_text(input_text)
    assert result == expected_output
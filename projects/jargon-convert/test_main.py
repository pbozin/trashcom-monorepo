import pytest
from main import generate_jargon

def test_generate_jargon():
    assert generate_jargon('we need to improve the performance of our system') == 'we at the executive leadership team requires immediate prioritization in our operational roadmap to optimize the KPIs of our platform'
    assert generate_jargon('the data is critical') == 'the information asset is hereby pivotal'
    assert generate_jargon('a solution is required') == 'an emergent initiative is hereby required'
    assert generate_jargon('time is important') == 'time-to-market is pivotal'
    assert generate_jargon('we will go forward') == 'we at the executive leadership team shall proceed'
    assert generate_jargon('the system is down') == 'the platform is in a non-compliance event'
    assert generate_jargon('we can reduce costs') == 'may be considered a strategic opportunity to reduce expend'
    assert generate_jargon('the team is working') == 'the cross-functional unit is executing'
    assert generate_jargon('a high risk exists') == 'a critical exposure exists'
    assert generate_jargon('we must fix the issue') == 'we at the executive leadership team are in the process of executing to resolve the aforementioned issue'
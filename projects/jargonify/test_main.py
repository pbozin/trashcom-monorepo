import pytest

from main import jargonify


@pytest.mark.parametrize("input_sentence,expected_output", [
    ("we use data to make decisions", "we are leveraging a modular, fault-tolerant system to achieve a measurable, KPI-driven outcome"),
    ("the team will go to work", "the end-to-end mission-critical transformation is being executed by a cross-functional, agile team executing synergistic integration"),
    ("a process is needed", "an end-to-end synergistic integration is being leveraged through a scalable architecture"),
    ("we can build a system", "we are capable of delivering a fully optimized, real-time solution by constructing a future-proof, cloud-native architecture"),
    ("this is a solution", "this pivotal initiative is being leveraged through a fully integrated, enterprise-grade solution"),
    ("every team member works", "every individual node within a distributed topology is executing a continuous delivery workflow"),
    ("it is important", "the IT infrastructure is being prioritized as a mission-critical component"),
    ("we do not have time", "we are poised to execute a next-generation deployment within a time-sensitive, asynchronous event loop"),
])
def test_jargonify(input_sentence, expected_output):
    assert jargonify(input_sentence) == expected_output
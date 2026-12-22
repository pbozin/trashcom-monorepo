import pytest
from main import transform_to_corporate_jargon

@pytest.mark.parametrize("input_sentence,expected_output", [
    ("we need to fix this", "an immediate, cross-functional escalation is required to mitigate the systemic failure"),
    ("it broke", "a critical failure has been observed in the production environment"),
    ("we should do", "a strategic initiative must be executed to ensure operational continuity"),
    ("it works", "the system is currently in a stable, production-ready state"),
    ("let me check", "an on-call engineer is currently conducting a root-cause analysis"),
    ("this is urgent", "this incident requires immediate attention and is classified as a critical priority"),
    ("we have a problem", "a high-impact incident has been detected and requires immediate remediation"),
    ("can you help me?", "an urgent support request has been submitted to the incident response team"),
    ("it will take time", "a phased recovery strategy is being implemented to ensure minimal disruption"),
    ("we are done", "all remediation activities have been completed and the system is now in a healthy state"),
    ("no one knows", "the root cause remains unverified and is currently under investigation"),
    ("something went wrong", "a critical incident has been detected and requires immediate action to prevent cascading failure"),
    ("we need to act", "an immediate, cross-functional escalation is required to mitigate the systemic failure"),
    ("this is broken", "a critical incident has been detected and requires immediate action to prevent cascading failure"),
])
def test_transform_to_corporate_jargon(input_sentence, expected_output):
    result = transform_to_corporate_jargon(input_sentence)
    assert result == expected_output

@pytest.mark.parametrize("input_sentence", [
    "this is fine",
    "everything is okay",
    "no issues detected",
])
def test_transform_to_corporate_jargon_fallback(input_sentence):
    result = transform_to_corporate_jargon(input_sentence)
    assert result.startswith("a critical incident has been detected")
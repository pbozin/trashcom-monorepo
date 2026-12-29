import pytest
from main import analyze_sarcasm_risk

@pytest.mark.parametrize(
    "comment,expected_severity,expected_message",
    [
        ("", "trivial", "This comment is empty. Not even a joke."),
        ("very important function", "severe", "This is over the top. I'm not even sure if you're serious."),
        ("absolutely ridiculous idea", "apocalyptic", "You're not just writing code — you're rewriting the laws of physics."),
        ("a simple function", "trivial", "This comment is empty. Not even a joke."),
        ("incredibly complex algorithm", "severe", "This is over the top. I'm not even sure if you're serious."),
        ("cosmic scale computation", "apocalyptic", "You're not just writing code — you're rewriting the laws of physics."),
        ("beyond comprehension", "apocalyptic", "You're not just writing code — you're rewriting the laws of physics."),
    ]
)
def test_analyze_sarcasm_risk(comment, expected_severity, expected_message):
    severity, message = analyze_sarcasm_risk(comment)
    assert severity == expected_severity
    assert message == expected_message
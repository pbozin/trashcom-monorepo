import pytest

from main import assess_sarcasm_risk

@pytest.mark.parametrize("input_text,expected_output", [
    ("Fixing a typo in the login form", "Tier 1: Absolutely fine, no one will notice"),
    ("Fixing a bug in the user profile section", "Tier 1: Absolutely fine, no one will notice"),
    ("Adding a new feature to the dashboard", "Tier 2: This is a big deal, but not catastrophic"),
    ("Changing the core authentication logic", "Tier 3: This will cause chaos in the universe"),
    ("Updating the error message for a non-existent page", "Tier 1: Absolutely fine, no one will notice"),
])
def test_assess_sarcasm_risk(input_text, expected_output):
    result = assess_sarcasm_risk(input_text)
    assert result == expected_output

@pytest.mark.parametrize("input_text", [
    "Fixing a typo in the login form",
    "Fixing a bug in the user profile section",
    "Adding a new feature to the dashboard",
    "Changing the core authentication logic",
])
def test_input_handling(input_text):
    result = assess_sarcasm_risk(input_text)
    assert result is not None
    assert isinstance(result, str)
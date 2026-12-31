#!/usr/bin/env python3
import pytest
from main import jargon_generator

@pytest.mark.parametrize("input_text, expected_output", [
    ("hello world", "hElLo wOrld"),
    ("this is a test", "thIs Is A tEst"),
    ("python programming", "pyThOn PrOgrAmMIng"),
    ("jargon generator", "jaGrOn gEnErAtOr")
])
def test_implementation(input_text, expected_output):
    assert jargon_generator(input_text) == expected_output
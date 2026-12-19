import pytest
from main import generate_justification

BUZZWORDS = ["synergy", "disruptive innovation", "cross-functional alignment"]

def test_three_buzzwords():
    output = generate_justification()
    assert "synergy" in output or "synergy" in output
    assert "disruptive innovation" in output or "disruptive innovation" in output
    assert "cross-functional alignment" in output or "cross-functional alignment" in output

def test_random_selection():
    counts = {"synergy": 0, "disruptive innovation": 0, "cross-functional alignment": 0}
    for _ in range(1000):
        output = generate_justification()
        for buzzword in BUZZWORDS:
            if buzzword in output:
                counts[buzzword] += 1
    # Ensure each buzzword appears at least once in the 1000 runs
    assert counts["synergy"] > 0
    assert counts["disruptive innovation"] > 0
    assert counts["cross-functional alignment"] > 0

if __name__ == "__main__":
    pytest.main(["-v", "--cov=projects/sprint-justification-generator"])


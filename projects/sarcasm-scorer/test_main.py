import pytest
from main import compute_sarcasm_index, rewrite_with_reduced_sarcasm


@pytest.mark.parametrize("text,expected_score", [
    ("lol this is funny!", 80.0),
    ("haha what a great idea!", 70.0),
    ("wtf is going on here!", 90.0),
    ("actually, it's not that bad", 40.0),
    ("seriously, I think we should go", 30.0),
    ("you know, it's not easy", 50.0),
    ("right, I agree", 20.0),
    ("dude, that's amazing", 85.0),
    ("man, I love this", 75.0),
    ("impossible to believe", 95.0),
    ("", 0.0),
    ("just a normal sentence", 10.0),
    ("what a beautiful day!", 60.0),
    ("i think it's fine", 15.0),
])

def test_compute_sarcasm_index(text, expected_score):
    assert compute_sarcasm_index(text) == expected_score


@pytest.mark.parametrize("text,expected_rewritten", [
    ("lol this is funny!", "okay this is funny"),
    ("haha what a great idea!", "well what a great idea"),
    ("wtf is going on here!", "that sounds odd is going on here"),
    ("actually, it's not that bad", "in fact, it's not that bad"),
    ("seriously, I think we should go", "indeed, I think we should go"),
    ("you know, it's not easy", "I mean, it's not easy"),
    ("right, I agree", "yes, I agree"),
    ("dude, that's amazing", "friend, that's amazing"),
    ("man, I love this", "person, I love this"),
    ("impossible to believe", "it might be difficult to believe"),
    ("", ""),
    ("just a normal sentence", "just a normal sentence"),
    ("what a beautiful day!", "what a beautiful day!"),
    ("i think it's fine", "i think it's fine"),
])

def test_rewrite_with_reduced_sarcasm(text, expected_rewritten):
    assert rewrite_with_reduced_sarcasm(text) == expected_rewritten
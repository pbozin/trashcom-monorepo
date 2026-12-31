import unittest
from main import translate_to_jargon

class TestTranslateToJargon(unittest.TestCase):
    @pytest.mark.parametrize('input, expected', [
        ('', 'No input provided'),
        ('hello world', 'greetings universe'),
        ('This is a test', 'This is a test')
    ])
    def test_cases(self, input, expected):
        self.assertEqual(translate_to_jargon(input), expected)
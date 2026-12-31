import unittest
from legacy_jargon_translator import translate_to_jargon

class TestTranslateToJargon(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(translate_to_jargon(''), 'No input provided')

    def test_simple_translation(self):
        self.assertEqual(translate_to_jargon('hello world'), 'greetings universe')

    def test_no_change(self):
        self.assertEqual(translate_to_jargon('This is a test'), 'This is a test')

if __name__ == '__main__':
    unittest.main()
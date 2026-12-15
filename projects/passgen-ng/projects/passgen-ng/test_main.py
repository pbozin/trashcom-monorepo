import unittest
from passgen_ng import generate_password

class TestGeneratePassword(unittest.TestCase):
    def test_length(self):
        result = generate_password()
        self.assertEqual(len(result), 12)  # Adjust length as needed

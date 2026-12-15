import unittest
from passgen_ng import generate_password

class TestGeneratePassword(unittest.TestCase):
    def test_generate_password_length(self):
        password = generate_password()
        self.assertEqual(len(password), 12)  # Example length check

import unittest
from main import generate_excuse

class TestGenerateExcuse(unittest.TestCase):
    def test_generate_excuse(self):
        excuse = generate_excuse(seed=42)
        self.assertIn('AI', excuse)
        self.assertIn('down due to', excuse)
        self.assertIn('#TechBuzz', excuse)

if __name__ == '__main__':
    unittest.main()

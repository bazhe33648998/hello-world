import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hello import DEFAULT_NAME, greet  # noqa: E402


class TestGreet(unittest.TestCase):
    def test_default(self):
        self.assertEqual(greet(), f"Hello, {DEFAULT_NAME}!")

    def test_custom_name(self):
        self.assertEqual(greet("World"), "Hello, World!")

    def test_blank_name_falls_back(self):
        self.assertEqual(greet("   "), f"Hello, {DEFAULT_NAME}!")


if __name__ == "__main__":
    unittest.main()

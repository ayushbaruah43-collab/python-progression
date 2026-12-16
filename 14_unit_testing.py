"""Level 2: unit testing with unittest and mocking."""
import unittest
from unittest.mock import patch


def is_palindrome(s: str) -> bool:
    cleaned = [c.lower() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]


def fetch_price(client, symbol):
    return client.get(symbol) * 1.1


class TestPalindrome(unittest.TestCase):
    def test_true(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))

    def test_false(self):
        self.assertFalse(is_palindrome("python"))

    def test_empty(self):
        self.assertTrue(is_palindrome(""))


class TestPrice(unittest.TestCase):
    def test_with_mock(self):
        with patch("builtins.input", return_value="x"):
            pass
        class Fake:
            def get(self, symbol):
                return 100
        self.assertAlmostEqual(fetch_price(Fake(), "ABC"), 110)

    def test_subtests(self):
        for word, expected in [("noon", True), ("abc", False)]:
            with self.subTest(word=word):
                self.assertEqual(is_palindrome(word), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)

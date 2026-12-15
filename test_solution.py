"""Unit tests for longest_valid_parentheses."""

import unittest

from solution import longest_valid_parentheses


class TestLongestValidParentheses(unittest.TestCase):
    def test_examples(self) -> None:
        self.assertEqual(longest_valid_parentheses("(()"), 2)
        self.assertEqual(longest_valid_parentheses(")()())"), 4)
        self.assertEqual(longest_valid_parentheses(""), 0)

    def test_edge_cases(self) -> None:
        self.assertEqual(longest_valid_parentheses("("), 0)
        self.assertEqual(longest_valid_parentheses(")"), 0)
        self.assertEqual(longest_valid_parentheses(")("), 0)
        self.assertEqual(longest_valid_parentheses("()"), 2)
        self.assertEqual(longest_valid_parentheses("()(()"), 2)
        self.assertEqual(longest_valid_parentheses("()(())"), 6)
        self.assertEqual(longest_valid_parentheses("((()))())"), 8)
        self.assertEqual(longest_valid_parentheses("(()(((()"), 2)

    def test_max_constraint_length(self) -> None:
        max_n = 30_000
        self.assertEqual(longest_valid_parentheses("()" * (max_n // 2)), max_n)
        self.assertEqual(longest_valid_parentheses("(" * max_n), 0)

    def test_invalid_character_raises(self) -> None:
        with self.assertRaises(ValueError):
            longest_valid_parentheses("(a)")


if __name__ == "__main__":
    unittest.main()

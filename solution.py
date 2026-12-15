"""Longest Valid Parentheses solver."""

import sys


def longest_valid_parentheses(s: str) -> int:
    """Return the length of the longest valid parentheses substring in ``s``.

    Uses a two-pass linear scan in O(n) time and O(1) auxiliary space.
    Raises ValueError if ``s`` contains any character other than '(' or ')'.
    """
    max_len = 0

    # Left-to-right pass catches substrings limited by excess ')'.
    left = right = 0
    for ch in s:
        if ch == "(":
            left += 1
        elif ch == ")":
            right += 1
        else:
            raise ValueError(f"Unexpected character {ch!r}; expected '(' or ')'")

        if left == right:
            max_len = max(max_len, 2 * right)
        elif right > left:
            left = right = 0

    # Right-to-left pass catches substrings limited by excess '('.
    left = right = 0
    for ch in reversed(s):
        if ch == "(":
            left += 1
        else:
            right += 1

        if left == right:
            max_len = max(max_len, 2 * left)
        elif left > right:
            left = right = 0

    return max_len


def main() -> None:
    if len(sys.argv) > 1:
        s = sys.argv[1]
    else:
        s = sys.stdin.readline().rstrip("\r\n")
    print(longest_valid_parentheses(s))


if __name__ == "__main__":
    main()

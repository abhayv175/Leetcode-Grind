"""
Problem:     073. Valid Parenthesis String
Difficulty:  Medium
Link:        https://neetcode.io/problems/valid-parenthesis-string/question
Topic:       Greedy (8 / 8) | NeetCode 150 (#73 / 150)
Tags:        String, Dynamic Programming, Stack, Greedy

Problem Statement:
    You are given a string `s` which contains only three types of characters: `'('`, `')'` and `'*'`.

    Return `true` if `s` is valid, otherwise return `false`.

    A string is valid if it follows all of the following rules:

    * Every left parenthesis `'('` must have a corresponding right parenthesis `')'`.
    * Every right parenthesis `')'` must have a corresponding left parenthesis `'('`.
    * Left parenthesis `'('` must go before the corresponding right parenthesis `')'`.
    * A `'*'` could be treated as a right parenthesis `')'` character or a left parenthesis `'('` character, or as an empty string `""`.

    Example 1:

    Input: s = "((**)"

    Output: true

    Explanation: One of the `'*'` could be a `')'` and the other could be an empty string.

    Example 2:

    Input: s = "(((*)"

    Output: false

    Explanation: The string is not valid because there is an extra `'('` at the beginning, regardless of the extra `'*'`.

    Constraints:
    * `1 <= s.length <= 100`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def checkValidString(self, s: str) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.checkValidString('((**)') is True, "Test 1 Failed"
    assert sol.checkValidString('(((*)') is False, "Test 2 Failed"
    print("✓ All test cases passed!")

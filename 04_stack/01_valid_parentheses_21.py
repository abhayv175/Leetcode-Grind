"""
Problem:     021. Valid Parentheses
Difficulty:  Easy
Link:        https://neetcode.io/problems/validate-parentheses/question
Topic:       Stack (1 / 6) | NeetCode 150 (#21 / 150)
Tags:        String, Stack

Problem Statement:
    You are given a string `s` consisting of the following characters: `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`.

    The input string `s` is valid if and only if:

    1. Every open bracket is closed by the same type of close bracket.
    2. Open brackets are closed in the correct order.
    3. Every close bracket has a corresponding open bracket of the same type.

    Return `true` if `s` is a valid string, and `false` otherwise.

    Example 1:

    Input: s = "[]"

    Output: true

    Example 2:

    Input: s = "([{}])"

    Output: true

    Example 3:

    Input: s = "[(])"

    Output: false

    Explanation: The brackets are not closed in the correct order.

    Constraints:
    * `1 <= s.length <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def isValid(self, s: str) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.isValid('[]') is True, "Test 1 Failed"
    assert sol.isValid('([{}])') is True, "Test 2 Failed"
    assert sol.isValid('[(])') is False, "Test 3 Failed"
    print("✓ All test cases passed!")

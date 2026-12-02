"""
Problem:     104. Generate Parentheses
Difficulty:  Medium
Link:        https://neetcode.io/problems/generate-parentheses/question
Topic:       Backtracking (6 / 10) | NeetCode 150 (#104 / 150)
Tags:        String, Dynamic Programming, Backtracking

Problem Statement:
    You are given an integer `n`. Return all well-formed parentheses strings that you can generate with `n` pairs of parentheses.

    Example 1:

    Input: n = 1

    Output: ["()"]

    Example 2:

    Input: n = 3

    Output: ["((()))","(()())","(())()","()(())","()()()"]

    You may return the answer in any order.

    Constraints:
    * `1 <= n <= 7`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.generateParenthesis(1)) == ['()'], "Test 1 Failed"
    assert sorted(sol.generateParenthesis(3)) == ['((()))', '(()())', '(())()', '()(())', '()()()'], "Test 2 Failed"
    print("✓ All test cases passed!")

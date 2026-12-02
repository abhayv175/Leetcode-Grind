"""
Problem:     023. Evaluate Reverse Polish Notation
Difficulty:  Medium
Link:        https://neetcode.io/problems/evaluate-reverse-polish-notation/question
Topic:       Stack (3 / 6) | NeetCode 150 (#23 / 150)
Tags:        Array, Math, Stack

Problem Statement:
    You are given an array of strings `tokens` that represents a valid arithmetic expression in [Reverse Polish Notation](https://en.wikipedia.org/wiki/Reverse_Polish_notation).

    Return the integer that represents the evaluation of the expression.

    * The operands may be integers or the results of other operations.
    * The operators include `'+'`, `'-'`, `'*'`, and `'/'`.
    * Assume that division between integers always truncates toward zero.

    Example 1:

    Input: tokens = ["1","2","+","3","*","4","-"]

    Output: 5

    Explanation: ((1 + 2) * 3) - 4 = 5

    Constraints:
    * `1 <= tokens.length <= 10000`.
    * tokens[i] is `"+"`, `"-"`, `"*"`, or `"/"`, or a string representing an integer in the range `[-200, 200]`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.evalRPN(['1', '2', '+', '3', '*', '4', '-']) == 5, "Test 1 Failed"
    print("✓ All test cases passed!")

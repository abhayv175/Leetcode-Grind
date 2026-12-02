"""
Problem:     058. Multiply Strings
Difficulty:  Medium
Link:        https://neetcode.io/problems/multiply-strings/question
Topic:       Math & Geometry (7 / 8) | NeetCode 150 (#58 / 150)
Tags:        Math, String, Simulation

Problem Statement:
    You are given two strings `num1` and `num2` that represent non-negative integers.

    Return the product of `num1` and `num2` in the form of a string.

    Assume that neither `num1` nor `num2` contain any leading zero, unless they are the number `0` itself.

    Note: You can not use any built-in library to convert the inputs directly into integers.

    Example 1:

    Input: num1 = "3", num2 = "4"

    Output: "12"

    Example 2:

    Input: num1 = "111", num2 = "222"

    Output: "24642"

    Constraints:
    * `1 <= num1.length, num2.length <= 200`
    * `num1` and `num2` consist of digits only.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.multiply('3', '4') == '12', "Test 1 Failed"
    assert sol.multiply('111', '222') == '24642', "Test 2 Failed"
    print("✓ All test cases passed!")

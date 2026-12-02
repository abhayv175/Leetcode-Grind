"""
Problem:     057. Pow(x, n)
Difficulty:  Medium
Link:        https://neetcode.io/problems/pow-x-n/question
Topic:       Math & Geometry (6 / 8) | NeetCode 150 (#57 / 150)
Tags:        Math, Recursion

Problem Statement:
    `Pow(x, n)` is a mathematical function to calculate the value of `x` raised to the power of `n` (i.e., `x^n`).

    Given a floating-point value `x` and an integer value `n`, implement the `myPow(x, n)` function, which calculates `x` raised to the power `n`.

    You may not use any built-in library functions.

    Example 1:

    Input: x = 2.00000, n = 5

    Output: 32.00000

    Example 2:

    Input: x = 1.10000, n = 10

    Output: 2.59374

    Example 3:

    Input: x = 2.00000, n = -3

    Output: 0.12500

    Constraints:
    * `-100.0 < x < 100.0`
    * `-2^31 <= n <= 2^31 - 1`
    * `n` is an integer.
    * Either `x` is not zero or `n > 0`.
    * `-10^4 <= x^n <= 10^4`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def myPow(self, x: float, n: int) -> float:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert abs(sol.myPow(2.0, 5) - 32.0) < 1e-4, "Test 1 Failed"
    assert abs(sol.myPow(1.1, 10) - 2.59374) < 1e-4, "Test 2 Failed"
    assert abs(sol.myPow(2.0, -3) - 0.125) < 1e-4, "Test 3 Failed"
    print("✓ All test cases passed!")

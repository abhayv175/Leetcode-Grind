"""
Problem:     051. Reverse Integer
Difficulty:  Medium
Link:        https://neetcode.io/problems/reverse-integer/question
Topic:       Bit Manipulation (7 / 7) | NeetCode 150 (#51 / 150)
Tags:        Math

Problem Statement:
    You are given a signed 32-bit integer `x`.

    Return `x` after reversing each of its digits. After reversing, if `x` goes outside the signed 32-bit integer range `[-2^31, 2^31 - 1]`, then return `0` instead.

    Solve the problem without using integers that are outside the signed 32-bit integer range.

    Example 1:

    Input: x = 1234

    Output: 4321

    Example 2:

    Input: x = -1234

    Output: -4321

    Example 3:

    Input: x = 1234236467

    Output: 0

    Constraints:
    * `-2^31 <= x <= 2^31 - 1`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def reverse(self, x: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.reverse(1234) == 4321, "Test 1 Failed"
    assert sol.reverse(-1234) == -4321, "Test 2 Failed"
    assert sol.reverse(1234236467) == 0, "Test 3 Failed"
    print("✓ All test cases passed!")

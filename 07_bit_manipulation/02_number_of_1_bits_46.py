"""
Problem:     046. Number of 1 Bits
Difficulty:  Easy
Link:        https://neetcode.io/problems/number-of-one-bits/question
Topic:       Bit Manipulation (2 / 7) | NeetCode 150 (#46 / 150)
Tags:        Divide and Conquer, Bit Manipulation

Problem Statement:
    You are given an unsigned integer `n`. Return the number of `1` bits in its binary representation.

    You may assume `n` is a non-negative integer which fits within 32-bits.

    Example 1:

    Input: n = 23

    Output: 4

    Explanation: The binary representation of `23` is `10111`, which contains four `1` bits.

    Example 2:

    Input: n = 2147483645

    Output: 30

    Explanation: The binary representation of `2147483645` is `1111111111111111111111111111101`, which contains thirty `1` bits.

    Constraints:
    * `0 <= n <= 2^31 - 1`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def hammingWeight(self, n: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.hammingWeight(23) == 4, "Test 1 Failed"
    assert sol.hammingWeight(2147483645) == 30, "Test 2 Failed"
    print("✓ All test cases passed!")

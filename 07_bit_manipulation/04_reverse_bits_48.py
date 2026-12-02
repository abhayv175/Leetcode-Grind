"""
Problem:     048. Reverse Bits
Difficulty:  Easy
Link:        https://neetcode.io/problems/reverse-bits/question
Topic:       Bit Manipulation (4 / 7) | NeetCode 150 (#48 / 150)
Tags:        Divide and Conquer, Bit Manipulation

Problem Statement:
    Given a 32-bit unsigned integer `n`, reverse the bits of the binary representation of `n` and return the result.

    Example 1:

    Input: n = 00000000000000000000000000010101

    Output:    2818572288 (10101000000000000000000000000000)

    Explanation: Reversing `00000000000000000000000000010101`, which represents the unsigned integer `21`, gives us `10101000000000000000000000000000` which represents the unsigned integer `2818572288`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def reverseBits(self, n: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.reverseBits(0b00000000000000000000000000010101) == 2818572288, "Test 1 Failed"
    print("✓ All test cases passed!")

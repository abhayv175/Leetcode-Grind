"""
Problem:     047. Counting Bits
Difficulty:  Easy
Link:        https://neetcode.io/problems/counting-bits/question
Topic:       Bit Manipulation (3 / 7) | NeetCode 150 (#47 / 150)
Tags:        Dynamic Programming, Bit Manipulation

Problem Statement:
    Given an integer `n`, count the number of `1`'s in the binary representation of every number in the range `[0, n]`.

    Return an array `output` where `output[i]` is the number of `1`'s in the binary representation of `i`.

    Example 1:

    Input: n = 4

    Output: [0,1,1,2,1]

    Explanation:
    0 --> 0
    1 --> 1
    2 --> 10
    3 --> 11
    4 --> 100

    Constraints:
    * `0 <= n <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def countBits(self, n: int) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.countBits(4) == [0, 1, 1, 2, 1], "Test 1 Failed"
    print("✓ All test cases passed!")

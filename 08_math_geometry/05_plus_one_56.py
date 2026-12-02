"""
Problem:     056. Plus One
Difficulty:  Easy
Link:        https://neetcode.io/problems/plus-one/question
Topic:       Math & Geometry (5 / 8) | NeetCode 150 (#56 / 150)
Tags:        Array, Math

Problem Statement:
    You are given an integer array `digits`, where each `digits[i]` is the `ith` digit of a large integer. It is ordered from most significant to least significant digit, and it will not contain any leading zero.

    Return the digits of the given integer after incrementing it by one.

    Example 1:

    Input: digits = [1,2,3,4]

    Output: [1,2,3,5]

    Explanation `1234` + `1` = `1235`.

    Example 2:

    Input: digits = [9,9,9]

    Output: [1,0,0,0]

    Constraints:
    * `1 <= digits.length <= 100`
    * `0 <= digits[i] <= 9`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.plusOne([1, 2, 3, 4]) == [1, 2, 3, 5], "Test 1 Failed"
    assert sol.plusOne([9, 9, 9]) == [1, 0, 0, 0], "Test 2 Failed"
    print("✓ All test cases passed!")

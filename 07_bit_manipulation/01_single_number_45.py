"""
Problem:     045. Single Number
Difficulty:  Easy
Link:        https://neetcode.io/problems/single-number/question
Topic:       Bit Manipulation (1 / 7) | NeetCode 150 (#45 / 150)
Tags:        Array, Bit Manipulation

Problem Statement:
    You are given a non-empty array of integers `nums`. Every integer appears twice except for one.

    Return the integer that appears only once.

    You must implement a solution with O(n) runtime complexity and use only O(1) extra space.

    Example 1:

    Input: nums = [3,2,3]

    Output: 2

    Example 2:

    Input: nums = [7,6,6,7,8]

    Output: 8

    Constraints:
    * `1 <= nums.length <= 10000`
    * `-10000 <= nums[i] <= 10000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.singleNumber([3, 2, 3]) == 2, "Test 1 Failed"
    assert sol.singleNumber([7, 6, 6, 7, 8]) == 8, "Test 2 Failed"
    print("✓ All test cases passed!")

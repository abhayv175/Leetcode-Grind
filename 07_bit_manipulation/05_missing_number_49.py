"""
Problem:     049. Missing Number
Difficulty:  Easy
Link:        https://neetcode.io/problems/missing-number/question
Topic:       Bit Manipulation (5 / 7) | NeetCode 150 (#49 / 150)
Tags:        Array, Hash Table, Math, Binary Search, Bit Manipulation, Sorting

Problem Statement:
    Given an array `nums` containing `n` integers in the range `[0, n]` without any duplicates, return the single number in the range that is missing from `nums`.

    Follow-up: Could you implement a solution using only `O(1)` extra space complexity and `O(n)` runtime complexity?

    Example 1:

    Input: nums = [1,2,3]

    Output: 0

    Explanation: Since there are 3 numbers, the range is [0,3]. The missing number is 0 since it does not appear in nums.

    Example 2:

    Input: nums = [0,2]

    Output: 1

    Constraints:
    * `1 <= nums.length <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.missingNumber([1, 2, 3]) == 0, "Test 1 Failed"
    assert sol.missingNumber([0, 2]) == 1, "Test 2 Failed"
    print("✓ All test cases passed!")

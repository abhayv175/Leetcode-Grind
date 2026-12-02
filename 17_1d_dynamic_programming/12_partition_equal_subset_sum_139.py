"""
Problem:     139. Partition Equal Subset Sum
Difficulty:  Medium
Link:        https://neetcode.io/problems/partition-equal-subset-sum/question
Topic:       1-D Dynamic Programming (12 / 12) | NeetCode 150 (#139 / 150)
Tags:        Array, Dynamic Programming

Problem Statement:
    You are given an array of positive integers `nums`.

    Return `true` if you can partition the array into two subsets, `subset1` and `subset2` where `sum(subset1) == sum(subset2)`. Otherwise, return `false`.

    Example 1:

    Input: nums = [1,2,3,4]

    Output: true

    Explanation: The array can be partitioned as `[1, 4]` and `[2, 3]`.

    Example 2:

    Input: nums = [1,2,3,4,5]

    Output: false

    Constraints:
    * `1 <= nums.length <= 100`
    * `1 <= nums[i] <= 50`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.canPartition([1, 2, 3, 4]) is True, "Test 1 Failed"
    assert sol.canPartition([1, 2, 3, 4, 5]) is False, "Test 2 Failed"
    print("✓ All test cases passed!")

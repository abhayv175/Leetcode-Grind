"""
Problem:     066. Maximum Subarray
Difficulty:  Medium
Link:        https://neetcode.io/problems/maximum-subarray/question
Topic:       Greedy (1 / 8) | NeetCode 150 (#66 / 150)
Tags:        Array, Divide and Conquer, Dynamic Programming

Problem Statement:
    Given an array of integers `nums`, find the subarray with the largest sum and return the sum.

    A subarray is a contiguous non-empty sequence of elements within an array.

    Example 1:

    Input: nums = [2,-3,4,-2,2,1,-1,4]

    Output: 8

    Explanation: The subarray [4,-2,2,1,-1,4] has the largest sum 8.

    Example 2:

    Input: nums = [-1]

    Output: -1

    Constraints:
    * `1 <= nums.length <= 100,000`
    * `-10,000 <= nums[i] <= 10,000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSubArray([2, -3, 4, -2, 2, 1, -1, 4]) == 8, "Test 1 Failed"
    assert sol.maxSubArray([-1]) == -1, "Test 2 Failed"
    print("✓ All test cases passed!")

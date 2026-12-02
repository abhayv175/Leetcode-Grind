"""
Problem:     041. Find the Duplicate Number
Difficulty:  Medium
Link:        https://neetcode.io/problems/find-duplicate-integer/question
Topic:       Linked List (8 / 11) | NeetCode 150 (#41 / 150)
Tags:        Array, Two Pointers, Binary Search, Bit Manipulation

Problem Statement:
    You are given an array of integers `nums` containing `n + 1` integers. Each integer in `nums` is in the range `[1, n]` inclusive.

    There is exactly one repeated integer in `nums`, and every other integer appears at most once.

    Return the repeated integer.

    Example 1:

    Input: nums = [1,2,3,2,2]

    Output: 2

    Example 2:

    Input: nums = [1,2,3,4,4]

    Output: 4

    Follow-up: Can you solve the problem without modifying the array `nums` and using O(1) extra space?

    Constraints:
    * `1 <= n <= 10,000`
    * `nums.length == n + 1`
    * `1 <= nums[i] <= n`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.findDuplicate([1, 2, 3, 2, 2]) == 2, "Test 1 Failed"
    assert sol.findDuplicate([1, 2, 3, 4, 4]) == 4, "Test 2 Failed"
    print("✓ All test cases passed!")

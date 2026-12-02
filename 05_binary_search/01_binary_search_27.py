"""
Problem:     027. Binary Search
Difficulty:  Easy
Link:        https://neetcode.io/problems/binary-search/question
Topic:       Binary Search (1 / 7) | NeetCode 150 (#27 / 150)
Tags:        Array, Binary Search

Problem Statement:
    You are given an array of distinct integers `nums`, sorted in ascending order, and an integer `target`.

    Implement a function to search for `target` within `nums`. If it exists, then return its index, otherwise, return `-1`.

    Your solution must run in O(log n) time.

    Example 1:

    Input: nums = [-1,0,2,4,6,8], target = 4

    Output: 3

    Example 2:

    Input: nums = [-1,0,2,4,6,8], target = 3

    Output: -1

    Constraints:
    * `1 <= nums.length <= 10000`.
    * `-10000 < nums[i], target < 10000`
    * All the integers in `nums` are unique.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.search([-1, 0, 2, 4, 6, 8], 4) == 3, "Test 1 Failed"
    assert sol.search([-1, 0, 2, 4, 6, 8], 3) == -1, "Test 2 Failed"
    print("✓ All test cases passed!")

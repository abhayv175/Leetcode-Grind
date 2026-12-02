"""
Problem:     031. Search in Rotated Sorted Array
Difficulty:  Medium
Link:        https://neetcode.io/problems/find-target-in-rotated-sorted-array/question
Topic:       Binary Search (5 / 7) | NeetCode 150 (#31 / 150)
Tags:        Array, Binary Search

Problem Statement:
    You are given an array of length `n` which was originally sorted in ascending order. It has now been rotated between `1` and `n` times. For example, the array `nums = [1,2,3,4,5,6]` might become:

    * `[3,4,5,6,1,2]` if it was rotated `4` times.
    * `[1,2,3,4,5,6]` if it was rotated `6` times.

    Given the rotated sorted array `nums` and an integer `target`, return the index of `target` within `nums`, or `-1` if it is not present.

    You may assume all elements in the sorted rotated array `nums` are unique,

    A solution that runs in `O(n)` time is trivial, can you write an algorithm that runs in `O(log n) time`?

    Example 1:

    Input: nums = [3,4,5,6,1,2], target = 1

    Output: 4

    Example 2:

    Input: nums = [3,5,6,0,1,2], target = 4

    Output: -1

    Constraints:
    * `1 <= nums.length <= 1000`
    * `-1000 <= nums[i] <= 1000`
    * `-1000 <= target <= 1000`
    * All values of `nums` are unique.
    * `nums` is an ascending array that is possibly rotated.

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
    assert sol.search([3, 4, 5, 6, 1, 2], 1) == 4, "Test 1 Failed"
    assert sol.search([3, 5, 6, 0, 1, 2], 4) == -1, "Test 2 Failed"
    print("✓ All test cases passed!")

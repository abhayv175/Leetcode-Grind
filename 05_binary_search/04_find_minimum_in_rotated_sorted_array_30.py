"""
Problem:     030. Find Minimum in Rotated Sorted Array
Difficulty:  Medium
Link:        https://neetcode.io/problems/find-minimum-in-rotated-sorted-array/question
Topic:       Binary Search (4 / 7) | NeetCode 150 (#30 / 150)
Tags:        Array, Binary Search

Problem Statement:
    You are given an array of length `n` which was originally sorted in ascending order. It has now been rotated between `1` and `n` times. For example, the array `nums = [1,2,3,4,5,6]` might become:

    * `[3,4,5,6,1,2]` if it was rotated `4` times.
    * `[1,2,3,4,5,6]` if it was rotated `6` times.

    Notice that rotating the array `4` times moves the last four elements of the array to the beginning. Rotating the array `6` times produces the original array.

    Assuming all elements in the rotated sorted array `nums` are unique, return the minimum element of this array.

    A solution that runs in `O(n)` time is trivial, can you write an algorithm that runs in `O(log n) time`?

    Example 1:

    Input: nums = [3,4,5,6,1,2]

    Output: 1

    Example 2:

    Input: nums = [4,5,0,1,2,3]

    Output: 0

    Example 3:

    Input: nums = [4,5,6,7]

    Output: 4

    Constraints:
    * `1 <= nums.length <= 1000`
    * `-1000 <= nums[i] <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.findMin([3, 4, 5, 6, 1, 2]) == 1, "Test 1 Failed"
    assert sol.findMin([4, 5, 0, 1, 2, 3]) == 0, "Test 2 Failed"
    assert sol.findMin([4, 5, 6, 7]) == 4, "Test 3 Failed"
    print("✓ All test cases passed!")

"""
Problem:     095. Kth Largest Element in an Array
Difficulty:  Medium
Link:        https://neetcode.io/problems/kth-largest-element-in-an-array/question
Topic:       Heap / Priority Queue (4 / 7) | NeetCode 150 (#95 / 150)
Tags:        Array, Divide and Conquer, Sorting, Heap (Priority Queue), Quickselect

Problem Statement:
    Given an unsorted array of integers `nums` and an integer `k`, return the `kth` largest element in the array.

    By `kth` largest element, we mean the `kth` largest element in the sorted order, not the `kth` distinct element.

    Follow-up: Can you solve it without sorting?

    Example 1:

    Input: nums = [2,3,1,5,4], k = 2

    Output: 4

    Example 2:

    Input: nums = [2,3,1,1,5,5,4], k = 3

    Output: 4

    Constraints:
    * `1 <= k <= nums.length <= 10000`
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
    def findKthLargest(self, nums: List[int], k: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.findKthLargest([2, 3, 1, 5, 4], 2) == 4, "Test 1 Failed"
    assert sol.findKthLargest([2, 3, 1, 1, 5, 5, 4], 3) == 4, "Test 2 Failed"
    print("✓ All test cases passed!")

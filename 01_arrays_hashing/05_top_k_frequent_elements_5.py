"""
Problem:     005. Top K Frequent Elements
Difficulty:  Medium
Link:        https://neetcode.io/problems/top-k-elements-in-list/question
Topic:       Arrays & Hashing (5 / 9) | NeetCode 150 (#5 / 150)
Tags:        Array, Hash Table, Divide and Conquer, Sorting, Heap (Priority Queue), Bucket Sort, Counting, Quickselect

Problem Statement:
    Given an integer array `nums` and an integer `k`, return the `k` most frequent elements within the array.

    The test cases are generated such that the answer is always unique.

    You may return the output in any order.

    Example 1:

    Input: nums = [1,2,2,3,3,3], k = 2

    Output: [2,3]

    Example 2:

    Input: nums = [7,7], k = 1

    Output: [7]

    Constraints:
    * `1 <= nums.length <= 10^4`.
    * `-1000 <= nums[i] <= 1000`
    * `1 <= k <= number of distinct elements in nums`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.topKFrequent([1, 2, 2, 3, 3, 3], 2)) == [2, 3], "Test 1 Failed"
    assert sorted(sol.topKFrequent([7, 7], 1)) == [7], "Test 2 Failed"
    print("✓ All test cases passed!")

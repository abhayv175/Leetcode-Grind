"""
Problem:     033. Median of Two Sorted Arrays
Difficulty:  Hard
Link:        https://neetcode.io/problems/median-of-two-sorted-arrays/question
Topic:       Binary Search (7 / 7) | NeetCode 150 (#33 / 150)
Tags:        Array, Binary Search, Divide and Conquer

Problem Statement:
    You are given two integer arrays `nums1` and `nums2` of size `m` and `n` respectively, where each is sorted in ascending order. Return the [median](https://en.wikipedia.org/wiki/Median) value among all elements of the two arrays.

    Your solution should run in O(log (m+n)) time.

    Example 1:

    Input: nums1 = [1,2], nums2 = [3]

    Output: 2.0

    Explanation: Among `[1, 2, 3]` the median is `2`.

    Example 2:

    Input: nums1 = [1,3], nums2 = [2,4]

    Output: 2.5

    Explanation: Among `[1, 2, 3, 4]` the median is `(2 + 3) / 2 = 2.5`.

    Constraints:
    * `nums1.length == m`
    * `nums2.length == n`
    * `0 <= m <= 1000`
    * `0 <= n <= 1000`
    * `1 <= m + n <= 2000`
    * `-10^6 <= nums1[i], nums2[i] <= 10^6`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert abs(sol.findMedianSortedArrays([1, 2], [3]) - 2.0) < 1e-4, "Test 1 Failed"
    assert abs(sol.findMedianSortedArrays([1, 3], [2, 4]) - 2.5) < 1e-4, "Test 2 Failed"
    print("✓ All test cases passed!")

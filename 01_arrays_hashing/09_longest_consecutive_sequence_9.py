"""
Problem:     009. Longest Consecutive Sequence
Difficulty:  Medium
Link:        https://neetcode.io/problems/longest-consecutive-sequence/question
Topic:       Arrays & Hashing (9 / 9) | NeetCode 150 (#9 / 150)
Tags:        Array, Hash Table, Union Find

Problem Statement:
    Given an array of integers `nums`, return *the length* of the longest consecutive sequence of elements that can be formed.

    A *consecutive sequence* is a sequence of elements in which each element is exactly `1` greater than the previous element. The elements do *not* have to be consecutive in the original array.

    You must write an algorithm that runs in `O(n)` time.

    Example 1:

    Input: nums = [2,20,4,10,3,4,5]

    Output: 4

    Explanation: The longest consecutive sequence is `[2, 3, 4, 5]`.

    Example 2:

    Input: nums = [0,3,2,5,4,6,1,1]

    Output: 7

    Constraints:
    * `0 <= nums.length <= 100,000`
    * `-10^9 <= nums[i] <= 10^9`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.longestConsecutive([2, 20, 4, 10, 3, 4, 5]) == 4, "Test 1 Failed"
    assert sol.longestConsecutive([0, 3, 2, 5, 4, 6, 1, 1]) == 7, "Test 2 Failed"
    print("✓ All test cases passed!")

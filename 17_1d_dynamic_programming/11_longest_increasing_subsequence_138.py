"""
Problem:     138. Longest Increasing Subsequence
Difficulty:  Medium
Link:        https://neetcode.io/problems/longest-increasing-subsequence/question
Topic:       1-D Dynamic Programming (11 / 12) | NeetCode 150 (#138 / 150)
Tags:        Array, Binary Search, Dynamic Programming

Problem Statement:
    Given an integer array `nums`, return the *length* of the longest strictly *increasing* subsequence.

    A subsequence is a sequence that can be derived from the given sequence by deleting some or no elements  without changing the relative order of the remaining characters.

    * For example, `"cat"` is a subsequence of `"crabt"`.

    Example 1:

    Input: nums = [9,1,4,2,3,3,7]

    Output: 4

    Explanation: The longest increasing subsequence is [1,2,3,7], which has a length of 4.

    Example 2:

    Input: nums = [0,3,1,3,2,3]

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
    def lengthOfLIS(self, nums: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.lengthOfLIS([9, 1, 4, 2, 3, 3, 7]) == 4, "Test 1 Failed"
    assert sol.lengthOfLIS([0, 3, 1, 3, 2, 3]) == 4, "Test 2 Failed"
    print("✓ All test cases passed!")

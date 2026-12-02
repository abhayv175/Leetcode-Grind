"""
Problem:     102. Permutations
Difficulty:  Medium
Link:        https://neetcode.io/problems/permutations/question
Topic:       Backtracking (4 / 10) | NeetCode 150 (#102 / 150)
Tags:        Array, Backtracking

Problem Statement:
    Given an array `nums` of unique integers, return all the possible permutations. You may return the answer in any order.

    Example 1:

    Input: nums = [1,2,3]

    Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

    Example 2:

    Input: nums = [7]

    Output: [[7]]

    Constraints:
    * `1 <= nums.length <= 6`
    * `-10 <= nums[i] <= 10`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.permute([1, 2, 3])) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]], "Test 1 Failed"
    assert sorted(sol.permute([7])) == [[7]], "Test 2 Failed"
    print("✓ All test cases passed!")

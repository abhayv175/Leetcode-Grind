"""
Problem:     103. Subsets II
Difficulty:  Medium
Link:        https://neetcode.io/problems/subsets-ii/question
Topic:       Backtracking (5 / 10) | NeetCode 150 (#103 / 150)
Tags:        Array, Backtracking, Bit Manipulation

Problem Statement:
    You are given an array `nums` of integers, which may contain duplicates. Return all possible subsets.

    The solution must not contain duplicate subsets. You may return the solution in any order.

    Example 1:

    Input: nums = [1,2,1]

    Output: [[],[1],[1,2],[1,1],[1,2,1],[2]]

    Example 2:

    Input: nums = [7,7]

    Output: [[],[7], [7,7]]

    Constraints:
    * `1 <= nums.length <= 11`
    * `-20 <= nums[i] <= 20`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sorted(x) for x in sol.subsetsWithDup([1, 2, 1])) == [[], [1], [1, 1], [1, 1, 2], [1, 2], [2]], "Test 1 Failed"
    assert sorted(sorted(x) for x in sol.subsetsWithDup([7, 7])) == [[], [7], [7, 7]], "Test 2 Failed"
    print("✓ All test cases passed!")

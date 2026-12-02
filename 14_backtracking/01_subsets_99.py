"""
Problem:     099. Subsets
Difficulty:  Medium
Link:        https://neetcode.io/problems/subsets/question
Topic:       Backtracking (1 / 10) | NeetCode 150 (#99 / 150)
Tags:        Array, Backtracking, Bit Manipulation

Problem Statement:
    Given an array `nums` of unique integers, return all possible subsets of `nums`.

    The solution set must not contain duplicate subsets. You may return the solution in any order.

    Example 1:

    Input: nums = [1,2,3]

    Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

    Example 2:

    Input: nums = [7]

    Output: [[],[7]]

    Constraints:
    * `1 <= nums.length <= 10`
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
    def subsets(self, nums: List[int]) -> List[List[int]]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sorted(x) for x in sol.subsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]], "Test 1 Failed"
    assert sorted(sorted(x) for x in sol.subsets([7])) == [[], [7]], "Test 2 Failed"
    print("✓ All test cases passed!")

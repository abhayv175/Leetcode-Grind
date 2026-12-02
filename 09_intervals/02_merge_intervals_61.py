"""
Problem:     061. Merge Intervals
Difficulty:  Medium
Link:        https://neetcode.io/problems/merge-intervals/question
Topic:       Intervals (2 / 6) | NeetCode 150 (#61 / 150)
Tags:        Array, Sorting

Problem Statement:
    Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.

    You may return the answer in any order.

    Note: Intervals are *non-overlapping* if they have no common point. For example, `[1, 2]` and `[3, 4]` are non-overlapping, but `[1, 2]` and `[2, 3]` are overlapping.

    Example 1:

    Input: intervals = [[1,3],[1,5],[6,7]]

    Output: [[1,5],[6,7]]

    Example 2:

    Input: intervals = [[1,2],[2,3]]

    Output: [[1,3]]

    Constraints:
    * `1 <= intervals.length <= 1000`
    * `intervals[i].length == 2`
    * `0 <= start <= end <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.merge([[1, 3], [1, 5], [6, 7]])) == [[1, 5], [6, 7]], "Test 1 Failed"
    assert sorted(sol.merge([[1, 2], [2, 3]])) == [[1, 3]], "Test 2 Failed"
    print("✓ All test cases passed!")

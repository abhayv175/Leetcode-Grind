"""
Problem:     028. Search a 2D Matrix
Difficulty:  Medium
Link:        https://neetcode.io/problems/search-2d-matrix/question
Topic:       Binary Search (2 / 7) | NeetCode 150 (#28 / 150)
Tags:        Array, Binary Search, Matrix

Problem Statement:
    You are given an `m x n` 2-D integer array `matrix` and an integer `target`.

    * Each row in `matrix` is sorted in *non-decreasing* order.
    * The first integer of every row is greater than the last integer of the previous row.

    Return `true` if `target` exists within `matrix` or `false` otherwise.

    Can you write a solution that runs in `O(log(m * n))` time?

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/7ca61f56-00d4-4fa0-26cf-56809028ac00/public]

    Input: matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 10

    Output: true

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/f25f2085-ce04-4447-9cee-f0a66c32a300/public]

    Input: matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 15

    Output: false

    Constraints:
    * `m == matrix.length`
    * `n == matrix[i].length`
    * `1 <= m, n <= 100`
    * `-10000 <= matrix[i][j], target <= 10000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.searchMatrix([[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 10) is True, "Test 1 Failed"
    assert sol.searchMatrix([[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 15) is False, "Test 2 Failed"
    print("✓ All test cases passed!")

"""
Problem:     053. Spiral Matrix
Difficulty:  Medium
Link:        https://neetcode.io/problems/spiral-matrix/question
Topic:       Math & Geometry (2 / 8) | NeetCode 150 (#53 / 150)
Tags:        Array, Matrix, Simulation

Problem Statement:
    Given an `m x n` matrix of integers `matrix`, return a list of all elements within the matrix in *spiral order*.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/fe678b92-8606-4e07-ce70-08ec3479aa00/public]

    Input: matrix = [[1,2],[3,4]]

    Output: [1,2,4,3]

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/8a460616-db14-4ccf-068b-00aa6d398400/public]

    Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]

    Output: [1,2,3,6,9,8,7,4,5]

    Example 3:

    Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]

    Output: [1,2,3,4,8,12,11,10,9,5,6,7]

    Constraints:
    * `1 <= matrix.length, matrix[i].length <= 10`
    * `-100 <= matrix[i][j] <= 100`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.spiralOrder([[1, 2], [3, 4]]) == [1, 2, 4, 3], "Test 1 Failed"
    assert sol.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5], "Test 2 Failed"
    assert sol.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7], "Test 3 Failed"
    print("✓ All test cases passed!")

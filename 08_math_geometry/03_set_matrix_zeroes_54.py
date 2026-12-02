"""
Problem:     054. Set Matrix Zeroes
Difficulty:  Medium
Link:        https://neetcode.io/problems/set-zeroes-in-matrix/question
Topic:       Math & Geometry (3 / 8) | NeetCode 150 (#54 / 150)
Tags:        Array, Hash Table, Matrix

Problem Statement:
    Given an `m x n` matrix of integers `matrix`, if an element is `0`, set its entire row and column to `0`'s.

    You must update the matrix *in-place*.

    Follow up: Could you solve it using `O(1)` space?

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/49ffd14e-b32b-4ed8-e0d0-9378e5eb9b00/public]

    Input: matrix = [
      [0,1],
      [1,0]
    ]

    Output: [
      [0,0],
      [0,0]
    ]

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/04d99cc8-e453-464d-888c-58d0a95daf00/public]

    Input: matrix = [
      [1,2,3],
      [4,0,5],
      [6,7,8]
    ]

    Output: [
      [1,0,3],
      [0,0,0],
      [6,0,8]
    ]

    Constraints:
    * `m == matrix.length`
    * `n == matrix[0].length`
    * `1 <= m, n <= 200`
    * `-2^31 <= matrix[i][j] <= (2^31) - 1`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    m1 = [[0, 1], [1, 0]]
    sol.setZeroes(m1)
    assert m1 == [[0, 0], [0, 0]], "Test 1 Failed"

    m2 = [[1, 2, 3], [4, 0, 5], [6, 7, 8]]
    sol.setZeroes(m2)
    assert m2 == [[1, 0, 3], [0, 0, 0], [6, 0, 8]], "Test 2 Failed"
    print("✓ All test cases passed!")

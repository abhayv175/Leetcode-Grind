"""
Problem:     052. Rotate Image
Difficulty:  Medium
Link:        https://neetcode.io/problems/rotate-matrix/question
Topic:       Math & Geometry (1 / 8) | NeetCode 150 (#52 / 150)
Tags:        Array, Math, Matrix

Problem Statement:
    Given a square `n x n` matrix of integers `matrix`, rotate it by 90 degrees *clockwise*.

    You must rotate the matrix *in-place*. Do not allocate another 2D matrix and do the rotation.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/e13e93ed-4fdb-49e4-f971-de1e30356600/public]

    Input: matrix = [
      [1,2],
      [3,4]
    ]

    Output: [
      [3,1],
      [4,2]
    ]

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/37d34844-e6a0-4809-0895-f15e782efe00/public]

    Input: matrix = [
      [1,2,3],
      [4,5,6],
      [7,8,9]
    ]

    Output: [
      [7,4,1],
      [8,5,2],
      [9,6,3]
    ]

    Constraints:
    * `n == matrix.length == matrix[i].length`
    * `1 <= n <= 20`
    * `-1000 <= matrix[i][j] <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    m1 = [[1, 2], [3, 4]]
    sol.rotate(m1)
    assert m1 == [[3, 1], [4, 2]], "Test 1 Failed"

    m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    sol.rotate(m2)
    assert m2 == [[7, 4, 1], [8, 5, 2], [9, 6, 3]], "Test 2 Failed"
    print("✓ All test cases passed!")

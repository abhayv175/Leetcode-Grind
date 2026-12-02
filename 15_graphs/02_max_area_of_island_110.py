"""
Problem:     110. Max Area of Island
Difficulty:  Medium
Link:        https://neetcode.io/problems/max-area-of-island/question
Topic:       Graphs (2 / 13) | NeetCode 150 (#110 / 150)
Tags:        Array, Depth-First Search, Breadth-First Search, Union Find, Matrix

Problem Statement:
    You are given a matrix `grid` where `grid[i]` is either a `0` (representing water) or `1` (representing land).

    An island is defined as a group of `1`'s connected horizontally or vertically. You may assume all four edges of the grid are surrounded by water.

    The area of an island is defined as the number of cells within the island.

    Return the maximum area of an island in `grid`. If no island exists, return `0`.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/8eeb491c-c8ff-4ed6-78ed-ce4cf87d7200/public]

    Input: grid = [
      [0,1,1,0,1],
      [1,0,1,0,1],
      [0,1,1,0,1],
      [0,1,0,0,1]
    ]

    Output: 6
    Explanation: `1`'s cannot be connected diagonally, so the maximum area of the island is `6`.

    Constraints:
    * `1 <= grid.length, grid[i].length <= 50`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.maxAreaOfIsland([[0, 1, 1, 0, 1], [1, 0, 1, 0, 1], [0, 1, 1, 0, 1], [0, 1, 0, 0, 1]]) == 6, "Test 1 Failed"
    print("✓ All test cases passed!")

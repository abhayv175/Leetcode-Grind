"""
Problem:     114. Pacific Atlantic Water Flow
Difficulty:  Medium
Link:        https://neetcode.io/problems/pacific-atlantic-water-flow/question
Topic:       Graphs (6 / 13) | NeetCode 150 (#114 / 150)
Tags:        Array, Depth-First Search, Breadth-First Search, Matrix

Problem Statement:
    You are given a rectangular island `heights` where `heights[r][c]` represents the height above sea level of the cell at coordinate `(r, c)`.

    The islands borders the Pacific Ocean from the top and left sides, and borders the Atlantic Ocean from the bottom and right sides.

    Water can flow in four directions (up, down, left, or right) from a cell to a neighboring cell with height equal or lower. Water can also flow into the ocean from cells adjacent to the ocean.

    Find all cells where water can flow from that cell to both the Pacific and Atlantic oceans. Return it as a 2D list where each element is a list `[r, c]` representing the row and column of the cell. You may return the answer in any order.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/3899fae1-ab18-4d6b-15b4-c7f7aa224700/public]

    Input: heights = [
      [4,2,7,3,4],
      [7,4,6,4,7],
      [6,3,5,3,6]
    ]

    Output: [[0,2],[0,4],[1,0],[1,1],[1,2],[1,3],[1,4],[2,0]]

    Example 2:

    Input: heights = [[1],[1]]

    Output: [[0,0],[1,0]]

    Constraints:
    * `1 <= heights.length, heights[r].length <= 100`
    * `0 <= heights[r][c] <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.pacificAtlantic([[4, 2, 7, 3, 4], [7, 4, 6, 4, 7], [6, 3, 5, 3, 6]])) == [[0, 2], [0, 4], [1, 0], [1, 1], [1, 2], [1, 3], [1, 4], [2, 0]], "Test 1 Failed"
    assert sorted(sol.pacificAtlantic([[1], [1]])) == [[0, 0], [1, 0]], "Test 2 Failed"
    print("✓ All test cases passed!")

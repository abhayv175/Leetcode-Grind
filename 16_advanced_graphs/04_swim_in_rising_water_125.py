"""
Problem:     125. Swim in Rising Water
Difficulty:  Hard
Link:        https://neetcode.io/problems/swim-in-rising-water/question
Topic:       Advanced Graphs (4 / 6) | NeetCode 150 (#125 / 150)
Tags:        Array, Binary Search, Depth-First Search, Breadth-First Search, Union Find, Heap (Priority Queue), Matrix

Problem Statement:
    You are given a square 2-D matrix of distinct integers `grid` where each integer `grid[i][j]` represents the elevation at position `(i, j)`.

    Rain starts to fall at time = `0`, which causes the water level to rise. At time `t`, the water level across the entire grid is `t`.

    You may swim either horizontally or vertically in the grid between two adjacent squares if the original elevation of both squares is less than or equal to the water level at time `t`.

    Starting from the top left square `(0, 0)`, return the minimum amount of time it will take until it is possible to reach the bottom right square `(n - 1, n - 1)`.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/11a45dd8-625f-4be6-9fbb-a3b6ffcc1100/public]

    Input: grid = [[0,1],[2,3]]

    Output: 3

    Explanation: For a path to exist to the bottom right square `grid[1][1]` the water elevation must be at least `3`. At time `t = 3`, the water level is `3`.

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/e585e59c-a1f9-4d10-538d-9e52bcdb6200/public]

    Input: grid = [
      [0,1,2,10],
      [9,14,4,13],
      [12,3,8,15],
      [11,5,7,6]
    ]

    Output: 8

    Explanation: The water level must be at least `8` to reach the bottom right square. The path is `[0, 1, 2, 4, 8, 7, 6]`.

    Constraints:
    * `grid.length == grid[i].length`
    * `1 <= grid.length <= 50`
    * `0 <= grid[i][j] < n^2`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.swimInWater([[0, 1], [2, 3]]) == 3, "Test 1 Failed"
    assert sol.swimInWater([[0, 1, 2, 10], [9, 14, 4, 13], [12, 3, 8, 15], [11, 5, 7, 6]]) == 8, "Test 2 Failed"
    print("✓ All test cases passed!")

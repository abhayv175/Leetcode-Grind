"""
Problem:     112. Islands and Treasure
Difficulty:  Medium
Link:        https://neetcode.io/problems/islands-and-treasure/question
Topic:       Graphs (4 / 13) | NeetCode 150 (#112 / 150)
Tags:        Array, Breadth-First Search, Matrix

Problem Statement:
    You are given a m x n 2D `grid` initialized with these three possible values:

    1. `-1` - A water cell that *can not* be traversed.
    2. `0` - A treasure chest.
    3. `INF` - A land cell that *can* be traversed. We use the integer `2^31 - 1 = 2147483647` to represent `INF`.

    Fill each land cell with the distance to its nearest treasure chest. If a land cell cannot reach a treasure chest then the value should remain `INF`.

    Assume the grid can only be traversed up, down, left, or right.

    Modify the `grid` in-place.

    Example 1:

    Input: [
      [2147483647,-1,0,2147483647],
      [2147483647,2147483647,2147483647,-1],
      [2147483647,-1,2147483647,-1],
      [0,-1,2147483647,2147483647]
    ]

    Output: [
      [3,-1,0,1],
      [2,2,1,-1],
      [1,-1,2,-1],
      [0,-1,3,4]
    ]

    Example 2:

    Input: [
      [0,-1],
      [2147483647,2147483647]
    ]

    Output: [
      [0,-1],
      [1,2]
    ]

    Constraints:
    * `m == grid.length`
    * `n == grid[i].length`
    * `1 <= m, n <= 100`
    * `grid[i][j]` is one of `{-1, 0, 2147483647}`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    INF = 2147483647
    g1 = [
        [INF, -1, 0, INF],
        [INF, INF, INF, -1],
        [INF, -1, INF, -1],
        [0, -1, INF, INF],
    ]
    sol.islandsAndTreasure(g1)
    assert g1 == [
        [3, -1, 0, 1],
        [2, 2, 1, -1],
        [1, -1, 2, -1],
        [0, -1, 3, 4],
    ], "Test 1 Failed"

    g2 = [
        [0, -1],
        [INF, INF],
    ]
    sol.islandsAndTreasure(g2)
    assert g2 == [
        [0, -1],
        [1, 2],
    ], "Test 2 Failed"
    print("✓ All test cases passed!")

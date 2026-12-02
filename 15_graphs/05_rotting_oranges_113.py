"""
Problem:     113. Rotting Fruit
Difficulty:  Medium
Link:        https://neetcode.io/problems/rotting-fruit/question
Topic:       Graphs (5 / 13) | NeetCode 150 (#113 / 150)
Tags:        Array, Breadth-First Search, Matrix

Problem Statement:
    You are given a 2-D matrix `grid`. Each cell can have one of three possible values:
    * `0` representing an empty cell
    * `1` representing a fresh fruit
    * `2` representing a rotten fruit

    Every minute, if a fresh fruit is horizontally or vertically adjacent to a rotten fruit, then the fresh fruit also becomes rotten.

    Return the minimum number of minutes that must elapse until there are zero fresh fruits remaining. If this state is impossible within the grid, return `-1`.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/5daa219c-ae90-4027-41c3-6ea4d9158300/public]

    Input: grid = [[1,1,0],[0,1,1],[0,1,2]]

    Output: 4

    Example 2:

    Input: grid = [[1,0,1],[0,2,0],[1,0,1]]

    Output: -1

    Constraints:
    * `1 <= grid.length, grid[i].length <= 10`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.orangesRotting([[1, 1, 0], [0, 1, 1], [0, 1, 2]]) == 4, "Test 1 Failed"
    assert sol.orangesRotting([[1, 0, 1], [0, 2, 0], [1, 0, 1]]) == -1, "Test 2 Failed"
    print("✓ All test cases passed!")

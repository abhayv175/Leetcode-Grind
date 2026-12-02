"""
Problem:     109. Number of Islands
Difficulty:  Medium
Link:        https://neetcode.io/problems/count-number-of-islands/question
Topic:       Graphs (1 / 13) | NeetCode 150 (#109 / 150)
Tags:        Array, Depth-First Search, Breadth-First Search, Union Find, Matrix

Problem Statement:
    Given a 2D grid `grid` where `'1'` represents land and `'0'` represents water, count and return the number of islands.

    An island is formed by connecting adjacent lands horizontally or vertically and is surrounded by water. You may assume water is surrounding the grid (i.e., all the edges are water).

    Example 1:

    Input: grid = [
        ["0","1","1","1","0"],
        ["0","1","0","1","0"],
        ["1","1","0","0","0"],
        ["0","0","0","0","0"]
      ]
    Output: 1

    Example 2:

    Input: grid = [
        ["1","1","0","0","1"],
        ["1","1","0","0","1"],
        ["0","0","1","0","0"],
        ["0","0","0","1","1"]
      ]
    Output: 4

    Constraints:
    * `1 <= grid.length, grid[i].length <= 100`
    * `grid[i][j]` is `'0'` or `'1'`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.numIslands([['0', '1', '1', '1', '0'], ['0', '1', '0', '1', '0'], ['1', '1', '0', '0', '0'], ['0', '0', '0', '0', '0']]) == 1, "Test 1 Failed"
    assert sol.numIslands([['1', '1', '0', '0', '1'], ['1', '1', '0', '0', '1'], ['0', '0', '1', '0', '0'], ['0', '0', '0', '1', '1']]) == 4, "Test 2 Failed"
    print("✓ All test cases passed!")

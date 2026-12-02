"""
Problem:     115. Surrounded Regions
Difficulty:  Medium
Link:        https://neetcode.io/problems/surrounded-regions/question
Topic:       Graphs (7 / 13) | NeetCode 150 (#115 / 150)
Tags:        Array, Depth-First Search, Breadth-First Search, Union Find, Matrix

Problem Statement:
    You are given an `m x n` matrix `board` containing letters `'X'` and `'O'`, capture regions that are surrounded:

    * Connect: A cell is connected to adjacent cells horizontally or vertically.

    * Region: To form a region connect every `'O'` cell. Regions can have any shape; they do not need to be squares or rectangles.

    * Surround: A region is surrounded if none of the `'O'` cells in that region are on the edge of the board. Such regions are completely enclosed by `'X'` cells.

    To capture a surrounded region, replace all `'O'`s with `'X'`s in-place within the original board. You do not need to return anything.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/1dcdb7cb-9299-440d-e96d-d55fe6c54700/public]

    Input: board = [
      ["X","X","X","X"],
      ["X","O","O","X"],
      ["X","X","O","X"],
      ["X","O","X","X"]
    ]

    Output: [
      ["X","X","X","X"],
      ["X","X","X","X"],
      ["X","X","X","X"],
      ["X","O","X","X"]
    ]

    Explanation: The bottom `'O'` region is not captured because it touches the edge of the board, so it cannot be surrounded.

    Example 2:

    Input: board = [["X"]]

    Output: [["X"]]

    Constraints:
    * `1 <= board.length, board[i].length <= 200`
    * `board[i][j]` is `'X'` or `'O'`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def solve(self, board: List[List[str]]) -> None:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    b1 = [
        ["X", "X", "X", "X"],
        ["X", "O", "O", "X"],
        ["X", "X", "O", "X"],
        ["X", "O", "X", "X"],
    ]
    sol.solve(b1)
    assert b1 == [
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "O", "X", "X"],
    ], "Test 1 Failed"

    b2 = [["X"]]
    sol.solve(b2)
    assert b2 == [["X"]], "Test 2 Failed"
    print("✓ All test cases passed!")

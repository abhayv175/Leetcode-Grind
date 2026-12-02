"""
Problem:     008. Valid Sudoku
Difficulty:  Medium
Link:        https://neetcode.io/problems/valid-sudoku/question
Topic:       Arrays & Hashing (8 / 9) | NeetCode 150 (#8 / 150)
Tags:        Array, Hash Table, Matrix

Problem Statement:
    You are given a `9 x 9` Sudoku board `board`. A Sudoku board is valid if the following rules are followed:

    1. Each row must contain the digits `1-9` without duplicates.
    2. Each column must contain the digits `1-9` without duplicates.
    3. Each of the nine `3 x 3` sub-boxes of the grid must contain the digits `1-9` without duplicates.

    Return `true` if the Sudoku board is valid, otherwise return `false`

    Note: A board does not need to be full or be solvable to be valid.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/0be40c5d-2d18-42b8-261b-13ca50de4100/public]

    Input: board =
    [["1","2",".",".","3",".",".",".","."],
     ["4",".",".","5",".",".",".",".","."],
     [".","9","8",".",".",".",".",".","3"],
     ["5",".",".",".","6",".",".",".","4"],
     [".",".",".","8",".","3",".",".","5"],
     ["7",".",".",".","2",".",".",".","6"],
     [".",".",".",".",".",".","2",".","."],
     [".",".",".","4","1","9",".",".","8"],
     [".",".",".",".","8",".",".","7","9"]]

    Output: true

    Example 2:

    Input: board =
    [["1","2",".",".","3",".",".",".","."],
     ["4",".",".","5",".",".",".",".","."],
     [".","9","1",".",".",".",".",".","3"],
     ["5",".",".",".","6",".",".",".","4"],
     [".",".",".","8",".","3",".",".","5"],
     ["7",".",".",".","2",".",".",".","6"],
     [".",".",".",".",".",".","2",".","."],
     [".",".",".","4","1","9",".",".","8"],
     [".",".",".",".","8",".",".","7","9"]]

    Output: false

    Explanation: There are two 1's in the top-left 3x3 sub-box.

    Constraints:
    * `board.length == 9`
    * `board[i].length == 9`
    * `board[i][j]` is a digit `1-9` or `'.'`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.isValidSudoku([['1', '2', '.', '.', '3', '.', '.', '.', '.'], ['4', '.', '.', '5', '.', '.', '.', '.', '.'], ['.', '9', '8', '.', '.', '.', '.', '.', '3'], ['5', '.', '.', '.', '6', '.', '.', '.', '4'], ['.', '.', '.', '8', '.', '3', '.', '.', '5'], ['7', '.', '.', '.', '2', '.', '.', '.', '6'], ['.', '.', '.', '.', '.', '.', '2', '.', '.'], ['.', '.', '.', '4', '1', '9', '.', '.', '8'], ['.', '.', '.', '.', '8', '.', '.', '7', '9']]) is True, "Test 1 Failed"
    assert sol.isValidSudoku([['1', '2', '.', '.', '3', '.', '.', '.', '.'], ['4', '.', '.', '5', '.', '.', '.', '.', '.'], ['.', '9', '1', '.', '.', '.', '.', '.', '3'], ['5', '.', '.', '.', '6', '.', '.', '.', '4'], ['.', '.', '.', '8', '.', '3', '.', '.', '5'], ['7', '.', '.', '.', '2', '.', '.', '.', '6'], ['.', '.', '.', '.', '.', '.', '2', '.', '.'], ['.', '.', '.', '4', '1', '9', '.', '.', '8'], ['.', '.', '.', '.', '8', '.', '.', '7', '9']]) is False, "Test 2 Failed"
    print("✓ All test cases passed!")

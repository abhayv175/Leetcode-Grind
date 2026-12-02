"""
Problem:     108. N-Queens
Difficulty:  Hard
Link:        https://neetcode.io/problems/n-queens/question
Topic:       Backtracking (10 / 10) | NeetCode 150 (#108 / 150)
Tags:        Array, Backtracking

Problem Statement:
    The n-queens puzzle is the problem of placing `n` queens on an `n x n` chessboard so that no two queens can attack each other.

    A queen in a chessboard can attack horizontally, vertically, and diagonally.

    Given an integer `n`, return all distinct solutions to the n-queens puzzle.

    Each solution contains a unique board layout where the queen pieces are placed. `'Q'` indicates a queen and `'.'` indicates an empty space.

    You may return the answer in any order.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/cdf2b34d-7905-4388-db0b-9a120ebf4a00/public]

    Input: n = 4

    Output: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]

    Explanation: There are two different solutions to the 4-queens puzzle.

    Example 2:

    Input: n = 1

    Output: [["Q"]]

    Constraints:
    * `1 <= n <= 8`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.solveNQueens(4)) == [['..Q.', 'Q...', '...Q', '.Q..'], ['.Q..', '...Q', 'Q...', '..Q.']], "Test 1 Failed"
    assert sorted(sol.solveNQueens(1)) == [['Q']], "Test 2 Failed"
    print("✓ All test cases passed!")

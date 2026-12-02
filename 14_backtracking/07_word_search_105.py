"""
Problem:     105. Word Search
Difficulty:  Medium
Link:        https://neetcode.io/problems/search-for-word/question
Topic:       Backtracking (7 / 10) | NeetCode 150 (#105 / 150)
Tags:        Array, String, Backtracking, Depth-First Search, Matrix

Problem Statement:
    Given a 2-D grid of characters `board` and a string `word`, return `true` if the word is present in the grid, otherwise return `false`.

    For the word to be present it must be possible to form it with a path in the board with horizontally or vertically neighboring cells. The same cell may not be used more than once in a word.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/7c1fcf82-71c8-4750-3ddd-4ab6a666a500/public]

    Input:
    board = [
      ["A","B","C","D"],
      ["S","A","A","T"],
      ["A","C","A","E"]
    ],
    word = "CAT"

    Output: true

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/79721392-44b6-4de7-c571-d3d1640ac100/public]

    Input:
    board = [
      ["A","B","C","D"],
      ["S","A","A","T"],
      ["A","C","A","E"]
    ],
    word = "BAT"

    Output: false

    Constraints:
    * `1 <= board.length, board[i].length <= 5`
    * `1 <= word.length <= 10`
    * `board` and `word` consists of only lowercase and uppercase English letters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.exist([['A', 'B', 'C', 'D'], ['S', 'A', 'A', 'T'], ['A', 'C', 'A', 'E']], 'CAT') is True, "Test 1 Failed"
    assert sol.exist([['A', 'B', 'C', 'D'], ['S', 'A', 'A', 'T'], ['A', 'C', 'A', 'E']], 'BAT') is False, "Test 2 Failed"
    print("✓ All test cases passed!")

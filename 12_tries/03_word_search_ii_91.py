"""
Problem:     091. Word Search II
Difficulty:  Hard
Link:        https://neetcode.io/problems/search-for-word-ii/question
Topic:       Tries (3 / 3) | NeetCode 150 (#91 / 150)
Tags:        Array, String, Backtracking, Trie, Matrix

Problem Statement:
    Given a 2-D grid of characters `board` and a list of strings `words`, return all words that are present in the grid.

    For a word to be present it must be possible to form the word with a path in the board with horizontally or vertically neighboring cells. The same cell may not be used more than once in a word.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/06435c8e-bac3-49f5-5df7-77fd5dd42800/public]

    Input:
    board = [
      ["a","b","c","d"],
      ["s","a","a","t"],
      ["a","c","k","e"],
      ["a","c","d","n"]
    ],
    words = ["bat","cat","back","backend","stack"]

    Output: ["cat","back","backend"]

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/6f244a10-78bf-4a30-0a5f-b8f3e03ce000/public]

    Input:
    board = [
      ["x","o"],
      ["x","o"]
    ],
    words = ["xoxo"]

    Output: []

    Constraints:
    * `1 <= board.length, board[i].length <= 12`
    * `board[i]` consists only of lowercase English letter.
    * `1 <= words.length <= 30,000`
    * `1 <= words[i].length <= 10`
    * `words[i]` consists only of lowercase English letters.
    * All strings within `words` are distinct.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.findWords([['a', 'b', 'c', 'd'], ['s', 'a', 'a', 't'], ['a', 'c', 'k', 'e'], ['a', 'c', 'd', 'n']], ['bat', 'cat', 'back', 'backend', 'stack'])) == ['back', 'backend', 'cat'], "Test 1 Failed"
    assert sorted(sol.findWords([['x', 'o'], ['x', 'o']], ['xoxo'])) == [], "Test 2 Failed"
    print("✓ All test cases passed!")

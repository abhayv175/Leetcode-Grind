"""
Problem:     121. Word Ladder
Difficulty:  Hard
Link:        https://neetcode.io/problems/word-ladder/question
Topic:       Graphs (13 / 13) | NeetCode 150 (#121 / 150)
Tags:        Hash Table, String, Breadth-First Search

Problem Statement:
    You are given two words, `beginWord` and `endWord`, and also a list of words `wordList`. All of the given words are of the same length, consisting of lowercase English letters, and are all distinct.

    Your goal is to transform `beginWord` into `endWord` by following the rules:

    * You may transform `beginWord` to any word within `wordList`, provided that at exactly one position the words have a different character, and the rest of the positions have the same characters.
    * You may repeat the previous step with the new word that you obtain, and you may do this as many times as needed.

    Return the minimum number of words within the transformation sequence needed to obtain the `endWord`, or `0` if no such sequence exists.

    Example 1:

    Input: beginWord = "cat", endWord = "sag", wordList = ["bat","bag","sag","dag","dot"]

    Output: 4

    Explanation: The transformation sequence is `"cat" -> "bat" -> "bag" -> "sag"`.

    Example 2:

    Input: beginWord = "cat", endWord = "sag", wordList = ["bat","bag","sat","dag","dot"]

    Output: 0

    Explanation: There is no possible transformation sequence from `"cat"` to `"sag"` since the word `"sag"` is not in the wordList.

    Constraints:
    * `1 <= beginWord.length <= 10`
    * `1 <= wordList.length <= 100`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.ladderLength('cat', 'sag', ['bat', 'bag', 'sag', 'dag', 'dot']) == 4, "Test 1 Failed"
    assert sol.ladderLength('cat', 'sag', ['bat', 'bag', 'sat', 'dag', 'dot']) == 0, "Test 2 Failed"
    print("✓ All test cases passed!")

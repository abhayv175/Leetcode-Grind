"""
Problem:     137. Word Break
Difficulty:  Medium
Link:        https://neetcode.io/problems/word-break/question
Topic:       1-D Dynamic Programming (10 / 12) | NeetCode 150 (#137 / 150)
Tags:        Array, Hash Table, String, Dynamic Programming, Trie, Memoization

Problem Statement:
    Given a string `s` and a dictionary of strings `wordDict`, return `true` if `s` can be segmented into a space-separated sequence of dictionary words.

    You are allowed to reuse words in the dictionary an unlimited number of times. You may assume all dictionary words are unique.

    Example 1:

    Input: s = "neetcode", wordDict = ["neet","code"]

    Output: true

    Explanation: Return true because "neetcode" can be split into "neet" and "code".

    Example 2:

    Input: s = "applepenapple", wordDict = ["apple","pen","ape"]

    Output: true

    Explanation: Return true because "applepenapple" can be split into "apple", "pen" and "apple". Notice that we can reuse words and also not use all the words.

    Example 3:

    Input: s = "catsincars", wordDict = ["cats","cat","sin","in","car"]

    Output: false

    Constraints:
    * `1 <= s.length <= 200`
    * `1 <= wordDict.length <= 100`
    * `1 <= wordDict[i].length <= 20`
    * `s` and `wordDict[i]` consist of only lowercase English letters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.wordBreak('neetcode', ['neet', 'code']) is True, "Test 1 Failed"
    assert sol.wordBreak('applepenapple', ['apple', 'pen', 'ape']) is True, "Test 2 Failed"
    assert sol.wordBreak('catsincars', ['cats', 'cat', 'sin', 'in', 'car']) is False, "Test 3 Failed"
    print("✓ All test cases passed!")

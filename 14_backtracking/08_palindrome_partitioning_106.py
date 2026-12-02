"""
Problem:     106. Palindrome Partitioning
Difficulty:  Medium
Link:        https://neetcode.io/problems/palindrome-partitioning/question
Topic:       Backtracking (8 / 10) | NeetCode 150 (#106 / 150)
Tags:        String, Dynamic Programming, Backtracking

Problem Statement:
    Given a string `s`, split `s` into substrings where every substring is a palindrome. Return all possible lists of palindromic substrings.

    You may return the solution in any order.

    Example 1:

    Input: s = "aab"

    Output: [["a","a","b"],["aa","b"]]

    Example 2:

    Input: s = "a"

    Output: [["a"]]

    Constraints:
    * `1 <= s.length <= 20`
    * `s` contains only lowercase English letters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.partition('aab')) == [['a', 'a', 'b'], ['aa', 'b']], "Test 1 Failed"
    assert sorted(sol.partition('a')) == [['a']], "Test 2 Failed"
    print("✓ All test cases passed!")

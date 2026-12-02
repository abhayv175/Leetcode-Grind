"""
Problem:     018. Permutation in String
Difficulty:  Medium
Link:        https://neetcode.io/problems/permutation-string/question
Topic:       Sliding Window (4 / 6) | NeetCode 150 (#18 / 150)
Tags:        Hash Table, Two Pointers, String, Sliding Window

Problem Statement:
    You are given two strings `s1` and `s2`.

    Return `true` if `s2` contains a permutation of `s1`, or `false` otherwise. That means if a permutation of `s1` exists as a substring of `s2`, then return `true`.

    Both strings only contain lowercase letters.

    Example 1:

    Input: s1 = "abc", s2 = "lecabee"

    Output: true

    Explanation: The substring `"cab"` is a permutation of `"abc"` and is present in `"lecabee"`.

    Example 2:

    Input: s1 = "abc", s2 = "lecaabee"

    Output: false

    Constraints:
    * `1 <= s1.length, s2.length <= 10000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.checkInclusion('abc', 'lecabee') is True, "Test 1 Failed"
    assert sol.checkInclusion('abc', 'lecaabee') is False, "Test 2 Failed"
    print("✓ All test cases passed!")

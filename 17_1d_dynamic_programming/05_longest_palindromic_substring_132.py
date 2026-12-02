"""
Problem:     132. Longest Palindromic Substring
Difficulty:  Medium
Link:        https://neetcode.io/problems/longest-palindromic-substring/question
Topic:       1-D Dynamic Programming (5 / 12) | NeetCode 150 (#132 / 150)
Tags:        Two Pointers, String, Dynamic Programming

Problem Statement:
    Given a string `s`, return the longest substring of `s` that is a *palindrome*.

    A palindrome is a string that reads the same forward and backward.

    If there are multiple palindromic substrings that have the same length, return any one of them.

    Example 1:

    Input: s = "ababd"

    Output: "bab"

    Explanation: Both "aba" and "bab" are valid answers.

    Example 2:

    Input: s = "abbc"

    Output: "bb"

    Constraints:
    * `1 <= s.length <= 1000`
    * `s` contains only digits and English letters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def longestPalindrome(self, s: str) -> str:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.longestPalindrome("ababd") in ("bab", "aba"), "Test 1 Failed"
    assert sol.longestPalindrome("abbc") == "bb", "Test 2 Failed"
    print("✓ All test cases passed!")

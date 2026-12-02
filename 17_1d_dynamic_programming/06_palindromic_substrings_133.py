"""
Problem:     133. Palindromic Substrings
Difficulty:  Medium
Link:        https://neetcode.io/problems/palindromic-substrings/question
Topic:       1-D Dynamic Programming (6 / 12) | NeetCode 150 (#133 / 150)
Tags:        Two Pointers, String, Dynamic Programming

Problem Statement:
    Given a string `s`, return the number of substrings within `s` that are palindromes.

    A palindrome is a string that reads the same forward and backward.

    Example 1:

    Input: s = "abc"

    Output: 3

    Explanation: "a", "b", "c".

    Example 2:

    Input: s = "aaa"

    Output: 6

    Explanation: "a", "a", "a", "aa", "aa", "aaa". Note that different substrings are counted as different palindromes even if the string contents are the same.

    Constraints:
    * `1 <= s.length <= 1000`
    * `s` consists of lowercase English letters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def countSubstrings(self, s: str) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.countSubstrings('abc') == 3, "Test 1 Failed"
    assert sol.countSubstrings('aaa') == 6, "Test 2 Failed"
    print("✓ All test cases passed!")

"""
Problem:     017. Longest Repeating Character Replacement
Difficulty:  Medium
Link:        https://neetcode.io/problems/longest-repeating-substring-with-replacement/question
Topic:       Sliding Window (3 / 6) | NeetCode 150 (#17 / 150)
Tags:        Hash Table, String, Sliding Window

Problem Statement:
    You are given a string `s` consisting of only uppercase english characters and an integer `k`. You can choose up to `k` characters of the string and replace them with any other uppercase English character.

    After performing at most `k` replacements, return the length of the longest substring which contains only one distinct character.

    Example 1:

    Input: s = "XYYX", k = 2

    Output: 4

    Explanation: Either replace the 'X's with 'Y's, or replace the 'Y's with 'X's.

    Example 2:

    Input: s = "AAABABB", k = 1

    Output: 5

    Constraints:
    * `1 <= s.length <= 100,000`
    * `0 <= k <= s.length`
    * `s` consists of only uppercase english characters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.characterReplacement('XYYX', 2) == 4, "Test 1 Failed"
    assert sol.characterReplacement('AAABABB', 1) == 5, "Test 2 Failed"
    print("✓ All test cases passed!")

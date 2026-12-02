"""
Problem:     002. Valid Anagram
Difficulty:  Easy
Link:        https://neetcode.io/problems/is-anagram/question
Topic:       Arrays & Hashing (2 / 9) | NeetCode 150 (#2 / 150)
Tags:        Hash Table, String, Sorting

Problem Statement:
    Given two strings `s` and `t`, return `true` if the two strings are anagrams of each other, otherwise return `false`.

    Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order.

    Example 1:

    Input: s = "racecar", t = "carrace"

    Output: true

    Example 2:

    Input: s = "jar", t = "jam"

    Output: false

    Example 3:

    Input: s = "x", t = "x"

    Output: true

    Constraints:
    * `1 <= s.length, t.length <= 5 * 10^4`
    * `s` and `t` consist of lowercase English letters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.isAnagram('racecar', 'carrace') is True, "Test 1 Failed"
    assert sol.isAnagram('jar', 'jam') is False, "Test 2 Failed"
    assert sol.isAnagram('x', 'x') is True, "Test 3 Failed"
    print("✓ All test cases passed!")

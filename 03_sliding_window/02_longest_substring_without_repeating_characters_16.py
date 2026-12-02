"""
Problem:     016. Longest Substring Without Repeating Characters
Difficulty:  Medium
Link:        https://neetcode.io/problems/longest-substring-without-duplicates/question
Topic:       Sliding Window (2 / 6) | NeetCode 150 (#16 / 150)
Tags:        Hash Table, String, Sliding Window

Problem Statement:
    Given a string `s`, find the *length of the longest substring* without duplicate characters.

    A substring is a contiguous sequence of characters within a string.

    Example 1:

    Input: s = "zxyzxyz"

    Output: 3

    Explanation: The string `"xyz"` is the longest without duplicate characters.

    Example 2:

    Input: s = "xxxx"

    Output: 1

    Constraints:
    * `0 <= s.length <= 50,000`
    * `s` may consist of printable ASCII characters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.lengthOfLongestSubstring('zxyzxyz') == 3, "Test 1 Failed"
    assert sol.lengthOfLongestSubstring('xxxx') == 1, "Test 2 Failed"
    print("✓ All test cases passed!")

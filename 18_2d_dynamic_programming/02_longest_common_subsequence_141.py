"""
Problem:     141. Longest Common Subsequence
Difficulty:  Medium
Link:        https://neetcode.io/problems/longest-common-subsequence/question
Topic:       2-D Dynamic Programming (2 / 11) | NeetCode 150 (#141 / 150)
Tags:        String, Dynamic Programming

Problem Statement:
    Given two strings `text1` and `text2`, return the length of the *longest common subsequence* between the two strings if one exists, otherwise return `0`.

    A subsequence is a sequence that can be derived from the given sequence by deleting some or no elements  without changing the relative order of the remaining characters.

    * For example, `"cat"` is a subsequence of `"crabt"`.

    A common subsequence of two strings is a subsequence that exists in both strings.

    Example 1:

    Input: text1 = "cat", text2 = "crabt"

    Output: 3

    Explanation: The longest common subsequence is "cat" which has a length of 3.

    Example 2:

    Input: text1 = "abcd", text2 = "abcd"

    Output: 4

    Example 3:

    Input: text1 = "abcd", text2 = "efgh"

    Output: 0

    Constraints:
    * `1 <= text1.length, text2.length <= 1000`
    * `text1` and `text2` consist of only lowercase English characters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.longestCommonSubsequence('cat', 'crabt') == 3, "Test 1 Failed"
    assert sol.longestCommonSubsequence('abcd', 'abcd') == 4, "Test 2 Failed"
    assert sol.longestCommonSubsequence('abcd', 'efgh') == 0, "Test 3 Failed"
    print("✓ All test cases passed!")

"""
Problem:     145. Interleaving String
Difficulty:  Medium
Link:        https://neetcode.io/problems/interleaving-string/question
Topic:       2-D Dynamic Programming (6 / 11) | NeetCode 150 (#145 / 150)
Tags:        String, Dynamic Programming

Problem Statement:
    You are given three strings `s1`, `s2`, and `s3`. Return `true` if `s3` is formed by interleaving `s1` and `s2` together or `false` otherwise.

    Interleaving two strings `s` and `t` is done by dividing `s` and `t` into `n` and `m` substrings respectively, where the following conditions are met

    * `|n - m| <= 1`, i.e. the difference between the number of substrings of `s` and `t` is at most `1`.
    * `s = s1 + s2 + ... + sn`
    * `t = t1 + t2 + ... + tm`
    * Interleaving `s` and `t` is  `s1 + t1 + s2 + t2 + ...` or `t1 + s1 + t2 + s2 + ...`

    You may assume that `s1`, `s2` and `s3` consist of lowercase English letters.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/fc30feb8-d898-4b9f-3667-4e2c98a1a900/public]

    Input: s1 = "aaaa", s2 = "bbbb", s3 = "aabbbbaa"

    Output: true

    Explanation: We can split `s1` into `["aa", "aa"]`, `s2` can remain as `"bbbb"` and `s3` is formed by interleaving `["aa", "aa"]` and `"bbbb"`.

    Example 2:

    Input: s1 = "", s2 = "", s3 = ""

    Output: true

    Example 3:

    Input: s1 = "abc", s2 = "xyz", s3 = "abxzcy"

    Output: false

    Explanation: We can't split `s3` into `["ab", "xz", "cy"]` as the order of characters is not maintained.

    Constraints:
    * `0 <= s1.length, s2.length <= 100`
    * `0 <= s3.length <= 200`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.isInterleave('aaaa', 'bbbb', 'aabbbbaa') is True, "Test 1 Failed"
    assert sol.isInterleave('', '', '') is True, "Test 2 Failed"
    assert sol.isInterleave('abc', 'xyz', 'abxzcy') is False, "Test 3 Failed"
    print("✓ All test cases passed!")

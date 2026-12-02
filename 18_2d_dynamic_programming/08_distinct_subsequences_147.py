"""
Problem:     147. Distinct Subsequences
Difficulty:  Hard
Link:        https://neetcode.io/problems/count-subsequences/question
Topic:       2-D Dynamic Programming (8 / 11) | NeetCode 150 (#147 / 150)
Tags:        String, Dynamic Programming

Problem Statement:
    You are given two strings `s` and `t`, both consisting of english letters.

    Return the number of distinct subsequences of `s` which are equal to `t`.

    Example 1:

    Input: s = "caaat", t = "cat"

    Output: 3

    Explanation: There are 3 ways you can generate `"cat"` from `s`.
    * (c)aa(at)
    * (c)a(a)a(t)
    * (ca)aa(t)

    Example 2:

    Input: s = "xxyxy", t = "xy"

    Output: 5

    Explanation: There are 5 ways you can generate `"xy"` from `s`.
    * (x)x(y)xy
    * (x)xyx(y)
    * x(x)(y)xy
    * x(x)yx(y)
    * xxy(x)(y)

    Constraints:
    * `1 <= s.length, t.length <= 1000`
    * `s` and `t` consist of English letters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.numDistinct('caaat', 'cat') == 3, "Test 1 Failed"
    assert sol.numDistinct('xxyxy', 'xy') == 5, "Test 2 Failed"
    print("✓ All test cases passed!")

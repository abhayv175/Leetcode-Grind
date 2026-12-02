"""
Problem:     019. Minimum Window Substring
Difficulty:  Hard
Link:        https://neetcode.io/problems/minimum-window-with-characters/question
Topic:       Sliding Window (5 / 6) | NeetCode 150 (#19 / 150)
Tags:        Hash Table, String, Sliding Window

Problem Statement:
    Given two strings `s` and `t`, return the shortest substring of `s` such that every character in `t`, including duplicates, is present in the substring. If such a substring does not exist, return an empty string `""`.

    You may assume that the correct output is always unique.

    Example 1:

    Input: s = "OUZODYXAZV", t = "XYZ"

    Output: "YXAZ"

    Explanation: `"YXAZ"` is the shortest substring that includes `"X"`, `"Y"`, and `"Z"` from string `t`.

    Example 2:

    Input: s = "xyz", t = "xyz"

    Output: "xyz"

    Example 3:

    Input: s = "x", t = "xy"

    Output: ""

    Constraints:
    * `1 <= s.length <= 100,000`
    * `1 <= t.length <= 100,000`
    * `s` and `t` consist of uppercase and lowercase English letters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.minWindow('OUZODYXAZV', 'XYZ') == 'YXAZ', "Test 1 Failed"
    assert sol.minWindow('xyz', 'xyz') == 'xyz', "Test 2 Failed"
    assert sol.minWindow('x', 'xy') == '', "Test 3 Failed"
    print("✓ All test cases passed!")

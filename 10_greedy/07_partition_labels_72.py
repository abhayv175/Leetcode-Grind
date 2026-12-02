"""
Problem:     072. Partition Labels
Difficulty:  Medium
Link:        https://neetcode.io/problems/partition-labels/question
Topic:       Greedy (7 / 8) | NeetCode 150 (#72 / 150)
Tags:        Hash Table, Two Pointers, String, Greedy

Problem Statement:
    You are given a string `s` consisting of lowercase english letters.

    We want to split the string into as many substrings as possible, while ensuring that each letter appears in at most one substring.

    Return a list of integers representing the size of these substrings in the order they appear in the string.

    Example 1:

    Input: s = "xyxxyzbzbbisl"

    Output: [5, 5, 1, 1, 1]

    Explanation: The string can be split into `["xyxxy", "zbzbb", "i", "s", "l"]`.

    Example 2:

    Input: s = "abcabc"

    Output: [6]

    Constraints:
    * `1 <= s.length <= 100`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.partitionLabels('xyxxyzbzbbisl') == [5, 5, 1, 1, 1], "Test 1 Failed"
    assert sol.partitionLabels('abcabc') == [6], "Test 2 Failed"
    print("✓ All test cases passed!")

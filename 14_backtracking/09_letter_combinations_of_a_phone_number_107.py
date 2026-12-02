"""
Problem:     107. Letter Combinations of a Phone Number
Difficulty:  Medium
Link:        https://neetcode.io/problems/combinations-of-a-phone-number/question
Topic:       Backtracking (9 / 10) | NeetCode 150 (#107 / 150)
Tags:        Hash Table, String, Backtracking

Problem Statement:
    You are given a string `digits` made up of digits from `2` through `9` inclusive.

    Each digit (not including 1) is mapped to a set of characters as shown below:

    A digit could represent any one of the characters it maps to.

    Return all possible letter combinations that `digits` could represent. You may return the answer in any order.

    [Image: Phone keypad letter mapping (https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/d5eb2098-bd7f-47a1-554a-ad77a39f3100/public)]

    Example 1:

    Input: digits = "34"

    Output: ["dg","dh","di","eg","eh","ei","fg","fh","fi"]

    Example 2:

    Input: digits = ""

    Output: []

    Constraints:
    * `0 <= digits.length <= 4`
    * `2 <= digits[i] <= 9`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.letterCombinations('34')) == ['dg', 'dh', 'di', 'eg', 'eh', 'ei', 'fg', 'fh', 'fi'], "Test 1 Failed"
    assert sorted(sol.letterCombinations('')) == [], "Test 2 Failed"
    print("✓ All test cases passed!")

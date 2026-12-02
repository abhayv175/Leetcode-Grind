"""
Problem:     004. Group Anagrams
Difficulty:  Medium
Link:        https://neetcode.io/problems/anagram-groups/question
Topic:       Arrays & Hashing (4 / 9) | NeetCode 150 (#4 / 150)
Tags:        Array, Hash Table, String, Sorting

Problem Statement:
    Given an array of strings `strs`, group all *anagrams* together into sublists. You may return the output in any order.

    An anagram is a string that contains the exact same characters as another string, but the order of the characters can be different.

    Example 1:

    Input: strs = ["act","pots","tops","cat","stop","hat"]

    Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]

    Example 2:

    Input: strs = ["x"]

    Output: [["x"]]

    Example 3:

    Input: strs = [""]

    Output: [[""]]

    Constraints:
    * `1 <= strs.length <= 10000`.
    * `0 <= strs[i].length <= 100`
    * `strs[i]` is made up of lowercase English letters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sorted(x) for x in sol.groupAnagrams(['act', 'pots', 'tops', 'cat', 'stop', 'hat'])) == [['act', 'cat'], ['hat'], ['pots', 'stop', 'tops']], "Test 1 Failed"
    assert sorted(sorted(x) for x in sol.groupAnagrams(['x'])) == [['x']], "Test 2 Failed"
    assert sorted(sorted(x) for x in sol.groupAnagrams([''])) == [['']], "Test 3 Failed"
    print("✓ All test cases passed!")

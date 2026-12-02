"""
Problem:     148. Edit Distance
Difficulty:  Medium
Link:        https://neetcode.io/problems/edit-distance/question
Topic:       2-D Dynamic Programming (9 / 11) | NeetCode 150 (#148 / 150)
Tags:        String, Dynamic Programming

Problem Statement:
    You are given two strings `word1` and `word2`, each consisting of lowercase English letters.

    You are allowed to perform three operations on `word1` an unlimited number of times:

    * Insert a character at any position
    * Delete a character at any position
    * Replace a character at any position

    Return the minimum number of operations to make `word1` equal `word2`.

    Example 1:

    Input: word1 = "monkeys", word2 = "money"

    Output: 2

    Explanation:
    `monkeys` -> `monkey` (remove `s`)
    `monkey` -> `money`  (remove `k`)

    Example 2:

    Input: word1 = "neatcdee", word2 = "neetcode"

    Output: 3

    Explanation:
    `neatcdee` -> `neetcdee`  (replace `a` with `e`)
    `neetcdee` -> `neetcde`   (remove last `e`)
    `neetcde`  -> `neetcode`  (insert `o`)

    Constraints:
    * `0 <= word1.length, word2.length <= 100`
    * `word1` and `word2` consist of lowercase English letters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.minDistance('monkeys', 'money') == 2, "Test 1 Failed"
    assert sol.minDistance('neatcdee', 'neetcode') == 3, "Test 2 Failed"
    print("✓ All test cases passed!")

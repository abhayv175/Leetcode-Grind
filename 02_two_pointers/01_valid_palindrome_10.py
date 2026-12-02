"""
Problem:     010. Valid Palindrome
Difficulty:  Easy
Link:        https://neetcode.io/problems/is-palindrome/question
Topic:       Two Pointers (1 / 5) | NeetCode 150 (#10 / 150)
Tags:        Two Pointers, String

Problem Statement:
    Given a string `s`, return `true` if it is a palindrome, otherwise return `false`.

    A palindrome is a string that reads the same forward and backward. It is also case-insensitive and ignores all non-alphanumeric characters.

    Note: Alphanumeric characters consist of letters `(A-Z, a-z)` and numbers `(0-9)`.

    Example 1:

    Input: s = "Was it a car or a cat I saw?"

    Output: true

    Explanation: After considering only alphanumerical characters we have "wasitacaroracatisaw", which is a palindrome.

    Example 2:

    Input: s = "tab a cat"

    Output: false

    Explanation: "tabacat" is not a palindrome.

    Constraints:
    * `1 <= s.length <= 1000`
    * `s` is made up of only printable ASCII characters.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def isPalindrome(self, s: str) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.isPalindrome('Was it a car or a cat I saw?') is True, "Test 1 Failed"
    assert sol.isPalindrome('tab a cat') is False, "Test 2 Failed"
    print("✓ All test cases passed!")

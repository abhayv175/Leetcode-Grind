"""
Problem:     006. Encode and Decode Strings
Difficulty:  Medium
Link:        https://neetcode.io/problems/string-encode-and-decode/question
Topic:       Arrays & Hashing (6 / 9) | NeetCode 150 (#6 / 150)
Tags:        Array, String, Design

Problem Statement:
    Design an algorithm to encode a list of strings to a string. The encoded string is then sent over the network and is decoded back to the original list of strings.

    Machine 1 (sender) has the function:

    String encode(List<String> strs) {
        // ... your code
        return encoded_string;
    }

    Machine 2 (receiver) has the function:

    List<String> decode(String encoded_string) {
        // ... your code
        return decoded_strs;
    }

    So Machine 1 does:
    String encoded_string = encode(strs);

    and Machine 2 does:
    List<String> decoded_strs = decode(encoded_string);

    `decoded_strs` in Machine 2 should be the same as the input `strs` in Machine 1.

    Implement the `encode` and `decode` methods.

    Example 1:

    Input: strs = ["Hello","World"]

    Output: ["Hello","World"]

    Explanation:
    Solution solution = new Solution();
    String encoded_string = solution.encode(strs);

    // Machine 1 ---encoded_string---> Machine 2

    List<String> decoded_strs = solution.decode(encoded_string);

    Example 2:
    Input: strs = [""]

    Output: [""]

    Constraints:
    * `0 <= strs.length < 100`
    * `0 <= strs[i].length < 200`
    * `strs[i]` contains any possible characters out of `256` valid ASCII characters.

    Follow up: Could you write a generalized algorithm to work on any possible set of characters?

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:

    def encode(self, strs: List[str]) -> str:
        pass

    def decode(self, s: str) -> List[str]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.decode(sol.encode(["Hello", "World"])) == ["Hello", "World"], "Test 1 Failed"
    assert sol.decode(sol.encode([""])) == [""], "Test 2 Failed"
    print("✓ All test cases passed!")

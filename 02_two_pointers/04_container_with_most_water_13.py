"""
Problem:     013. Container With Most Water
Difficulty:  Medium
Link:        https://neetcode.io/problems/max-water-container/question
Topic:       Two Pointers (4 / 5) | NeetCode 150 (#13 / 150)
Tags:        Array, Two Pointers, Greedy

Problem Statement:
    You are given an integer array `heights` where `heights[i]` represents the height of the i-th bar.

    You may choose any two bars to form a container. Return the *maximum* amount of water a container can store.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/77f004c6-e773-4e63-7b99-a2309303c700/public]

    Input: height = [1,7,2,5,4,7,3,6]

    Output: 36

    Explanation: The bars at indices `1` and `7` have heights `7` and `6`. The container has width `7 - 1 = 6` and height `min(7, 6) = 6`, so it can store `6 * 6 = 36` units of water. This is the maximum possible area.

    Example 2:

    Input: height = [2,2,2]

    Output: 4

    Constraints:
    * `2 <= height.length <= 100,000`
    * `0 <= height[i] <= 10,000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def maxArea(self, heights: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.maxArea([1, 7, 2, 5, 4, 7, 3, 6]) == 36, "Test 1 Failed"
    assert sol.maxArea([2, 2, 2]) == 4, "Test 2 Failed"
    print("✓ All test cases passed!")

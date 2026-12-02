"""
Problem:     014. Trapping Rain Water
Difficulty:  Hard
Link:        https://neetcode.io/problems/trapping-rain-water/question
Topic:       Two Pointers (5 / 5) | NeetCode 150 (#14 / 150)
Tags:        Array, Two Pointers, Dynamic Programming, Stack, Monotonic Stack

Problem Statement:
    You are given an array of non-negative integers `height` which represent an elevation map. Each value `height[i]` represents the height of a bar, which has a width of `1`.

    Return the total amount of water that can be trapped between the bars.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/0c25cb81-1095-4382-fff2-6ef77c1fd100/public]

    Input: height = [0,2,0,3,1,0,1,3,2,1]

    Output: 9

    Constraints:
    * `1 <= height.length <= 20,000`
    * `0 <= height[i] <= 100,000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def trap(self, height: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.trap([0, 2, 0, 3, 1, 0, 1, 3, 2, 1]) == 9, "Test 1 Failed"
    print("✓ All test cases passed!")

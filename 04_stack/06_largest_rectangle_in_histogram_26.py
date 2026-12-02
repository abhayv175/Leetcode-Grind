"""
Problem:     026. Largest Rectangle In Histogram
Difficulty:  Hard
Link:        https://neetcode.io/problems/largest-rectangle-in-histogram/question
Topic:       Stack (6 / 6) | NeetCode 150 (#26 / 150)
Tags:        Array, Stack, Monotonic Stack

Problem Statement:
    You are given an array of integers `heights` where `heights[i]` represents the height of a bar. The width of each bar is `1`.

    Return the area of the largest rectangle that can be formed among the bars.

    Note: This chart is known as a [histogram](https://en.wikipedia.org/wiki/Histogram).

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/e86eff4d-7c39-4123-8447-62e8db1b3c00/public]

    Input: heights = [7,1,7,2,2,4]

    Output: 8

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/7a1cdd74-f168-414d-0eb2-a55be4449e00/public]

    Input: heights = [1,3,7]

    Output: 7

    Constraints:
    * `1 <= heights.length <= 100,000`.
    * `0 <= heights[i] <= 10,000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.largestRectangleArea([7, 1, 7, 2, 2, 4]) == 8, "Test 1 Failed"
    assert sol.largestRectangleArea([1, 3, 7]) == 7, "Test 2 Failed"
    print("✓ All test cases passed!")

"""
Problem:     024. Daily Temperatures
Difficulty:  Medium
Link:        https://neetcode.io/problems/daily-temperatures/question
Topic:       Stack (4 / 6) | NeetCode 150 (#24 / 150)
Tags:        Array, Stack, Monotonic Stack

Problem Statement:
    You are given an array of integers `temperatures` where `temperatures[i]` represents the daily temperatures on the `ith` day.

    Return an array `result` where `result[i]` is the number of days after the `ith` day before a warmer temperature appears on a future day. If there is no day in the future where a warmer temperature will appear for the `ith` day, set `result[i]` to `0` instead.

    Example 1:

    Input: temperatures = [30,38,30,36,35,40,28]

    Output: [1,4,1,2,1,0,0]

    Example 2:

    Input: temperatures = [22,21,20]

    Output: [0,0,0]

    Constraints:
    * `1 <= temperatures.length <= 100,000`.
    * `1 <= temperatures[i] <= 100`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.dailyTemperatures([30, 38, 30, 36, 35, 40, 28]) == [1, 4, 1, 2, 1, 0, 0], "Test 1 Failed"
    assert sol.dailyTemperatures([22, 21, 20]) == [0, 0, 0], "Test 2 Failed"
    print("✓ All test cases passed!")

"""
Problem:     029. Koko Eating Bananas
Difficulty:  Medium
Link:        https://neetcode.io/problems/eating-bananas/question
Topic:       Binary Search (3 / 7) | NeetCode 150 (#29 / 150)
Tags:        Array, Binary Search

Problem Statement:
    You are given an integer array `piles` where `piles[i]` is the number of bananas in the `ith` pile. You are also given an integer `h`, which represents the number of hours you have to eat all the bananas.

    You may decide your bananas-per-hour eating rate of `k`. Each hour, you may choose a pile of bananas and eats `k` bananas from that pile. If the pile has less than `k` bananas, you may finish eating the pile but you can not eat from another pile in the same hour.

    Return the minimum integer `k` such that you can eat all the bananas within `h` hours.

    Example 1:

    Input: piles = [1,4,3,2], h = 9

    Output: 2

    Explanation: With an eating rate of 2, you can eat the bananas in 6 hours. With an eating rate of 1, you would need 10 hours to eat all the bananas (which exceeds h=9), thus the minimum eating rate is 2.

    Example 2:

    Input: piles = [25,10,23,4], h = 4

    Output: 25

    Constraints:
    * `1 <= piles.length <= 10,000`
    * `piles.length <= h <= 1,000,000,000`
    * `1 <= piles[i] <= 1,000,000,000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.minEatingSpeed([1, 4, 3, 2], 9) == 2, "Test 1 Failed"
    assert sol.minEatingSpeed([25, 10, 23, 4], 4) == 25, "Test 2 Failed"
    print("✓ All test cases passed!")

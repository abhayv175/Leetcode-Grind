"""
Problem:     015. Best Time to Buy and Sell Stock
Difficulty:  Easy
Link:        https://neetcode.io/problems/buy-and-sell-crypto/question
Topic:       Sliding Window (1 / 6) | NeetCode 150 (#15 / 150)
Tags:        Array, Dynamic Programming

Problem Statement:
    You are given an integer array `prices` where `prices[i]` is the price of NeetCoin on the `ith` day.

    You may choose a single day to buy one NeetCoin and choose a different day in the future to sell it.

    Return the maximum profit you can achieve. You may choose to not make any transactions, in which case the profit would be `0`.

    Example 1:

    Input: prices = [10,1,5,6,7,1]

    Output: 6
    Explanation: Buy `prices[1]` and sell `prices[4]`, `profit = 7 - 1 = 6`.

    Example 2:

    Input: prices = [10,8,7,5,2]

    Output: 0

    Explanation: No profitable transactions can be made, thus the max profit is 0.

    Constraints:
    * `1 <= prices.length <= 100`
    * `0 <= prices[i] <= 100`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.maxProfit([10, 1, 5, 6, 7, 1]) == 6, "Test 1 Failed"
    assert sol.maxProfit([10, 8, 7, 5, 2]) == 0, "Test 2 Failed"
    print("✓ All test cases passed!")

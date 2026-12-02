"""
Problem:     129. Min Cost Climbing Stairs
Difficulty:  Easy
Link:        https://neetcode.io/problems/min-cost-climbing-stairs/question
Topic:       1-D Dynamic Programming (2 / 12) | NeetCode 150 (#129 / 150)
Tags:        Array, Dynamic Programming

Problem Statement:
    You are given an array of integers `cost` where `cost[i]` is the cost of taking a step from the `ith` floor of a staircase. After paying the cost, you can step to either the `(i + 1)th` floor or the `(i + 2)th` floor.

    You may choose to start at the index `0` or the index `1` floor.

    Return the minimum cost to reach the top of the staircase, i.e. just past the last index in `cost`.

    Example 1:

    Input: cost = [1,2,3]

    Output: 2

    Explanation: We can start at index = `1` and pay the cost of `cost[1] = 2` and take two steps to reach the top. The total cost is `2`.

    Example 2:

    Input: cost = [1,2,1,2,1,1,1]

    Output: 4

    Explanation: Start at index = `0`.
    * Pay the cost of `cost[0] = 1` and take two steps to reach index = `2`.
    * Pay the cost of `cost[2] = 1` and take two steps to reach index = `4`.
    * Pay the cost of `cost[4] = 1` and take two steps to reach index = `6`.
    * Pay the cost of `cost[6] = 1` and take one step to reach the top.
    * The total cost is `4`.

    Constraints:
    * `2 <= cost.length <= 100`
    * `0 <= cost[i] <= 100`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.minCostClimbingStairs([1, 2, 3]) == 2, "Test 1 Failed"
    assert sol.minCostClimbingStairs([1, 2, 1, 2, 1, 1, 1]) == 4, "Test 2 Failed"
    print("✓ All test cases passed!")

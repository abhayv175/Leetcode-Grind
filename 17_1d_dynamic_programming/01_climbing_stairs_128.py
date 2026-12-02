"""
Problem:     128. Climbing Stairs
Difficulty:  Easy
Link:        https://neetcode.io/problems/climbing-stairs/question
Topic:       1-D Dynamic Programming (1 / 12) | NeetCode 150 (#128 / 150)
Tags:        Math, Dynamic Programming, Memoization

Problem Statement:
    You are given an integer `n` representing the number of steps to reach the top of a staircase. You can climb with either `1` or `2` steps at a time.

    Return the number of distinct ways to climb to the top of the staircase.

    Example 1:

    Input: n = 2

    Output: 2

    Explanation:
    1. `1 + 1 = 2`
    2. `2 = 2`

    Example 2:

    Input: n = 3

    Output: 3

    Explanation:
    1. `1 + 1 + 1 = 3`
    2. `1 + 2 = 3`
    3. `2 + 1 = 3`

    Constraints:
    * `1 <= n <= 45`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def climbStairs(self, n: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.climbStairs(2) == 2, "Test 1 Failed"
    assert sol.climbStairs(3) == 3, "Test 2 Failed"
    print("✓ All test cases passed!")

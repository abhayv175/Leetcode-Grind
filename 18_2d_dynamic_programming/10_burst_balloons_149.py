"""
Problem:     149. Burst Balloons
Difficulty:  Hard
Link:        https://neetcode.io/problems/burst-balloons/question
Topic:       2-D Dynamic Programming (10 / 11) | NeetCode 150 (#149 / 150)
Tags:        Array, Dynamic Programming

Problem Statement:
    You are given an array of integers `nums` of size `n`. The `ith` element represents a balloon with an integer value of `nums[i]`. You must burst all of the balloons.

    If you burst the `ith` balloon, you will receive `nums[i - 1] * nums[i] * nums[i + 1]` coins. If `i - 1` or `i + 1` goes out of bounds of the array, then assume the out of bounds value is 1.

    Return the maximum number of coins you can receive by bursting all of the balloons.

    Example 1:

    Input: nums = [4,2,3,7]

    Output: 143

    Explanation:
    nums = [4,2,3,7] --> [4,3,7] --> [4,7] --> [7] --> []
    coins =  4*2*3    +   4*3*7   +  1*4*7  + 1*7*1 = 143

    Constraints:
    * `n == nums.length`
    * `1 <= n <= 300`
    * `0 <= nums[i] <= 100`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.maxCoins([4, 2, 3, 7]) == 143, "Test 1 Failed"
    print("✓ All test cases passed!")

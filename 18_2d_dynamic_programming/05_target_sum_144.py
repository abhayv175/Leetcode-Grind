"""
Problem:     144. Target Sum
Difficulty:  Medium
Link:        https://neetcode.io/problems/target-sum/question
Topic:       2-D Dynamic Programming (5 / 11) | NeetCode 150 (#144 / 150)
Tags:        Array, Dynamic Programming, Backtracking

Problem Statement:
    You are given an array of integers `nums` and an integer `target`.

    For each number in the array, you can choose to either add or subtract it to a total sum.

    * For example, if `nums = [1, 2]`, one possible sum would be `"+1-2=-1"`.

    If `nums=[1,1]`, there are two different ways to sum the input numbers to get a sum of `0`: `"+1-1"` and `"-1+1"`.

    Return the number of different ways that you can build the expression such that the total sum equals `target`.

    Example 1:

    Input: nums = [2,2,2], target = 2

    Output: 3
    Explanation: There are 3 different ways to sum the input numbers to get a sum of 2.
    `+2 +2 -2 = 2`
    `+2 -2 +2 = 2`
    `-2 +2 +2 = 2`

    Constraints:
    * `1 <= nums.length <= 20`
    * `0 <= nums[i] <= 1000`
    * `-1000 <= target <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.findTargetSumWays([2, 2, 2], 2) == 3, "Test 1 Failed"
    print("✓ All test cases passed!")

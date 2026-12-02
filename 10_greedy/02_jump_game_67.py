"""
Problem:     067. Jump Game
Difficulty:  Medium
Link:        https://neetcode.io/problems/jump-game/question
Topic:       Greedy (2 / 8) | NeetCode 150 (#67 / 150)
Tags:        Array, Dynamic Programming, Greedy

Problem Statement:
    You are given an integer array `nums` where each element `nums[i]` indicates your maximum jump length at that position.

    Return `true` if you can reach the last index starting from index `0`, or `false` otherwise.

    Example 1:

    Input: nums = [1,2,0,1,0]

    Output: true

    Explanation: First jump from index 0 to 1, then from index 1 to 3, and lastly from index 3 to 4.

    Example 2:

    Input: nums = [1,2,1,0,1]

    Output: false

    Constraints:
    * `1 <= nums.length <= 1000`
    * `0 <= nums[i] <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.canJump([1, 2, 0, 1, 0]) is True, "Test 1 Failed"
    assert sol.canJump([1, 2, 1, 0, 1]) is False, "Test 2 Failed"
    print("✓ All test cases passed!")

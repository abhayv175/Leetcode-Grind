"""
Problem:     068. Jump Game II
Difficulty:  Medium
Link:        https://neetcode.io/problems/jump-game-ii/question
Topic:       Greedy (3 / 8) | NeetCode 150 (#68 / 150)
Tags:        Array, Dynamic Programming, Greedy

Problem Statement:
    You are given an array of integers `nums`, where `nums[i]` represents the maximum length of a jump towards the right from index `i`. For example, if you are at `nums[i]`, you can jump to any index `i + j` where:

    * `j <= nums[i]`
    * `i + j < nums.length`

    You are initially positioned at `nums[0]`.

    Return the minimum number of jumps to reach the last position in the array (index `nums.length - 1`). You may assume there is always a valid answer.

    Example 1:

    Input: nums = [2,4,1,1,1,1]

    Output: 2

    Explanation: Jump from index `0` to index `1`, then jump from index `1` to the last index.

    Example 2:

    Input: nums = [2,1,2,1,0]

    Output: 2

    Constraints:
    * `1 <= nums.length <= 1000`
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
    def jump(self, nums: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.jump([2, 4, 1, 1, 1, 1]) == 2, "Test 1 Failed"
    assert sol.jump([2, 1, 2, 1, 0]) == 2, "Test 2 Failed"
    print("✓ All test cases passed!")

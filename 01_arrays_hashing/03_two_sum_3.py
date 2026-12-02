"""
Problem:     003. Two Sum
Difficulty:  Easy
Link:        https://neetcode.io/problems/two-integer-sum/question
Topic:       Arrays & Hashing (3 / 9) | NeetCode 150 (#3 / 150)
Tags:        Array, Hash Table

Problem Statement:
    Given an array of integers `nums` and an integer `target`, return the indices `i` and `j` such that `nums[i] + nums[j] == target` and `i != j`.

    You may assume that *every* input has exactly one pair of indices `i` and `j` that satisfy the condition.

    Return the answer with the smaller index first.

    Example 1:

    Input:
    nums = [3,4,5,6], target = 7

    Output: [0,1]

    Explanation: `nums[0] + nums[1] == 7`, so we return `[0, 1]`.

    Example 2:

    Input: nums = [4,5,6], target = 10

    Output: [0,2]

    Example 3:

    Input: nums = [5,5], target = 10

    Output: [0,1]

    Constraints:
    * `2 <= nums.length <= 1000`
    * `-10,000,000 <= nums[i] <= 10,000,000`
    * `-10,000,000 <= target <= 10,000,000`
    * Only one valid answer exists.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.twoSum([3, 4, 5, 6], 7) == [0, 1], "Test 1 Failed"
    assert sol.twoSum([4, 5, 6], 10) == [0, 2], "Test 2 Failed"
    assert sol.twoSum([5, 5], 10) == [0, 1], "Test 3 Failed"
    print("✓ All test cases passed!")
